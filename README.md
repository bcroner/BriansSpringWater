# BriansSpringWater
Water that is first purified then added with vitamins, minerals, electrolytes, flavorings, and optional sweeteners, both in carbonated and non-carbonated forms.

**Status: v0.1 draft.** The formulas are calculated, not yet mixed, tasted or shelf-life tested. Do not sell from them.

| File | What it holds |
|---|---|
| [SPEC.md](SPEC.md) | Product range, water purification, production process, quality limits, labeling, open decisions |
| [FORMULAS.md](FORMULAS.md) | Doses, nutrients per bottle, pH and pressure (generated) |
| `data/formulas.json` | The recipes. Change these, then regenerate the tables |
| `tools/formulate.py` | Calculator (Python 3.8+, no other packages) |

```
python3 tools/formulate.py check
python3 tools/formulate.py sheet --line complete --carbonation light --sweetener stevia --flavor peach --liters 1000
python3 tools/formulate.py tables
python3 -m unittest discover tests
```

Licensed under the GNU AGPL v3.0; see [LICENSE](LICENSE).
