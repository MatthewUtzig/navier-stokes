import unittest
from fractions import Fraction

from check_dss_caccioppoli_factor_two_audit import (
    corrected_gradient_budget,
    expanded_corrected_receipt,
    sqrt_upper,
)


class CorrectedDSSCaccioppoliAbsorptionTests(unittest.TestCase):
    def test_pure_absorption_saturates_corrected_factor_four(self):
        # (1/2) G^2 <= a*e*G permits G=2 when a=e=1.
        g = Fraction(2)
        self.assertEqual(Fraction(1, 2) * g * g, g)
        corrected = corrected_gradient_budget(
            initial_energy_upper=0,
            base_budget_upper=0,
            absorption_a_squared_upper=1,
            residual_b_upper=0,
            error_upper=1,
        )
        self.assertEqual(corrected, 4)
        # The PR's displayed a^2*e^2-only contribution is 1 and is insufficient.
        self.assertLess(Fraction(1), g * g)

    def test_general_absorption_budget_is_exact_fraction(self):
        result = corrected_gradient_budget(
            initial_energy_upper=Fraction(3, 7),
            base_budget_upper=Fraction(5, 11),
            absorption_a_squared_upper=Fraction(2, 3),
            residual_b_upper=Fraction(7, 13),
            error_upper=Fraction(1, 5),
        )
        expected = (
            2 * Fraction(3, 7)
            + 4 * Fraction(5, 11)
            + 4 * (Fraction(2, 3) + Fraction(7, 13)) * Fraction(1, 25)
        )
        self.assertEqual(result, expected)
        self.assertIsInstance(result, Fraction)

    def test_expanded_receipt_matches_direct_periodwise_budget(self):
        result = expanded_corrected_receipt(
            period=Fraction(1, 2),
            radius=2,
            error_upper=Fraction(1, 1000),
            gradient_operator_l2_squared_upper=Fraction(5, 7),
            cutoff_gradient_upper=Fraction(3, 4),
            cutoff_drift_upper=Fraction(2, 5),
            profile_l6_upper=Fraction(7, 3),
            pressure_operator_upper=Fraction(4, 5),
            combined_weak_l3_upper=Fraction(5, 2),
            residual_l2_time_integral_upper=Fraction(1, 9),
        )
        self.assertEqual(
            result["corrected_gradient_squared_upper"],
            result["expanded_gradient_squared_upper"],
        )
        self.assertEqual(result["cubic_coefficient"], Fraction(32 * 1 * 3, 8))
        self.assertEqual(result["residual_coefficient"], 32)

    def test_zero_tracking_error_gives_zero_budget_when_residual_pairing_vanishes(self):
        result = expanded_corrected_receipt(
            period=1, radius=1, error_upper=0,
            gradient_operator_l2_squared_upper=1,
            cutoff_gradient_upper=1, cutoff_drift_upper=1,
            profile_l6_upper=1, pressure_operator_upper=1,
            combined_weak_l3_upper=1, residual_l2_time_integral_upper=9,
        )
        self.assertEqual(result["corrected_gradient_squared_upper"], 0)

    def test_sqrt_upper_is_a_certified_rational_ceiling(self):
        upper = sqrt_upper(Fraction(3, 7), scale=10**6)
        self.assertGreaterEqual(upper * upper, Fraction(3, 7))
        self.assertLess((upper - Fraction(1, 10**6)) ** 2, Fraction(3, 7))

    def test_float_and_boolean_receipts_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            corrected_gradient_budget(
                initial_energy_upper=0.0, base_budget_upper=0,
                absorption_a_squared_upper=1, residual_b_upper=0,
                error_upper=1,
            )
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            corrected_gradient_budget(
                initial_energy_upper=False, base_budget_upper=0,
                absorption_a_squared_upper=1, residual_b_upper=0,
                error_upper=1,
            )

    def test_radius_and_scale_must_be_positive_integers(self):
        with self.assertRaisesRegex(ValueError, "radius"):
            expanded_corrected_receipt(
                period=1, radius=True, error_upper=0,
                gradient_operator_l2_squared_upper=1,
                cutoff_gradient_upper=1, cutoff_drift_upper=1,
                profile_l6_upper=1, pressure_operator_upper=1,
                combined_weak_l3_upper=1,
            )
        with self.assertRaisesRegex(ValueError, "scale"):
            sqrt_upper(1, scale=True)


if __name__ == "__main__":
    unittest.main()
