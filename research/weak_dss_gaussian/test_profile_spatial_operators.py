import unittest
from fractions import Fraction

from hermite_laguerre_curl_basis import (
    curl_gaussian_vector,
    divergence_gaussian_vector,
    p_var,
    potential_mode_polynomial,
)
from profile_spatial_operators import (
    advective_product,
    laplacian,
    linear_profile_residual,
    radius_squared_poly,
    time_derivative_polynomial,
    y_dot_gradient,
)


ZERO = ({}, {})
ONE = ({(0, 0, 0): Fraction(1)}, {})
ZERO_VECTOR = (ZERO, ZERO, ZERO)


class ProfileSpatialOperatorTests(unittest.TestCase):
    def test_y_dot_gradient_of_constant_gaussian(self):
        vector = (ONE, ZERO, ZERO)
        actual = y_dot_gradient(vector, Fraction(1, 2))
        expected = ((
            {e: -c for e, c in radius_squared_poly().items()}, {}
        ), ZERO, ZERO)
        self.assertEqual(actual, expected)

    def test_laplacian_of_constant_gaussian(self):
        vector = (ONE, ZERO, ZERO)
        actual = laplacian(vector, Fraction(1, 2))
        expected_poly = radius_squared_poly()
        expected_poly[(0, 0, 0)] = expected_poly.get((0, 0, 0), Fraction(0)) - 3
        expected = ((expected_poly, {}), ZERO, ZERO)
        self.assertEqual(actual, expected)

    def test_linear_profile_operator_on_constant_gaussian(self):
        vector = (ONE, ZERO, ZERO)
        actual = linear_profile_residual(vector, Fraction(1, 2))
        expected_poly = {
            (0, 0, 0): Fraction(7, 2),
            (2, 0, 0): Fraction(-3, 2),
            (0, 2, 0): Fraction(-3, 2),
            (0, 0, 2): Fraction(-3, 2),
        }
        expected = ((expected_poly, {}), ZERO, ZERO)
        self.assertEqual(actual, expected)

    def test_advective_product_and_combined_gaussian_decay(self):
        vector = (ONE, ZERO, ZERO)
        actual, decay = advective_product(
            vector, vector, Fraction(1, 2), Fraction(1, 2)
        )
        self.assertEqual(decay, Fraction(1))
        self.assertEqual(actual, (({(1, 0, 0): Fraction(-1)}, {}), ZERO, ZERO))

    def test_time_derivative_is_i_omega(self):
        actual = time_derivative_polynomial((ONE, ZERO, ZERO), Fraction(2))
        self.assertEqual(actual, (({}, {(0, 0, 0): Fraction(2)}), ZERO, ZERO))

    def test_curl_basis_modes_remain_divergence_free(self):
        for label in ((0, 0, 0, 0), (1, 0, 1, 1), (-2, 1, 0, -1)):
            velocity = curl_gaussian_vector(potential_mode_polynomial(*label))
            self.assertEqual(divergence_gaussian_vector(velocity), ZERO)


if __name__ == "__main__":
    unittest.main()
