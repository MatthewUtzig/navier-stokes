"""Regression test for the shrinking-radius pressure debt obstruction."""
import unittest
from fractions import Fraction as F

from check_pressure_shrinking_radius_debt import budgets


class TestShrinkingRadiusDebt(unittest.TestCase):
    def test_energy_budget_bounded_weighted_debt_unbounded(self):
        previous = F(0)
        for n in (1, 2, 4, 8, 12, 16):
            energy, debt = budgets(n)
            self.assertLess(energy, 1)
            self.assertGreater(debt, previous)
            previous = debt

    def test_exact_closed_form(self):
        energy, debt = budgets(10)
        self.assertEqual(energy, 1 - F(1, 2**10))
        self.assertEqual(debt, (4**11 - 4) // 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
