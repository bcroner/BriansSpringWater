# SPDX-License-Identifier: AGPL-3.0-or-later
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import formulate as f
import level


class Level(unittest.TestCase):
    def test_within_budget(self):
        self.assertGreaterEqual(level.budget()["left"], 0)

    def test_bath_cycle_hand_check(self):
        # 4.70 MJ bath + 4.51 MJ product + 0.69 MJ glass = 9.91 MJ at 2,550 W = 64.7 min, + 35
        self.assertAlmostEqual(level.bath_cycle_min(), 99.7, delta=0.3)

    def test_every_ingredient_priced(self):
        for p in f.all_products():
            level.bottle_cost(p)

    def test_tables_are_current(self):
        self.assertEqual((f.ROOT / "LEVEL_10K_TABLES.md").read_text(encoding="utf-8"), level.tables())


if __name__ == "__main__":
    unittest.main()
