from fractions import Fraction
import unittest

from check_dss_lorentz_l31_pressure_bkm import (
    lorentz_l31_caccioppoli_bkm_bounds,
    sqrt_upper,
)


class LorentzL31PressureBkmTests(unittest.TestCase):
    def inputs(self, **overrides):
        values = dict(
            profile_enstrophy_mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(1),
            period=Fraction(1, 2),
            radius=1,
            l31_error_sup_upper=Fraction(1, 100000),
            lorentz_to_l3_upper=Fraction(2),
            combined_weak_l3_upper=Fraction(3),
            pressure_pairing_constant_upper=Fraction(4),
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

    def test_small_l31_tracking_produces_positive_bkm_bound(self):
        result = lorentz_l31_caccioppoli_bkm_bounds(**self.inputs())
        self.assertGreater(result["gradient_spacetime_error_upper"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(result["total_bkm_lower"], 5 * result["per_period_bkm_lower"])

    def test_pressure_flux_is_quadratic_in_l31_error(self):
        result = lorentz_l31_caccioppoli_bkm_bounds(**self.inputs())
        self.assertEqual(
            result["pressure_error_flux_upper"],
            Fraction(1, 2) * 4 * 3 * Fraction(1, 100000)**2,
        )

    def test_cubic_flux_is_cubic_after_lorentz_embedding(self):
        result = lorentz_l31_caccioppoli_bkm_bounds(**self.inputs())
        self.assertEqual(
            result["annular_cubic_flux_upper"],
            Fraction(1, 2) * (2 * Fraction(1, 100000))**3,
        )

    def test_residual_pairing_is_linear_in_error(self):
        result = lorentz_l31_caccioppoli_bkm_bounds(
            **self.inputs(residual_l2_time_integral_upper=Fraction(1))
        )
        self.assertEqual(
            result["profile_residual_pairing_upper"],
            2 * 2 * Fraction(1, 100000),
        )
        self.assertGreater(result["per_period_bkm_lower"], 0)

    def test_large_residual_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            lorentz_l31_caccioppoli_bkm_bounds(
                **self.inputs(residual_l2_time_integral_upper=Fraction(100))
            )

    def test_impossible_profile_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            lorentz_l31_caccioppoli_bkm_bounds(
                **self.inputs(profile_enstrophy_mass_lower=Fraction(2))
            )

    def test_volume_receipts_are_conservative(self):
        for radius in (1, 2, 5, 11):
            v = Fraction(704, 21) * radius**3
            self.assertLess(v, (4 * radius)**3)
            self.assertLess(v, (2 * radius)**6)

    def test_outward_square_root_is_conservative(self):
        value = Fraction(17, 23)
        upper = sqrt_upper(value, 10**6)
        self.assertGreaterEqual(upper**2, value)

    def test_strict_bkm_threshold_rejects_equality(self):
        e = Fraction(1, 1000)
        gradient_squared = 50 * e * e + 2 * e**3
        c_g = Fraction(1, 100) / (6 * gradient_squared)
        with self.assertRaisesRegex(ValueError, "does not clear"):
            lorentz_l31_caccioppoli_bkm_bounds(
                profile_enstrophy_mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=c_g,
                period=Fraction(1),
                radius=1,
                l31_error_sup_upper=e,
                lorentz_to_l3_upper=Fraction(1),
                combined_weak_l3_upper=Fraction(2),
                pressure_pairing_constant_upper=Fraction(1),
                profile_gradient_linf_upper=Fraction(1),
                profile_velocity_linf_upper=Fraction(1),
                cutoff_gradient_linf_upper=Fraction(1),
                cutoff_drift_linf_upper=Fraction(1),
                residual_l2_time_integral_upper=Fraction(0),
                sqrt_scale=10**6,
            )

    def test_rejects_float_and_negative_receipts(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            lorentz_l31_caccioppoli_bkm_bounds(
                **self.inputs(l31_error_sup_upper=0.001)
            )
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            lorentz_l31_caccioppoli_bkm_bounds(
                **self.inputs(residual_l2_time_integral_upper=Fraction(-1))
            )


if __name__ == "__main__":
    unittest.main()
