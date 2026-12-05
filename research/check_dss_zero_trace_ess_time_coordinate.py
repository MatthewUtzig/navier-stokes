#!/usr/bin/env python3
"""Exact-rational regression for DSS similarity-time conventions.

Checks chain-rule coefficients and the periodic energy-ODE bound only.
It does not verify the PDE estimates or the zero-trace theorem.
"""
from fractions import Fraction as Q
import unittest


def energy_time_coefficient(a: Q) -> Q:
    return 2 * a


def periodic_kernel_rate(a: Q) -> Q:
    return Q(1, 2) / a


def periodic_kernel_prefactor(a: Q, nu: Q = Q(1)) -> Q:
    return 2 * nu / a


def velocity_lp_power(p: int) -> Q:
    return Q(3 - p, 2)


def gradient_l2_squared_power() -> Q:
    return Q(-1, 2)


class SimilarityTimeConvention(unittest.TestCase):
    def test_standard_log_time_matches_two_derivative_coefficient(self):
        self.assertEqual(energy_time_coefficient(Q(1)), Q(2))

    def test_half_log_time_requires_one_derivative_coefficient(self):
        self.assertEqual(energy_time_coefficient(Q(1, 2)), Q(1))
        self.assertNotEqual(energy_time_coefficient(Q(1, 2)), Q(2))

    def test_periodic_energy_bound_is_time_scale_invariant(self):
        for a in (Q(1, 2), Q(1), Q(2), Q(3, 2)):
            bound_factor = periodic_kernel_prefactor(a) / periodic_kernel_rate(a)
            self.assertEqual(bound_factor, Q(4))

    def test_spatial_scaling_is_independent_of_time_parameter(self):
        self.assertEqual(velocity_lp_power(2), Q(1, 2))
        self.assertEqual(velocity_lp_power(3), Q(0))
        self.assertEqual(velocity_lp_power(6), Q(-3, 2))
        self.assertEqual(gradient_l2_squared_power(), Q(-1, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
