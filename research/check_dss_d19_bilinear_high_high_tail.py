#!/usr/bin/env python3
"""Exact index and weight regressions for the D19 bilinear high-high tails."""
from fractions import Fraction as F
from math import factorial
import unittest

H_DEGREE = 39
DERIVATIVE_ORDER = 2
KERNEL_DEGREE = H_DEGREE - DERIVATIVE_ORDER


def angular_lowest_partner(cutoff):
    if type(cutoff) is not int or cutoff < KERNEL_DEGREE:
        raise ValueError("cutoff_below_kernel_degree")
    return cutoff + 1 - KERNEL_DEGREE


def angular_high_high_factor(cutoff, alpha):
    shift = angular_lowest_partner(cutoff)
    return F(2, (cutoff + 1) ** alpha * shift ** alpha)


def angular_one_sided_factor(cutoff, alpha):
    return F(2, (cutoff + 1) ** alpha)


def fourier_high_high_factor(xi_min, alpha, beta):
    if type(xi_min) is not int or xi_min <= 0:
        raise ValueError("invalid_minimum_omitted_frequency")
    if (alpha + beta) % 2:
        raise ValueError("checker_requires_integer_power")
    return F(1, (1 + xi_min * xi_min) ** ((alpha + beta) // 2))


def beta_even_moment(power):
    """Integral of x^(2*power) * (1-x^2)^37 on [-1,1]."""
    return F(
        4 ** 38 * factorial(2 * power) * factorial(37) * factorial(power + 38),
        factorial(power) * factorial(2 * power + 76),
    )


def legendre_74_weighted_integral():
    """Exact integral int_{-1}^1 P_74(x) (1-x^2)^37 dx."""
    degree = 74
    total = F(0)
    for k in range(degree // 2 + 1):
        coefficient = F(
            (-1) ** k * factorial(2 * degree - 2 * k),
            2 ** degree * factorial(k) * factorial(degree - k)
            * factorial(degree - 2 * k),
        )
        total += coefficient * beta_even_moment(degree // 2 - k)
    return total


class D19BilinearHighHighTailTests(unittest.TestCase):
    def test_kernel_degree(self):
        self.assertEqual(H_DEGREE, 39)
        self.assertEqual(KERNEL_DEGREE, 37)

    def test_angular_triangle_cutoff_and_sharp_boundary(self):
        for cutoff in range(37, 300):
            lowest = angular_lowest_partner(cutoff)
            self.assertEqual(lowest, cutoff - 36)
            high = cutoff + 1
            excluded = cutoff - 37
            self.assertEqual(high - excluded, 38)
            self.assertGreater(high - excluded, KERNEL_DEGREE)
            self.assertEqual(high - lowest, KERNEL_DEGREE)
            self.assertGreaterEqual(high + lowest, KERNEL_DEGREE)
            self.assertEqual((high + lowest + KERNEL_DEGREE) % 2, 0)

    def test_angular_sobolev_tail_weights(self):
        for cutoff in range(37, 300):
            for alpha in (1, 2, 3, 4):
                for ell in (cutoff + 1, cutoff + 2, cutoff + 19):
                    weight = 1 + ell * (ell + 1)
                    self.assertGreaterEqual(weight, (cutoff + 1) ** 2)
                for ell in (cutoff - 36, cutoff - 35, cutoff):
                    weight = 1 + ell * (ell + 1)
                    self.assertGreaterEqual(weight, (cutoff - 36) ** 2)

    def test_angular_rate_gain_is_exact(self):
        for cutoff in (38, 50, 73, 100, 250):
            for alpha in (1, 2, 3):
                old = angular_one_sided_factor(cutoff, alpha)
                new = angular_high_high_factor(cutoff, alpha)
                self.assertEqual(new / old, F(1, (cutoff - 36) ** alpha))
                self.assertLessEqual(new, old)

    def test_angular_boundary_pair_satisfies_selection_necessary_conditions(self):
        cutoff = 73
        ell_f, ell_g, degree = cutoff + 1, cutoff - 36, KERNEL_DEGREE
        self.assertEqual(abs(ell_f - ell_g), degree)
        self.assertLessEqual(degree, ell_f + ell_g)
        self.assertEqual((ell_f + ell_g + degree) % 2, 0)
        self.assertGreater(abs(ell_f - (ell_g - 1)), degree)

    def test_boundary_gaunt_integral_is_exactly_nonzero(self):
        actual = legendre_74_weighted_integral()
        expected = -F(2 ** 75 * factorial(74) ** 2, factorial(149))
        self.assertEqual(actual, expected)
        self.assertLess(actual, 0)

    def test_opposite_frequency_pair_is_high_high(self):
        frequencies = (-13, -9, -3, 3, 9, 13)
        cutoff = 9
        high = [xi for xi in frequencies if abs(xi) > cutoff]
        self.assertEqual(high, [-13, 13])
        for xi in high:
            self.assertIn(-xi, high)
            self.assertEqual(1 + xi * xi, 1 + (-xi) * (-xi))

    def test_weighted_fourier_cauchy_bound_exactly(self):
        frequencies = (9, 11, 13)
        a = (F(1, 3), F(2, 5), F(3, 7))
        b = (F(2, 7), F(3, 8), F(4, 9))
        weights = tuple(1 + xi * xi for xi in frequencies)
        alpha, beta = 2, 4
        lhs = sum(x * y for x, y in zip(a, b))
        f_norm_sq = sum((w ** alpha) * (x ** 2)
                        for w, x in zip(weights, a))
        g_norm_sq = sum((w ** beta) * (y ** 2)
                        for w, y in zip(weights, b))
        min_weight = min(weights)
        rhs_squared = F(1, min_weight ** (alpha + beta)) * f_norm_sq * g_norm_sq
        self.assertLessEqual(lhs ** 2, rhs_squared)

    def test_fourier_symmetric_rate_improvement(self):
        xi_min = 13
        alpha = beta = 2
        old = F(1, 1 + xi_min * xi_min)
        new = fourier_high_high_factor(xi_min, alpha, beta)
        self.assertEqual(new, F(1, (1 + xi_min * xi_min) ** 2))
        self.assertEqual(new / old, F(1, 1 + xi_min * xi_min))
        self.assertLess(new, old)


if __name__ == "__main__":
    unittest.main()
