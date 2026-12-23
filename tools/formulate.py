#!/usr/bin/env python3
# BriansSpringWater formulation calculator
# Copyright (C) 2026 Brian Edward Croner
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Batch sheets, label values and limit checks for every product combination.

  formulate.py check                      check every combination
  formulate.py tables                     regenerate FORMULAS.md
  formulate.py sheet --line complete --carbonation light \
      --sweetener stevia --flavor peach --liters 1000
"""
import argparse
import itertools
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "formulas.json").read_text())

ATOMIC = {"Na": 22.990, "K": 39.098, "Mg": 24.305, "Ca": 40.078, "Cl": 35.453}
CHARGE = {"Na": 1, "K": 1, "Mg": 2, "Ca": 2, "Cl": -1}
NUTRIENT_ION = {"sodium": "Na", "potassium": "K", "magnesium": "Mg",
                "calcium": "Ca", "chloride": "Cl"}
# pKa at 25 C, zero ionic strength
PKA = {"cit": (3.13, 4.76, 6.40), "carb": (6.35, 10.33), "asc": (4.10,)}
CO2_G_PER_L_PER_VOL = 1.96
CO2_MW = 44.01
SUGAR_KCAL_PER_G = 4


def mean_charge(pkas, ph):
    """Average negative charge per molecule of a weak acid."""
    term, total, charge = 1.0, 1.0, 0.0
    for n, pka in enumerate(pkas, 1):
        term *= 10 ** (ph - pka)
        total += term
        charge += n * term
    return charge / total


def solve_ph(mmol):
    """Charge-balance pH. mmol: strong ions plus cit, carb, asc totals (mmol/L)."""
    strong = sum(CHARGE[i] * mmol.get(i, 0) for i in CHARGE)

    def net(ph):
        h, oh = 10 ** (3 - ph), 10 ** (ph - 11)
        return strong + h - oh - sum(mmol.get(a, 0) * mean_charge(p, ph) for a, p in PKA.items())

    lo, hi = 0.0, 14.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if net(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def co2_pressure_psig(volumes, celsius):
    """Equilibrium gauge pressure in water (standard empirical fit; not for burst design)."""
    if not volumes:
        return 0.0
    f = celsius * 9 / 5 + 32
    v = volumes
    return (-16.6999 - 0.0101059 * f + 0.00116512 * f * f
            + 0.173354 * f * v + 4.24267 * v - 0.0684226 * v * v)


def formulate(line, carbonation="still", sweetener="none", flavor=None):
    """Return ingredient doses per litre, label values per bottle, and pH."""
    ln = D["lines"][line]
    if not ln["acid"] and (sweetener != "none" or flavor):
        raise ValueError(f"{line} is not acidified, so it takes no flavor or sweetener")
    if ln["acid"] and not flavor:
        raise ValueError(f"{line} needs a flavor")
    bottle = D["bottle_l"]
    doses, mmol = [], {}
    for key, mg in ln["salts_mg_per_l"].items():
        ing = D["ingredients"][key]
        doses.append((ing["label"], mg, "mg"))
        for ion, n in ing["ions"].items():
            mmol[ion] = mmol.get(ion, 0) + n * mg / ing["mw"]

    fill = {n: mmol.get(i, 0) * ATOMIC[i] * bottle for n, i in NUTRIENT_ION.items()}
    label = dict(fill)
    for key, pct in ln["vitamin_claim_pct_dv"].items():
        nut, src = D["nutrients"][key], D["vitamin_sources"][key]
        label[key] = nut["dv"] * pct / 100
        fill[key] = label[key] * nut["overage"]
        mg = fill[key] / bottle / (1000 if nut["unit"] == "mcg" else 1)
        doses.append((src["label"], mg / src["active_fraction"], "mg"))
        if key == "vitamin_c":
            mmol["asc"] = mg / 176.12

    sw = D["sweeteners"][sweetener]
    sweet_mg = 0.0
    if "potency" in sw:
        sweet_mg = D["sweetness_g_sucrose_eq_per_l"] * 1000 / sw["potency"]
        doses.append((sw["label"], sweet_mg, "mg"))
    if flavor:
        doses.append((f"Natural {D['flavors'][flavor].lower()} flavor", D["flavor_ml_per_l"], "mL"))
    vol = D["carbonation"][carbonation]["volumes"]
    if vol:
        g = vol * CO2_G_PER_L_PER_VOL
        doses.append(("Carbon dioxide, beverage grade", g * 1000, "mg"))
        mmol["carb"] = mmol.get("carb", 0) + g * 1000 / CO2_MW
    sugar_g = sweet_mg * bottle / 1000 if sw.get("added_sugar") else 0.0
    return {"line": line, "carbonation": carbonation, "sweetener": sweetener, "flavor": flavor,
            "doses": doses, "label": label, "fill": fill, "ph": solve_ph(mmol), "mmol": mmol,
            "added_sugar_g": sugar_g, "kcal": sugar_g * SUGAR_KCAL_PER_G,
            "sweetener_mg": sweet_mg * bottle, "volumes": vol}


def problems(p):
    """Every limit this product breaks, at the assumed daily use."""
    out = []
    if D["lines"][p["line"]]["acid"] and p["ph"] > D["ph_target_max"]:
        out.append(f"pH {p['ph']:.2f} above {D['ph_target_max']}")
    for who, use in D["daily_use"].items():
        n = use["bottles"]
        for key, amount in p["fill"].items():
            limit = D["nutrients"][key]["limit"].get(who)
            if limit and amount * n > limit:
                out.append(f"{who}: {key} {amount * n:.1f} over {limit}")
        adi = D["sweeteners"][p["sweetener"]].get("adi_mg_per_kg")
        if adi and p["sweetener_mg"] * n > adi * use["body_kg"]:
            out.append(f"{who}: {p['sweetener']} over ADI")
        sugar_max = {"adult": 50, "child_4_8": 25}[who]
        if p["added_sugar_g"] * n > sugar_max:
            out.append(f"{who}: added sugar {p['added_sugar_g'] * n:.0f} g over {sugar_max}")
    if p["mmol"].get("asc") and any("benzoate" in d[0].lower() for d in p["doses"]):
        out.append("benzoate with vitamin C can form benzene")
    return out


def all_products():
    for line, ln in D["lines"].items():
        sweet = D["sweeteners"] if ln["acid"] else ["none"]
        flav = D["flavors"] if ln["acid"] else [None]
        for c, s, f in itertools.product(D["carbonation"], sweet, flav):
            yield formulate(line, c, s, f)


def amount(value):
    return f"{value:.0f}" if value >= 100 else f"{value:.3g}"


def sheet(p, liters):
    name = " / ".join(filter(None, (
        D["lines"][p["line"]]["label"], D["carbonation"][p["carbonation"]]["label"],
        D["sweeteners"][p["sweetener"]]["label"], D["flavors"].get(p["flavor"]))))
    out = [f"BATCH SHEET  {name}", f"{liters:g} L = {liters / D['bottle_l']:.0f} bottles before losses", ""]
    for label, dose, unit in p["doses"]:
        total = dose * liters / 1000
        big = "g" if unit == "mg" else "L"
        note = "  <- weigh through a premix" if unit == "mg" and total < 5 else ""
        out.append(f"  {label:<44}{total:>12.3f} {big}{note}")
    out += [f"  {'Purified water':<44}{'to volume':>12}", "", f"Calculated pH {p['ph']:.2f}"]
    if p["volumes"]:
        out.append("Equilibrium pressure: " + ", ".join(
            f"{co2_pressure_psig(p['volumes'], t):.0f} psig at {t} C" for t in (4, 20, 38)))
    out += ["", "Per 500 mL bottle (label basis, before label rounding):",
            f"  Calories {p['kcal']:.0f}, added sugars {p['added_sugar_g']:.0f} g"]
    for k, v in p["label"].items():
        if v:
            n = D["nutrients"][k]
            out.append(f"  {n['label']:<18}{amount(v):>7} {n['unit']:<4}{100 * v / n['dv']:>4.0f}% DV")
    bad = problems(p)
    return "\n".join(out + ["", "Limits: " + ("; ".join(bad) if bad else "all pass")])


def tables():
    lines = list(D["lines"])
    ps = {l: formulate(l, flavor="lemon-lime" if D["lines"][l]["acid"] else None) for l in lines}
    head = lambda first: ["| " + " | ".join([first] + [D["lines"][l]["label"] for l in lines]) + " |",
                          "|---" + "|---:" * len(lines) + "|"]
    out = ["# Formulas, v" + D["version"], "",
           "Generated by `python3 tools/formulate.py tables` from `data/formulas.json`. Do not edit by hand.",
           "", "## Base doses (mg per litre at filling, overage included)", ""] + head("Ingredient")
    base = {l: {d[0]: d[1] for d in ps[l]["doses"] if d[2] == "mg"} for l in lines}
    for name in dict.fromkeys(n for l in lines for n in base[l]):
        out.append(f"| {name} | " + " | ".join(amount(base[l][name]) if name in base[l] else "–" for l in lines) + " |")
    out += ["", "## Delivered per 500 mL bottle (amount, % Daily Value)", ""] + head("Nutrient")
    for k, n in D["nutrients"].items():
        cells = [f"{amount(v)} {n['unit']} ({100 * v / n['dv']:.0f}%)" if (v := ps[l]["label"].get(k)) else "–" for l in lines]
        out.append(f"| {n['label']} | " + " | ".join(cells) + " |")
    out += ["", "## Calculated pH", ""] + head("Carbonation")
    for c, cv in D["carbonation"].items():
        out.append(f"| {cv['label']} | " + " | ".join(
            f"{formulate(l, c, flavor='lemon-lime' if D['lines'][l]['acid'] else None)['ph']:.2f}" for l in lines) + " |")
    out += ["", "## Sweetener options", "", "| Option | mg per litre | mg per bottle | Calories per bottle |", "|---|---:|---:|---:|"]
    for s, sv in D["sweeteners"].items():
        p = formulate("vitamin", "still", s, "lemon-lime")
        out.append(f"| {sv['label']} | {amount(p['sweetener_mg'] * 2)} | {amount(p['sweetener_mg'])} | {p['kcal']:.0f} |")
    out += ["", "## Carbonation", "", "| Level | CO₂ volumes | g/L | psig at 4 °C | psig at 20 °C | psig at 38 °C |", "|---|---:|---:|---:|---:|---:|"]
    for cv in D["carbonation"].values():
        v = cv["volumes"]
        out.append(f"| {cv['label']} | {v} | {v * CO2_G_PER_L_PER_VOL:.1f} | " + " | ".join(f"{co2_pressure_psig(v, t):.0f}" for t in (4, 20, 38)) + " |")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    sub.add_parser("tables")
    s = sub.add_parser("sheet")
    s.add_argument("--line", choices=D["lines"], required=True)
    s.add_argument("--carbonation", choices=D["carbonation"], default="still")
    s.add_argument("--sweetener", choices=D["sweeteners"], default="none")
    s.add_argument("--flavor", choices=D["flavors"])
    s.add_argument("--liters", type=float, default=100)
    a = ap.parse_args()
    if a.cmd == "check":
        ps = list(all_products())
        bad = [(p, problems(p)) for p in ps if problems(p)]
        for p, why in bad:
            print("FAIL", p["line"], p["carbonation"], p["sweetener"], p["flavor"], "; ".join(why))
        print(f"{len(ps)} products checked, {len(bad)} failing")
        return 1 if bad else 0
    if a.cmd == "tables":
        (ROOT / "FORMULAS.md").write_text(tables(), encoding="utf-8")
        return 0
    if a.liters <= 0:
        ap.error("--liters must be positive")
    try:
        print(sheet(formulate(a.line, a.carbonation, a.sweetener, a.flavor), a.liters))
    except ValueError as e:
        ap.error(str(e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
