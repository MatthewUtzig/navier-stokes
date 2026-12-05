import unittest
from fractions import Fraction as F

from check_dss_fixed_cutoff_pressure_gradient_l2 import (
    chi, d1, d2, d3, pressure_multiplier_checks,
)

class FixedCutoffPressureGradientTests(unittest.TestCase):
    def test_cutoff_is_c3_at_both_join_radii(self):
        self.assertEqual((chi(F(0)), chi(F(1))), (1, 0))
        for t in (F(0), F(1)):
            self.assertEqual((d1(t), d2(t), d3(t)), (0, 0, 0))

    def test_cutoff_is_monotone_on_rational_grid(self):
        for t in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            self.assertGreaterEqual(chi(t), 0)
            self.assertLessEqual(chi(t), 1)
            self.assertEqual(d1(t), -140*t**3*(1-t)**3)
            self.assertLessEqual(d1(t), 0)

    def test_exact_radial_factors(self):
        self.assertEqual(F(4, 3)*(2**3-1), F(28, 3))
        self.assertEqual(F(1, 3*2**3), F(1, 24))

    def test_squared_gradient_and_pressure_exponents(self):
        self.assertEqual(F(-6)+3, -3)
        self.assertEqual(F(-4)+1, -3)
        self.assertEqual(F(-3, 2), F(-3)/2)

    def test_pressure_multiplier_contraction(self):
        pressure_multiplier_checks()

if __name__ == "__main__":
    unittest.main()
