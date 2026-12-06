import unittest
from fractions import Fraction
from math import exp, erf, pi, sqrt

from dot_hminus2_gaussian import (
    dot_hminus2_fourier_polynomial,
    dot_hminus2_gaussian_sum,
    dot_hminus2_gaussian_sum_exact,
    evaluate_ball_gaussian_expression,
    evaluate_l2_gaussian_sum_ball,
    evaluate_monomial_r4_gaussian,
    l2_gaussian_sum_ball_exact,
    monomial_r4_gaussian,
    poly_integral_ball_gaussian_exact,
    poly_var,
)


class GaussianHMinus2Tests(unittest.TestCase):
    def test_odd_monomial_integrates_to_zero(self):
        self.assertEqual(evaluate_monomial_r4_gaussian((1, 1, 0)), 0.0)

    def test_constant_is_rejected(self):
        with self.assertRaises(ValueError):
            monomial_r4_gaussian((0, 0, 0))

    def test_nonpositive_lambda_is_rejected_even_for_odd_monomial(self):
        with self.assertRaises(ValueError):
            monomial_r4_gaussian((1, 0, 0), Fraction(0))

    def test_negative_ball_radius_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_ball_gaussian_expression({0: Fraction(2)}, Fraction(1), -1)

    def test_x2_moment_exact_coefficient(self):
        coeff, power = monomial_r4_gaussian((2, 0, 0))
        self.assertEqual(coeff, Fraction(2, 3))
        self.assertEqual(power, Fraction(1, 2))

    def test_pressure_free_residual_identity_gaussian_vector(self):
        # Fhat = (1,0,0) exp(-|xi|^2/2); xi x Fhat = (0,xi_3,-xi_2).
        expected = Fraction(4, 3) * pi ** 1.5
        actual = dot_hminus2_fourier_polynomial(
            ({(0, 0, 0): Fraction(1)}, {}, {}),
            Fraction(1),
        )
        self.assertAlmostEqual(actual, expected, places=12)

    def test_gradient_has_zero_solenoidal_residual(self):
        # Fhat = xi * exp(-|xi|^2/2) is a gradient Fourier mode.
        x, y, z = (poly_var(i) for i in range(3))
        actual = dot_hminus2_fourier_polynomial((x, y, z), Fraction(1))
        self.assertEqual(actual, 0.0)

    def test_lambda_scaling(self):
        p = ({(0, 0, 0): Fraction(1)}, {}, {})
        at_one = dot_hminus2_fourier_polynomial(p, Fraction(1))
        at_four = dot_hminus2_fourier_polynomial(p, Fraction(4))
        self.assertAlmostEqual(at_four, at_one / 2, places=12)


    def test_two_gaussian_scales_include_cross_term(self):
        p = ({(0, 0, 0): Fraction(1)}, {}, {})
        terms = [(p, Fraction(1, 2)), (p, Fraction(1, 4))]
        exact = dot_hminus2_gaussian_sum_exact(terms)
        self.assertEqual(
            exact,
            {
                (Fraction(1), 1): Fraction(4, 3),
                (Fraction(3, 4), 1): Fraction(8, 3),
                (Fraction(1, 2), 1): Fraction(4, 3),
            },
        )
        actual = dot_hminus2_gaussian_sum(terms)
        expected = (Fraction(4, 3) * pi ** 1.5) * (
            1 + 2 ** 0.5 + 4 / (3 ** 0.5)
        )
        self.assertAlmostEqual(actual, expected, places=12)


    def test_imaginary_fourier_polynomial(self):
        x, _, _ = (poly_var(i) for i in range(3))
        empty = {}
        # Fhat = i*(0, xi_1, 0) exp(-|xi|^2/2).
        terms = [((empty, empty, empty), (empty, x, empty), Fraction(1, 2))]
        exact = dot_hminus2_gaussian_sum_exact(terms)
        self.assertEqual(exact, {(Fraction(1), 2): Fraction(4, 15)})
        actual = dot_hminus2_gaussian_sum(terms)
        expected = Fraction(4, 15) * pi ** 1.5
        self.assertAlmostEqual(actual, expected, places=12)

    def test_real_and_imaginary_parts_add_without_cross_term(self):
        p = ({(0, 0, 0): Fraction(1)}, {}, {})
        empty = ({}, {}, {})
        actual = dot_hminus2_gaussian_sum(
            [(p, empty, Fraction(1, 2)), (empty, p, Fraction(1, 2))]
        )
        expected = Fraction(8, 3) * pi ** 1.5
        self.assertAlmostEqual(actual, expected, places=12)


    def test_ball_constant_gaussian_matches_closed_form(self):
        exact = poly_integral_ball_gaussian_exact(
            {(0, 0, 0): Fraction(1)}, Fraction(1)
        )
        self.assertEqual(exact, {0: Fraction(2)})
        actual = evaluate_ball_gaussian_expression(exact, Fraction(1), 1)
        expected = pi ** 1.5 * erf(1) - 2 * pi * exp(-1)
        self.assertAlmostEqual(actual, expected, places=12)

    def test_ball_x2_gaussian_moment(self):
        exact = poly_integral_ball_gaussian_exact(
            {(2, 0, 0): Fraction(1)}, Fraction(1)
        )
        self.assertEqual(exact, {1: Fraction(2, 3)})
        actual = evaluate_ball_gaussian_expression(exact, Fraction(1), 1)
        expected = (
            Fraction(1, 2) * pi ** 1.5 * erf(1)
            - pi * exp(-1)
            - Fraction(2, 3) * pi * exp(-1)
        )
        self.assertAlmostEqual(actual, expected, places=12)

    def test_local_l2_accepts_native_complex_vector_components(self):
        # The Hermite-Laguerre basis stores each component as (real, imag).
        complex_component = (
            {(0, 0, 0): Fraction(1)},
            {(0, 0, 0): Fraction(2)},
        )
        zero_component = ({}, {})
        exact = l2_gaussian_sum_ball_exact([
            ((complex_component, zero_component, zero_component), Fraction(1, 2))
        ])
        # |1+2i|^2=5; the constant Gaussian-ball angular coefficient is 2.
        self.assertEqual(exact, {(Fraction(1), 0): Fraction(10)})

    def test_local_l2_accepts_legacy_real_vector_components(self):
        real_component = {(0, 0, 0): Fraction(3)}
        zero_component = {}
        exact = l2_gaussian_sum_ball_exact([
            ((real_component, zero_component, zero_component), Fraction(1, 2))
        ])
        self.assertEqual(exact, {(Fraction(1), 0): Fraction(18)})

    def test_local_l2_gaussian_sum_keeps_cross_scales(self):
        p1 = ({(0, 0, 0): Fraction(1)}, {}, {})
        p2 = ({(0, 0, 0): Fraction(2)}, {}, {})
        exact = l2_gaussian_sum_ball_exact(
            [(p1, Fraction(1, 2)), (p2, Fraction(1, 4))]
        )
        self.assertEqual(
            exact,
            {
                (Fraction(1), 0): Fraction(2),
                (Fraction(3, 4), 0): Fraction(8),
                (Fraction(1, 2), 0): Fraction(8),
            },
        )
        actual = evaluate_l2_gaussian_sum_ball(exact, 1)

        def ball_gaussian(lam):
            return (
                pi ** 1.5 * float(lam) ** (-1.5) * erf(sqrt(float(lam)))
                - 2 * pi * float(lam) ** (-1) * exp(-float(lam))
            )

        expected = ball_gaussian(1) + 4 * ball_gaussian(Fraction(3, 4)) + 4 * ball_gaussian(Fraction(1, 2))
        self.assertAlmostEqual(actual, expected, places=12)


if __name__ == "__main__":
    unittest.main()
