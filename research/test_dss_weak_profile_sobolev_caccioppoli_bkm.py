import unittest
from fractions import Fraction

from check_dss_weak_profile_sobolev_caccioppoli_bkm import (
    weak_profile_sobolev_caccioppoli_bkm_bounds,
)


BASE = {
    "profile_enstrophy_mass_lower": Fraction(1, 10),
    "gradient_operator_l2_squared_upper": Fraction(1),
    "period": Fraction(1, 2),
    "radius": 1,
    "l32_error_sup_upper": Fraction(1, 1000000),
    "cz_pressure_operator_upper": Fraction(1),
    "combined_weak_l3_upper": Fraction(3),
    "profile_l6_norm_upper": Fraction(2),
    "cutoff_gradient_linf_upper": Fraction(1),
    "cutoff_drift_linf_upper": Fraction(1),
}


class WeakProfileSobolevCaccioppoliTests(unittest.TestCase):
    def run_bounds(self, **updates):
        args = dict(BASE)
        args.update(updates)
        return weak_profile_sobolev_caccioppoli_bkm_bounds(**args)

    def test_small_tracking_clears_bkm_margin_without_local_profile_linf(self):
        result = self.run_bounds(periods=5)
        self.assertGreater(result["bkm_margin_lower"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(result["total_bkm_lower"], 5 * result["per_period_bkm_lower"])

    def test_weak_profile_velocity_receipt_is_used(self):
        first = self.run_bounds(profile_l6_norm_upper=Fraction(2))
        second = self.run_bounds(profile_l6_norm_upper=Fraction(4))
        self.assertGreater(
            second["profile_velocity_term_upper"],
            first["profile_velocity_term_upper"],
        )
        self.assertEqual(
            second["profile_velocity_term_upper"],
            2 * first["profile_velocity_term_upper"],
        )

    def test_sobolev_absorption_coefficient_is_exact(self):
        result = self.run_bounds(
            period=Fraction(2, 3),
            gradient_operator_l2_squared_upper=Fraction(5, 7),
        )
        self.assertEqual(
            result["sobolev_absorption_a_squared"],
            12 * Fraction(2, 3) * Fraction(5, 7),
        )

    def test_pressure_flux_matches_l32_pressure_receipt(self):
        result = self.run_bounds(
            cz_pressure_operator_upper=Fraction(7, 3),
            combined_weak_l3_upper=Fraction(5, 2),
        )
        expected = (
            8 * BASE["period"] * BASE["cutoff_gradient_linf_upper"]
            * Fraction(7, 3) * Fraction(5, 2)
            * BASE["l32_error_sup_upper"] ** 2
        )
        self.assertEqual(result["pressure_flux_upper"], expected)

    def test_residual_pairing_is_linear_in_error_and_residual(self):
        result = self.run_bounds(
            residual_l2_time_integral_upper=Fraction(1, 10),
        )
        self.assertEqual(
            result["residual_pairing_upper"],
            Fraction(1, 250000),
        )

    def test_initial_local_l2_receipt_uses_l32_embedding(self):
        result = self.run_bounds()
        self.assertEqual(
            result["initial_local_l2_squared_upper"],
            16 * BASE["radius"] * BASE["l32_error_sup_upper"] ** 2,
        )

    def test_impossible_profile_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Hodge-period"):
            self.run_bounds(
                profile_enstrophy_mass_lower=Fraction(2),
                gradient_operator_l2_squared_upper=Fraction(1),
                period=Fraction(1, 2),
            )

    def test_large_tracking_error_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "BKM margin"):
            self.run_bounds(l32_error_sup_upper=Fraction(1, 10))

    def test_float_and_boolean_receipts_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(profile_l6_norm_upper=2.0)
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(profile_l6_norm_upper=True)

    def test_positive_receipts_are_required(self):
        with self.assertRaisesRegex(ValueError, "profile L6 norm bound must be positive"):
            self.run_bounds(profile_l6_norm_upper=0)
        with self.assertRaisesRegex(ValueError, "C_T must be positive"):
            self.run_bounds(cz_pressure_operator_upper=0)

    def test_geometry_receipts_are_conservative(self):
        result = self.run_bounds(radius=3)
        self.assertEqual(result["volume_one_third_upper"], 12)
        self.assertEqual(result["volume_one_sixth_upper"], 6)

    def test_period_count_and_radius_are_validated(self):
        with self.assertRaisesRegex(ValueError, "radius"):
            self.run_bounds(radius=True)
        with self.assertRaisesRegex(ValueError, "periods"):
            self.run_bounds(periods=0)


if __name__ == "__main__":
    unittest.main()
