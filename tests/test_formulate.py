# SPDX-License-Identifier: AGPL-3.0-or-later
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import formulate as f


class Chemistry(unittest.TestCase):
    def test_pure_water_is_neutral(self):
        self.assertAlmostEqual(f.solve_ph({}), 7.0, places=2)

    def test_citric_acid_10_mmol(self):
        # Hand check, first dissociation only: h^2 + Ka*h - Ka*C = 0 gives pH 2.62
        self.assertAlmostEqual(f.solve_ph({"cit": 10}), 2.62, delta=0.03)

    def test_bicarbonate_solution(self):
        # Amphiprotic salt: pH near (pKa1 + pKa2) / 2 = 8.34
        self.assertAlmostEqual(f.solve_ph({"Na": 10, "carb": 10}), 8.34, delta=0.05)

    def test_sodium_from_salt(self):
        self.assertAlmostEqual(f.formulate("electrolyte", flavor="peach")["label"]["sodium"], 230, delta=3)

    def test_pressure_reference(self):
        # Carbonation charts: about 12 psig holds 2.5 volumes at 38 F
        self.assertAlmostEqual(f.co2_pressure_psig(2.5, 3.33), 11.2, delta=1.0)


class Products(unittest.TestCase):
    def test_all_products_pass(self):
        for p in f.all_products():
            self.assertEqual(f.problems(p), [], p["line"])

    def test_checks_catch_a_bad_product(self):
        p = f.formulate("complete", "still", "cane-sugar", "peach")
        p["fill"]["magnesium"], p["added_sugar_g"], p["ph"] = 200, 30, 4.4
        p["doses"].append(("Sodium benzoate", 100, "mg"))
        text = " ".join(f.problems(p))
        for word in ("magnesium", "added sugar", "pH", "benzene"):
            self.assertIn(word, text)

    def test_essential_line_refuses_sweetener_and_flavor(self):
        with self.assertRaises(ValueError):
            f.formulate("essential", sweetener="stevia")
        with self.assertRaises(ValueError):
            f.formulate("essential", flavor="peach")

    def test_tables_are_current(self):
        self.assertEqual((f.ROOT / "FORMULAS.md").read_text(encoding="utf-8"), f.tables())


if __name__ == "__main__":
    unittest.main()
