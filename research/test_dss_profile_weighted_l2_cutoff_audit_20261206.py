import unittest
from fractions import Fraction

from research.check_dss_profile_weighted_l2_cutoff_audit_20261206 import (
    cutoff_remainder_factors,
    radial_envelope_constants,
    weight_coefficients,
)


class WeightedDSSCutoffAuditTests(unittest.TestCase):
    def test_exact_weight_identities_and_bounds(self):
        grid = (
            Fraction(0), Fraction(1,  100), Fraction(1, 2),
            Fraction(1), Fraction(2), Fraction(10), Fraction(100),
            Fraction(10_000),
        )
        for x in grid:
            grad_sq, drift, linear = weight_coefficients(x)
            self.assertLessEqual(grad_sq, 1)
            self.assertGreaterEqual(drift, 1)
            self.assertLessEqual(drift, 3)
            self.assertLessEqual(abs(linear), Fraction(1, 4))

    def test_radial_envelope_constants(self):
        constants = radial_envelope_constants()
        self.assertEqual(constants["weighted_energy_total"], Fraction(4, 3))
        self.assertEqual(constants["weighted_gradient_total"], Fraction(2, 3))
        self.assertEqual(constants["weighted_tensor_L2_squared"], Fraction(2, 3))
        self.assertEqual(constants["weighted_energy_tail"], 1)
        self.assertEqual(constants["weighted_gradient_tail"], Fraction(1, 3))

    def test_cutoff_remainders_have_correct_exact_powers(self):
        for radius in (1, 2, 4, 8, 16):
            r = Fraction(radius)
            factors = cutoff_remainder_factors(r)
            self.assertEqual(factors["drift"], 1 / r)
            self.assertEqual(factors["diffusion"], 1 / r**3)
            self.assertEqual(factors["convection"], 1 / r**2)
            self.assertEqual(factors["pressure"], 1 / r)

    def test_cutoff_remainders_decay_monotonically(self):
        previous = cutoff_remainder_factors(Fraction(1))
        for radius in (2, 4, 8, 16, 32):
            current = cutoff_remainder_factors(Fraction(radius))
            for key in previous:
                self.assertLess(current[key], previous[key])
            previous = current

    def test_invalid_radius_is_rejected(self):
        with self.assertRaises(ValueError):
            cutoff_remainder_factors(Fraction(9, 10))

    def test_negative_radius_squared_is_rejected(self):
        with self.assertRaises(ValueError):
            weight_coefficients(Fraction(-1, 10))


if __name__ == "__main__":
    unittest.main(verbosity=2)
