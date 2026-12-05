from fractions import Fraction
import unittest

from check_dss_local_tail_pressure_bkm import (
    local_tail_pressure_caccioppoli_bkm_bounds,
    sqrt_upper,
)


class LocalTailPressureBkmTests(unittest.TestCase):
    def inputs(self, **overrides):
        values = dict(
            profile_enstrophy_mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(1),
            period=Fraction(1, 2),
            radius=1,
            local_l6_error_sup_upper=Fraction(1, 100000),
            local_combined_l6_upper=Fraction(3),
            pressure_operator_l3_upper=Fraction(3),
            far_stress_rminus2_upper=Fraction(1),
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

    def test_small_local_error_and_tail_receipt_clear_bkm_margin(self):
        result = local_tail_pressure_caccioppoli_bkm_bounds(**self.inputs())
        self.assertGreater(result["gradient_spacetime_error_upper"], 0)
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(result["total_bkm_lower"], 5 * result["per_period_bkm_lower"])

    def test_near_pressure_is_quadratic_in_local_l6_error(self):
        result = local_tail_pressure_caccioppoli_bkm_bounds(**self.inputs())
        self.assertEqual(
            result["near_pressure_flux_upper"],
            Fraction(1, 2) * 6 * 3 * 3 * Fraction(1, 100000)**2,
        )

    def test_far_pressure_is_linear_in_tail_and_local_error(self):
        result = local_tail_pressure_caccioppoli_bkm_bounds(**self.inputs())
        self.assertEqual(
            result["far_pressure_flux_upper"],
            Fraction(1, 2) * Fraction(352, 7) * Fraction(1, 100000),
        )

    def test_zero_tail_stress_removes_far_pressure_term(self):
        result = local_tail_pressure_caccioppoli_bkm_bounds(
            **self.inputs(far_stress_rminus2_upper=Fraction(0))
        )
        self.assertEqual(result["far_pressure_flux_upper"], 0)

    def test_large_tail_stress_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            local_tail_pressure_caccioppoli_bkm_bounds(
                **self.inputs(far_stress_rminus2_upper=Fraction(1000))
            )

    def test_large_profile_residual_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            local_tail_pressure_caccioppoli_bkm_bounds(
                **self.inputs(residual_l2_time_integral_upper=Fraction(100))
            )

    def test_impossible_profile_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            local_tail_pressure_caccioppoli_bkm_bounds(
                **self.inputs(profile_enstrophy_mass_lower=Fraction(2))
            )

    def test_outward_square_root_is_conservative(self):
        value = Fraction(11, 19)
        self.assertGreaterEqual(sqrt_upper(value, 10**6) ** 2, value)

    def test_strict_bkm_threshold_rejects_equality(self):
        e = Fraction(1, 1000)
        # For C_F=0, R=P=1, C_phi=1, M6=C_P=3 and
        # Gamma_W=M_W=D_phi=1, the exact receipt is
        # G^2 = 384 e^2 + 12 e^3.
        g2 = 384 * e * e + 12 * e**3
        c_g = Fraction(1, 100) / (6 * g2)
        with self.assertRaisesRegex(ValueError, "does not clear"):
            local_tail_pressure_caccioppoli_bkm_bounds(
                profile_enstrophy_mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=c_g,
                period=Fraction(1),
                radius=1,
                local_l6_error_sup_upper=e,
                local_combined_l6_upper=Fraction(3),
                pressure_operator_l3_upper=Fraction(3),
                far_stress_rminus2_upper=Fraction(0),
                profile_gradient_linf_upper=Fraction(1),
                profile_velocity_linf_upper=Fraction(1),
                cutoff_gradient_linf_upper=Fraction(1),
                cutoff_drift_linf_upper=Fraction(1),
                residual_l2_time_integral_upper=Fraction(0),
                sqrt_scale=10**6,
            )


if __name__ == "__main__":
    unittest.main()
