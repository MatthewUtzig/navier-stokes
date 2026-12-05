import unittest
from fractions import Fraction

from check_dss_lorentz_l32_pressure_bkm import (
    lorentz_l32_caccioppoli_bkm_bounds,
    sqrt_upper,
)


BASE = {
    "profile_enstrophy_mass_lower": Fraction(1, 10),
    "gradient_operator_l2_squared_upper": Fraction(1),
    "period": Fraction(1, 2),
    "radius": 1,
    "l32_error_sup_upper": Fraction(1, 100000),
    "cz_pressure_operator_upper": Fraction(1),
    "combined_weak_l3_upper": Fraction(3),
    "profile_gradient_linf_upper": Fraction(1),
    "profile_velocity_linf_upper": Fraction(1),
    "cutoff_gradient_linf_upper": Fraction(1),
    "cutoff_drift_linf_upper": Fraction(1),
}


class LorentzL32PressureBkmTests(unittest.TestCase):
    def run_bounds(self, **updates):
        args = dict(BASE)
        args.update(updates)
        return lorentz_l32_caccioppoli_bkm_bounds(**args)

    def test_small_l32_tracking_clears_bkm_margin(self):
        result = self.run_bounds(periods=5)
        self.assertGreater(result["bkm_margin_lower"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(
            result["total_bkm_lower"],
            5 * result["per_period_bkm_lower"],
        )

    def test_embedding_receipt_is_two(self):
        result = self.run_bounds()
        self.assertEqual(result["lorentz_to_l3_upper"], 2)
        self.assertEqual(result["l3_error_upper"], Fraction(1, 50000))

    def test_pressure_pairing_constant_is_four_times_cz_norm(self):
        result = self.run_bounds(cz_pressure_operator_upper=Fraction(7, 3))
        self.assertEqual(
            result["pressure_pairing_constant_upper"],
            Fraction(28, 3),
        )

    def test_pressure_flux_is_quadratic_in_l32_error(self):
        first = self.run_bounds(l32_error_sup_upper=Fraction(1, 100000))
        second = self.run_bounds(l32_error_sup_upper=Fraction(1, 200000))
        self.assertEqual(
            first["pressure_error_flux_upper"],
            4 * second["pressure_error_flux_upper"],
        )

    def test_residual_pairing_is_linear_in_error_and_residual(self):
        result = self.run_bounds(
            l32_error_sup_upper=Fraction(1, 100000),
            residual_l2_time_integral_upper=Fraction(1, 10),
        )
        self.assertEqual(
            result["profile_residual_pairing_upper"],
            Fraction(1, 250000),
        )

    def test_impossible_profile_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Hodge-period"):
            self.run_bounds(
                profile_enstrophy_mass_lower=Fraction(2),
                gradient_operator_l2_squared_upper=Fraction(1),
                period=Fraction(1, 2),
            )

    def test_large_l32_error_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "BKM margin"):
            self.run_bounds(l32_error_sup_upper=Fraction(1, 10))

    def test_float_and_boolean_receipts_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(l32_error_sup_upper=0.00001)
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(cz_pressure_operator_upper=True)

    def test_nonpositive_pressure_operator_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "C_T must be positive"):
            self.run_bounds(cz_pressure_operator_upper=0)

    def test_outward_square_root_is_conservative(self):
        value = Fraction(17, 13)
        result = sqrt_upper(value, scale=10000)
        self.assertGreaterEqual(result * result, value)
        if result >= Fraction(1, 10000):
            self.assertLess((result - Fraction(1, 10000)) ** 2, value)

    def test_volume_receipts_are_conservative(self):
        result = self.run_bounds(radius=3)
        self.assertEqual(result["volume_one_third_upper"], 12)
        self.assertEqual(result["volume_one_sixth_upper"], 6)

    def test_invalid_radius_and_period_count_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "radius"):
            self.run_bounds(radius=True)
        with self.assertRaisesRegex(ValueError, "periods"):
            self.run_bounds(periods=0)


if __name__ == "__main__":
    unittest.main()
