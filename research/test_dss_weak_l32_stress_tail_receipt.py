import unittest
from fractions import Fraction

from dss_weak_l32_stress_tail_receipt import verify_bounds


class WeakL32PressureTailReceiptTests(unittest.TestCase):
    def test_exact_rational_bounds(self):
        bounds = verify_bounds()
        self.assertEqual(bounds["C_L_upper"], Fraction(429, 1120))
        self.assertEqual(bounds["C_weak_pressure_upper"], Fraction(65, 112))
        self.assertEqual(bounds["C_weak_flux_upper"], Fraction(130, 7))
        self.assertEqual(bounds["C_vel_pressure_upper"], Fraction(39, 80))
        self.assertEqual(bounds["C_vel_flux_upper"], Fraction(78, 5))
        self.assertEqual(bounds["C_pointwise_pressure_upper"], Fraction(5, 8))
        self.assertEqual(bounds["C_pointwise_flux_upper"], Fraction(20, 1))
        self.assertEqual(bounds["pointwise_flux_ratio_R_ge_1_upper"], Fraction(35, 88))
        self.assertEqual(bounds["C_pointwise_weak_pressure_upper"], Fraction(220, 147))
        self.assertEqual(bounds["weighted_ratio_R_ge_1_upper"], Fraction(5, 12))
        self.assertEqual(bounds["weak_product_sum_factor_upper"], Fraction(4, 1))


if __name__ == "__main__":
    unittest.main()
