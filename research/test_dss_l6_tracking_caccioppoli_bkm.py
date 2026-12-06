from fractions import Fraction
import unittest

from check_dss_l6_tracking_caccioppoli_bkm import (
    geometric_upper_receipts,
    l6_tracking_caccioppoli_bkm_bounds,
    sqrt_upper,
)


class L6TrackingCaccioppoliBkmTests(unittest.TestCase):
    def inputs(self, **overrides):
        values = dict(
            profile_enstrophy_mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(1),
            period=Fraction(1, 2),
            radius=1,
            l6_error_sup_upper=Fraction(1, 100000),
            combined_solution_profile_l6_upper=Fraction(3),
            pressure_operator_l3_upper=Fraction(3),
            profile_gradient_linf_upper=Fraction(1),
            profile_velocity_linf_upper=Fraction(1),
            cutoff_gradient_linf_upper=Fraction(1),
            cutoff_drift_linf_upper=Fraction(1),
            residual_l2_time_integral_upper=Fraction(0),
            periods=5,
            sqrt_scale=10**6,
        )
        values.update(overrides)
        return values

    def test_small_l6_tracking_produces_positive_bkm_bound(self):
        result = l6_tracking_caccioppoli_bkm_bounds(**self.inputs())
        self.assertGreater(result["gradient_spacetime_error_upper"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(result["total_bkm_lower"], 5 * result["per_period_bkm_lower"])

    def test_pressure_flux_is_controlled_quadratically_by_l6_error(self):
        result = l6_tracking_caccioppoli_bkm_bounds(**self.inputs())
        expected = Fraction(1, 2) * 6 * 3 * 3 * Fraction(1, 100000)**2
        self.assertEqual(result["pressure_error_flux_upper"], expected)

    def test_annular_cubic_flux_is_cubic_in_l6_error(self):
        result = l6_tracking_caccioppoli_bkm_bounds(**self.inputs())
        expected = Fraction(1, 2) * 6 * Fraction(1, 100000)**3
        self.assertEqual(result["annular_cubic_flux_upper"], expected)

    def test_exact_profile_has_zero_residual_pairing(self):
        result = l6_tracking_caccioppoli_bkm_bounds(**self.inputs())
        self.assertEqual(result["profile_residual_pairing_upper"], 0)

    def test_bounded_approximate_profile_residual_is_small_when_l6_error_is_small(self):
        result = l6_tracking_caccioppoli_bkm_bounds(
            **self.inputs(residual_l2_time_integral_upper=Fraction(1))
        )
        self.assertGreater(result["per_period_bkm_lower"], 0)

    def test_large_profile_residual_blocks_the_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            l6_tracking_caccioppoli_bkm_bounds(
                **self.inputs(residual_l2_time_integral_upper=Fraction(100))
            )

    def test_zero_l6_error_and_zero_residual_give_zero_gradient_receipt(self):
        result = l6_tracking_caccioppoli_bkm_bounds(
            **self.inputs(l6_error_sup_upper=Fraction(0))
        )
        self.assertEqual(result["gradient_spacetime_error_upper"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)

    def test_impossible_profile_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            l6_tracking_caccioppoli_bkm_bounds(
                **self.inputs(profile_enstrophy_mass_lower=Fraction(2))
            )

    def test_volume_power_receipts_are_conservative(self):
        for radius in (1, 2, 5, 11):
            bounds = geometric_upper_receipts(radius)
            volume_upper = Fraction(704, 21) * radius**3
            self.assertLess(volume_upper**2, bounds["volume_two_thirds_upper"]**3)
            self.assertLess(volume_upper, bounds["volume_one_third_upper"]**3)
            self.assertLess(volume_upper, bounds["volume_one_half_upper"]**2)

    def test_outward_square_root_is_conservative(self):
        value = Fraction(13, 17)
        upper = sqrt_upper(value, 10**6)
        self.assertGreaterEqual(upper**2, value)

    def test_strict_bkm_threshold_rejects_equality(self):
        # Choose C_G so the exact analytic threshold equals the Caccioppoli
        # gradient receipt. Outward rounding must reject equality.
        e = Fraction(1, 1000)
        gradient_squared = 216 * e * e + 12 * e**3
        c_g = Fraction(1, 100) / (6 * gradient_squared)
        with self.assertRaisesRegex(ValueError, "does not clear"):
            l6_tracking_caccioppoli_bkm_bounds(
                profile_enstrophy_mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=c_g,
                period=Fraction(1),
                radius=1,
                l6_error_sup_upper=e,
                combined_solution_profile_l6_upper=Fraction(2),
                pressure_operator_l3_upper=Fraction(1),
                profile_gradient_linf_upper=Fraction(1),
                profile_velocity_linf_upper=Fraction(1),
                cutoff_gradient_linf_upper=Fraction(1),
                cutoff_drift_linf_upper=Fraction(1),
                residual_l2_time_integral_upper=Fraction(0),
                sqrt_scale=10**6,
            )

    def test_rejects_float_and_negative_receipts(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            l6_tracking_caccioppoli_bkm_bounds(
                **self.inputs(l6_error_sup_upper=0.001)
            )
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            l6_tracking_caccioppoli_bkm_bounds(
                **self.inputs(residual_l2_time_integral_upper=Fraction(-1))
            )


if __name__ == "__main__":
    unittest.main()
