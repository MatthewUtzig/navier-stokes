import unittest
from fractions import Fraction
from cmath import exp
from math import cos, sin

from hermite_laguerre_curl_basis import (
    conjugate_label,
    c_conjugate,
    curl_gaussian_vector,
    divergence_gaussian_vector,
    is_zero_vector_poly,
    enumerate_mode_labels,
    mode_degree,
    mode_weight,
    potential_mode_polynomial,
    scalar_mode_polynomial,
    twisted_frequency_expression,
)


def eval_poly(poly, point):
    x, y, z = point
    return sum(float(c) * x**i * y**j * z**k for (i, j, k), c in poly.items())


def eval_cpoly(poly, point):
    return eval_poly(poly[0], point) + 1j * eval_poly(poly[1], point)


def eval_vector_mode(vector_poly, point):
    from math import exp as real_exp
    x, y, z = point
    gaussian = real_exp(-(x*x + y*y + z*z) / 2)
    return tuple(eval_cpoly(component, point) * gaussian for component in vector_poly)


class HermiteLaguerreCurlBasisTests(unittest.TestCase):
    def test_curl_modes_are_exactly_divergence_free(self):
        for m in range(-2, 3):
            for n in range(3):
                for k in range(3):
                    for sigma in (-1, 0, 1):
                        potential = potential_mode_polynomial(m, n, k, sigma)
                        velocity = curl_gaussian_vector(potential)
                        divergence = divergence_gaussian_vector(velocity)
                        self.assertEqual(divergence, ({}, {}), (m, n, k, sigma))

    def test_representative_modes_are_nonzero(self):
        for label in ((0, 0, 0, 0), (1, 0, 0, 0), (-1, 1, 0, 1), (2, 1, 2, -1)):
            velocity = curl_gaussian_vector(potential_mode_polynomial(*label))
            self.assertFalse(is_zero_vector_poly(velocity), label)

    def test_conjugate_labels_give_conjugate_velocity_polynomials(self):
        for m, n, k, sigma in (
            (0, 0, 0, 0),
            (1, 0, 1, 1),
            (-2, 1, 2, 0),
            (2, 2, 1, -1),
        ):
            velocity = curl_gaussian_vector(potential_mode_polynomial(m, n, k, sigma))
            conjugate = curl_gaussian_vector(
                potential_mode_polynomial(-m, n, k, -sigma)
            )
            self.assertEqual(
                conjugate,
                tuple(c_conjugate(component) for component in velocity),
            )

    def test_rotation_invariant_truncation(self):
        labels = enumerate_mode_labels(4)
        self.assertTrue(labels)
        self.assertTrue(all(mode_degree(m, n, k) <= 4 for m, n, k, _ in labels))
        self.assertEqual(len(labels), len(set(labels)))
        self.assertIn((2, 1, 0, -1), labels)
        self.assertNotIn((3, 1, 0, 0), labels)

    def test_rotation_eigenvalue_sign_convention(self):
        alpha = 0.37
        point = (0.31, -0.47, 0.29)
        c, s = cos(alpha), sin(alpha)
        rotated_back = (
            c * point[0] + s * point[1],
            -s * point[0] + c * point[1],
            point[2],
        )
        for m, n, k, sigma in ((1, 0, 1, 0), (-2, 1, 0, 1), (0, 1, 2, -1)):
            velocity = curl_gaussian_vector(
                potential_mode_polynomial(m, n, k, sigma)
            )
            at_point = eval_vector_mode(velocity, point)
            at_rotated_back = eval_vector_mode(velocity, rotated_back)
            pulled = (
                c * at_rotated_back[0] - s * at_rotated_back[1],
                s * at_rotated_back[0] + c * at_rotated_back[1],
                at_rotated_back[2],
            )
            ell = mode_weight(m, sigma)
            expected = tuple(exp(-1j * ell * alpha) * value for value in at_point)
            for actual_component, expected_component in zip(pulled, expected):
                self.assertAlmostEqual(abs(actual_component - expected_component), 0, places=11)

    def test_rotation_weight_and_twisted_frequency(self):
        self.assertEqual(mode_weight(3, -1), 2)
        self.assertEqual(conjugate_label(3, 1, 2, -1, 4), (-3, 1, 2, 1, -4))
        self.assertEqual(
            twisted_frequency_expression(3, -1, 4),
            "(2*pi*(4) - (2)*alpha)/P",
        )

    def test_scalar_modes_have_rational_coefficients(self):
        mode = scalar_mode_polynomial(-2, 2, 3)
        for component in mode:
            for coefficient in component.values():
                self.assertIsInstance(coefficient, Fraction)


if __name__ == "__main__":
    unittest.main()
