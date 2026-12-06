import unittest
from fractions import Fraction


def weight_coefficients(radius_squared: Fraction):
    """Exact coefficients for rho(y)=(1+|y|^2)^-1."""
    x = Fraction(radius_squared)
    if x < 0:
        raise ValueError("radius_squared must be nonnegative")
    one_plus_x = 1 + x
    grad_log_rho_squared = 4 * x / (one_plus_x * one_plus_x)
    drift_divergence_ratio = (3 + x) / one_plus_x
    linear_energy_coefficient = (x - 1) / (4 * one_plus_x)
    return grad_log_rho_squared, drift_divergence_ratio, linear_energy_coefficient


class DSSProfileWeightedUniquenessAlgebraTests(unittest.TestCase):
    def test_exact_weight_identities_on_rational_grid(self):
        for x in map(Fraction, (0, Fraction(1, 100), Fraction(1, 2), 1, 2, 10, 100, 10_000)):
            grad_sq, drift, linear = weight_coefficients(x)
            one_plus_x = 1 + x
            self.assertEqual(1 - grad_sq, (x - 1) ** 2 / (one_plus_x ** 2))
            self.assertEqual(drift - 1, 2 / one_plus_x)
            self.assertEqual(3 - drift, 2 * x / one_plus_x)
            self.assertEqual(linear, (x - 1) / (4 * one_plus_x))

    def test_gradient_log_weight_bound(self):
        for x in map(Fraction, (0, Fraction(1, 100), Fraction(1, 2), 1, 2, 10, 100, 10_000)):
            grad_sq, _, _ = weight_coefficients(x)
            self.assertLessEqual(grad_sq, 1)

    def test_drift_divergence_ratio_is_between_one_and_three(self):
        for x in map(Fraction, (0, Fraction(1, 100), Fraction(1, 2), 1, 2, 10, 100, 10_000)):
            _, drift, _ = weight_coefficients(x)
            self.assertGreaterEqual(drift, 1)
            self.assertLessEqual(drift, 3)

    def test_linear_energy_coefficient_is_bounded_by_one_quarter(self):
        for x in map(Fraction, (0, Fraction(1, 100), Fraction(1, 2), 1, 2, 10, 100, 10_000)):
            _, _, linear = weight_coefficients(x)
            self.assertLessEqual(abs(linear), Fraction(1, 4))

    def test_negative_radius_squared_is_rejected(self):
        with self.assertRaises(ValueError):
            weight_coefficients(Fraction(-1, 10))


if __name__ == "__main__":
    unittest.main(verbosity=2)
