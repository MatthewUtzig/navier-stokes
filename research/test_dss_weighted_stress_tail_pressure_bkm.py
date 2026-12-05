import unittest
from fractions import Fraction

from check_dss_weighted_stress_tail_pressure_bkm import (
    h1_weighted_tail_upper,
    pointwise_rminus2_weighted_tail_upper,
    pressure_operator_l3_upper_from_directional_riesz_norm,
    weighted_tail_pressure_caccioppoli_bkm_bounds,
)


BASE = {
    "profile_enstrophy_mass_lower": Fraction(1, 10),
    "gradient_operator_l2_squared_upper": Fraction(1),
    "period": Fraction(1, 2),
    "radius": 1,
    "local_l6_error_sup_upper": Fraction(1, 100000),
    "local_combined_l6_upper": Fraction(3),
    "pressure_operator_l3_upper": pressure_operator_l3_upper_from_directional_riesz_norm(),
    "weighted_stress_tail_integral_upper": Fraction(1, 10000),
    "profile_gradient_linf_upper": Fraction(1),
    "profile_velocity_linf_upper": Fraction(1),
    "cutoff_gradient_linf_upper": Fraction(1),
    "cutoff_drift_linf_upper": Fraction(1),
    "residual_l2_time_integral_upper": Fraction(0),
    "periods": 5,
    "sqrt_scale": 10**6,
}


class WeightedStressTailPressureTests(unittest.TestCase):
    def run_bounds(self, **updates):
        values = dict(BASE)
        values.update(updates)
        return weighted_tail_pressure_caccioppoli_bkm_bounds(**values)

    def test_l3_pressure_operator_bound_from_riesz_norm_is_27(self):
        self.assertEqual(pressure_operator_l3_upper_from_directional_riesz_norm(), 27)

    def test_near_pressure_uses_explicit_27_operator_bound(self):
        result = self.run_bounds()
        expected = (
            6 * BASE["period"] * BASE["radius"] ** 2 * 27
            * BASE["local_combined_l6_upper"]
            * BASE["local_l6_error_sup_upper"] ** 2
        )
        self.assertEqual(result["near_pressure_flux_upper"], expected)

    def test_time_integrated_tail_is_not_multiplied_by_period_again(self):
        first = self.run_bounds(period=Fraction(1, 2))
        second = self.run_bounds(period=1)
        self.assertEqual(
            first["far_pressure_flux_upper"],
            second["far_pressure_flux_upper"],
        )

    def test_uniform_weighted_tail_clears_bkm_margin(self):
        result = self.run_bounds()
        self.assertGreater(result["far_pressure_flux_upper"], 0)
        self.assertGreater(result["bkm_margin_lower"], 0)
        self.assertEqual(
            result["total_bkm_lower"],
            5 * result["per_period_bkm_lower"],
        )

    def test_far_pressure_is_linear_in_time_integrated_tail(self):
        first = self.run_bounds(weighted_stress_tail_integral_upper=Fraction(1, 10000))
        second = self.run_bounds(weighted_stress_tail_integral_upper=Fraction(3, 10000))
        self.assertEqual(
            second["far_pressure_flux_upper"],
            3 * first["far_pressure_flux_upper"],
        )

    def test_pointwise_rminus2_envelope_recovers_pr735_constant(self):
        p = Fraction(1, 2)
        radius = 2
        cf = Fraction(3, 5)
        e = Fraction(1, 100)
        tail = pointwise_rminus2_weighted_tail_upper(
            period=p, radius=radius, stress_coefficient=cf
        )
        generalized_flux = 128 * radius**3 * e * tail
        original_flux = Fraction(352, 7) * p * cf * radius * e
        self.assertEqual(generalized_flux, original_flux)

    def test_hardy_h1_bridge_produces_rational_tail_receipt(self):
        result = h1_weighted_tail_upper(
            radius=2,
            error_gradient_time_l2_squared_upper=1,
            velocity_gradient_time_l2_squared_upper=4,
            profile_gradient_time_l2_squared_upper=9,
            sqrt_scale=1000,
        )
        self.assertEqual(result, Fraction(5, 2))

    def test_zero_weighted_tail_removes_far_pressure_term(self):
        result = self.run_bounds(weighted_stress_tail_integral_upper=0)
        self.assertEqual(result["far_pressure_flux_upper"], 0)

    def test_large_weighted_tail_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            self.run_bounds(weighted_stress_tail_integral_upper=Fraction(1000))

    def test_large_residual_blocks_bkm_margin(self):
        with self.assertRaisesRegex(ValueError, "does not clear"):
            self.run_bounds(residual_l2_time_integral_upper=Fraction(100))

    def test_impossible_enstrophy_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Hodge-period"):
            self.run_bounds(profile_enstrophy_mass_lower=Fraction(2))

    def test_float_and_boolean_receipts_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(weighted_stress_tail_integral_upper=0.5)
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            self.run_bounds(weighted_stress_tail_integral_upper=True)

    def test_radius_validation(self):
        with self.assertRaisesRegex(ValueError, "radius"):
            self.run_bounds(radius=True)


if __name__ == "__main__":
    unittest.main()
