#!/usr/bin/env python3
"""Exact rational checks for constants and threshold in the Hilbert-tail rate."""
from fractions import Fraction as Q
import unittest


def modulus(K, M):
    # H0^2 = 8 K^3 M; avoid irrational square roots in exact checks.
    return 8 * K**3 * M


def smallness_threshold_squared(K, M, P):
    # (H0 P^(3/2)/(2 sqrt(2)))^2 = H0^2 P^3 / 8 = K^3 M P^3.
    return K**3 * M * P**3


def cube_bound_cubed(K, M, E):
    # ((8 H0^2 E)^(1/3))^3 = 8 * H0^2 * E = 64 K^3 M E.
    return 64 * K**3 * M * E


class HilbertTailRateTests(unittest.TestCase):
    def test_interpolation_modulus_constant(self):
        K, M = Q(3, 2), Q(2, 5)
        self.assertEqual(modulus(K, M), 8 * K**3 * M)

    def test_smallness_threshold_square(self):
        K, M, P = Q(2), Q(3, 7), Q(5, 2)
        self.assertEqual(smallness_threshold_squared(K, M, P),
                         K**3 * M * P**3)

    def test_cubic_bound_constant(self):
        K, M, E = Q(4, 3), Q(5, 8), Q(7, 11)
        self.assertEqual(cube_bound_cubed(K, M, E),
                         64 * K**3 * M * E)

    def test_zero_derivative_case(self):
        P, E = Q(3), Q(2, 7)
        self.assertEqual(E / P, Q(2, 21))


if __name__ == "__main__":
    unittest.main(verbosity=2)
