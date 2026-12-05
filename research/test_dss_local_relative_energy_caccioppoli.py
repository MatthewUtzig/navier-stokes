from fractions import Fraction
import unittest

from check_dss_local_relative_energy_caccioppoli import (
    local_caccioppoli_bkm_bounds,
    rigid_rotation_sharpness_witness,
    scaling_obstruction_exponents,
    sqrt_upper,
)


class LocalRelativeEnergyCaccioppoliTests(unittest.TestCase):
    def inputs(self, **overrides):
        values = dict(
            profile_enstrophy_mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(2),
            period=Fraction(3, 5),
            radius=2,
            initial_local_l2_squared_upper=Fraction(1, 10**6),
            profile_gradient_linf_upper=Fraction(1, 2),
            profile_velocity_linf_upper=Fraction(1),
            cutoff_gradient_linf_upper=Fraction(1),
            cutoff_drift_linf_upper=Fraction(1),
            error_l2_ball_time_integral_upper=Fraction(1, 10**6),
            error_l2_annulus_time_integral_upper=Fraction(1, 10**6),
            error_l3_annulus_cubed_time_integral_upper=Fraction(1, 10**6),
            pressure_error_flux_time_integral_upper=Fraction(1, 10**6),
            residual_error_pairing_time_integral_upper=Fraction(1, 10**6),
            periods=4,
            sqrt_scale=10**6,
        )
        values.update(overrides)
        return values

    def test_small_flux_receipts_produce_positive_bkm_bound(self):
        result = local_caccioppoli_bkm_bounds(**self.inputs())
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(result["total_bkm_lower"], 4 * result["per_period_bkm_lower"])
        self.assertEqual(
            result["gradient_squared_upper"],
            Fraction(1, 10**6) + 2 * result["caccioppoli_budget_upper"],
        )

    def test_budget_coefficients_match_local_energy_identity(self):
        result = local_caccioppoli_bkm_bounds(**self.inputs())
        # (1/4 + 1/2)*1e-6 + (2 + 1 + 1/2)*1e-6
        # + 1e-6 + 2e-6 + 1e-6 = 8.25e-6.
        self.assertEqual(result["caccioppoli_budget_upper"], Fraction(33, 4 * 10**6))

    def test_zero_error_receipts_recover_profile_mass_bound(self):
        zero = {
            "initial_local_l2_squared_upper": Fraction(0),
            "error_l2_ball_time_integral_upper": Fraction(0),
            "error_l2_annulus_time_integral_upper": Fraction(0),
            "error_l3_annulus_cubed_time_integral_upper": Fraction(0),
            "pressure_error_flux_time_integral_upper": Fraction(0),
            "residual_error_pairing_time_integral_upper": Fraction(0),
        }
        result = local_caccioppoli_bkm_bounds(**self.inputs(**zero))
        self.assertEqual(result["gradient_spacetime_error_upper"], 0)
        self.assertEqual(
            result["residual_margin_lower"],
            result["profile_phase_mass_lower"],
        )

    def test_pressure_flux_is_not_omitted(self):
        with self.assertRaisesRegex(ValueError, "exhausts"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(pressure_error_flux_time_integral_upper=Fraction(1, 10))
            )

    def test_cubic_annular_flux_is_not_omitted(self):
        with self.assertRaisesRegex(ValueError, "exhausts"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(error_l3_annulus_cubed_time_integral_upper=Fraction(1, 10))
            )

    def test_large_profile_residual_pairing_blocks_bkm_transfer(self):
        with self.assertRaisesRegex(ValueError, "exhausts"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(residual_error_pairing_time_integral_upper=Fraction(1, 10))
            )

    def test_rejects_impossible_profile_enstrophy_mass_receipt(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(profile_enstrophy_mass_lower=Fraction(5))
            )

    def test_strict_threshold_is_required(self):
        # At the exact analytic threshold, the BKM margin is zero. Outward
        # rounding must not turn equality into a positive certificate.
        with self.assertRaisesRegex(ValueError, "exhausts"):
            local_caccioppoli_bkm_bounds(
                profile_enstrophy_mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=Fraction(1),
                period=Fraction(1),
                radius=1,
                initial_local_l2_squared_upper=Fraction(1, 600),
                profile_gradient_linf_upper=Fraction(0),
                profile_velocity_linf_upper=Fraction(0),
                cutoff_gradient_linf_upper=Fraction(0),
                cutoff_drift_linf_upper=Fraction(0),
                error_l2_ball_time_integral_upper=Fraction(0),
                error_l2_annulus_time_integral_upper=Fraction(0),
                error_l3_annulus_cubed_time_integral_upper=Fraction(0),
                pressure_error_flux_time_integral_upper=Fraction(0),
                residual_error_pairing_time_integral_upper=Fraction(0),
                sqrt_scale=10**6,
            )

    def test_outward_square_root_is_an_upper_bound(self):
        value = Fraction(7, 11)
        upper = sqrt_upper(value, scale=10**6)
        self.assertGreaterEqual(upper * upper, value)

    def test_spectral_operator_vorticity_constant_four_is_sharp(self):
        witness = rigid_rotation_sharpness_witness()
        self.assertEqual(witness["gradient_operator_norm_squared"], 1)
        self.assertEqual(witness["curl_squared"], 4)
        self.assertEqual(witness["ratio"], 4)
        self.assertGreater(witness["ratio"], 3)

    def test_scaling_obstruction_exponents(self):
        exponents = scaling_obstruction_exponents(Fraction(1, 4))
        self.assertEqual(exponents["l2_squared_exponent"], Fraction(-1, 2))
        self.assertEqual(exponents["gradient_l2_squared_exponent"], Fraction(3, 2))
        self.assertEqual(exponents["l3_cubed_exponent"], Fraction(3, 4))

    def test_scaling_obstruction_rejects_endpoint(self):
        with self.assertRaisesRegex(ValueError, "strictly below"):
            scaling_obstruction_exponents(Fraction(1, 2))

    def test_rejects_nonrational_or_negative_receipts(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(initial_local_l2_squared_upper=0.1)
            )
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            local_caccioppoli_bkm_bounds(
                **self.inputs(error_l3_annulus_cubed_time_integral_upper=Fraction(-1))
            )


if __name__ == "__main__":
    unittest.main()
