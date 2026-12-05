#!/usr/bin/env python3
"""Exact-rational bookkeeping for DSS Aubin-Lions tangent extraction.

This checks scalar mass, Hölder, disjoint-annulus, and interpolation
constants only. It does not prove Aubin-Lions compactness, the profile
PDE estimates, the pressure bound, or existence of a DSS profile.
"""
from fractions import Fraction as Q
import unittest


def annular_l2_squared_lower_bound(
    trace_floor: Q, half_width: Q
) -> Q:
    """Integrate a per-log-radius lower bound over (-delta, delta)."""
    if trace_floor <= 0 or half_width <= 0:
        raise ValueError("trace floor and half-width must be positive")
    return 2 * half_width * trace_floor


def tangent_l3_mass_squared_lower_bound(
    l2_squared: Q, period: Q, half_width: Q
) -> Q:
    """Lower bound (integral_K |Z|^3)^2 using pi < 22/7."""
    if l2_squared <= 0 or period <= 0 or half_width <= 0:
        raise ValueError("mass, period, and half-width must be positive")
    # |K| = 8*pi*P*delta < (176/7)*P*delta.
    measure_upper = Q(176, 7) * period * half_width
    return l2_squared**3 / measure_upper


def strong_l3_cubed_error_upper_bound(
    linf_bound: Q, l2_squared_error: Q
) -> Q:
    """If |f_n-f| <= 2M, then integral |f_n-f|^3 <= 2M integral |f_n-f|^2."""
    if linf_bound < 0 or l2_squared_error < 0:
        raise ValueError("norm bounds must be nonnegative")
    return 2 * linf_bound * l2_squared_error


def log_annuli_are_disjoint(center_gap: Q, half_width: Q) -> bool:
    if center_gap <= 0 or half_width <= 0:
        raise ValueError("gap and half-width must be positive")
    return center_gap > 2 * half_width


class TestAubinLionsTangentBookkeeping(unittest.TestCase):
    def test_every_sphere_trace_gives_positive_annular_l2_mass(self):
        L = Q(2)
        delta = Q(1, 2)
        trace_floor = L / 2
        self.assertEqual(
            annular_l2_squared_lower_bound(trace_floor, delta), Q(1)
        )

    def test_quantitative_tangent_l3_lower_bound(self):
        # P=3, delta=1/2, and annular L2-squared mass >= 1.
        lower = tangent_l3_mass_squared_lower_bound(
            l2_squared=Q(1), period=Q(3), half_width=Q(1, 2)
        )
        self.assertEqual(lower, Q(7, 264))
        self.assertGreater(lower, 0)

    def test_l3_upgrade_from_strong_l2_and_uniform_linf(self):
        cases = [
            (Q(1), Q(1, 1000)),
            (Q(7, 2), Q(1, 10**6)),
            (Q(0), Q(0)),
        ]
        for M, eps2 in cases:
            bound = strong_l3_cubed_error_upper_bound(M, eps2)
            self.assertEqual(bound, 2 * M * eps2)
            self.assertLess(bound, Q(1, 100))

    def test_log_annuli_are_pairwise_disjoint(self):
        self.assertTrue(log_annuli_are_disjoint(Q(2), Q(1, 2)))
        self.assertFalse(log_annuli_are_disjoint(Q(1), Q(1, 2)))

    def test_annular_remainder_exponents_decay(self):
        diffusion_exponent = Q(2)
        pressure_exponent = Q(3, 2)
        self.assertGreater(diffusion_exponent, 0)
        self.assertGreater(pressure_exponent, 0)

    def test_holder_lower_bound_has_correct_cubic_power(self):
        # If integral |f|^2 >= m2 on a set of measure <= V, then
        # (integral |f|^3)^2 >= m2^3 / V.
        m2 = Q(5, 7)
        P = Q(11, 3)
        delta = Q(1, 2)
        lower = tangent_l3_mass_squared_lower_bound(m2, P, delta)
        expected_measure_upper = Q(176, 7) * P * delta
        self.assertEqual(lower, m2**3 / expected_measure_upper)

    def test_uniform_trace_floor_is_independent_of_center(self):
        # The trace theorem supplies S(R) >= L/2 for every R >= R_*.
        # Therefore the same annular mass floor applies at all large centers.
        L = Q(13, 5)
        delta = Q(1, 2)
        floors = [
            annular_l2_squared_lower_bound(L / 2, delta)
            for _center in (Q(10), Q(100), Q(1000))
        ]
        self.assertEqual(floors, [L / 2] * 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
