#!/usr/bin/env python3
"""Exact-rational bookkeeping for DSS Aubin-Lions tangent extraction.

This checks only scalar constants and decay exponents. It does not prove
Aubin-Lions compactness, the profile PDE estimates, or existence of a DSS
profile.
"""
from fractions import Fraction
import unittest


def trace_lower_bound(L: Fraction, C_s: Fraction, delta: Fraction) -> Fraction:
    if L <= 0 or C_s <= 0:
        raise ValueError("L and C_s must be positive")
    if delta <= 0 or delta > 1 or delta > L / (8 * C_s):
        raise ValueError("delta does not satisfy the chosen log-window bound")
    return L / 2 - C_s * delta


def strong_l3_cubed_upper_bound(M: Fraction, l2_squared: Fraction) -> Fraction:
    if M < 0 or l2_squared < 0:
        raise ValueError("norm bounds must be nonnegative")
    # |g| <= 2M implies integral |g|^3 <= 2M integral |g|^2.
    return 2 * M * l2_squared


class TestAubinLionsTangentBookkeeping(unittest.TestCase):
    def test_trace_window_keeps_positive_mass(self):
        cases = [
            (Fraction(2), Fraction(8), Fraction(1, 32)),
            (Fraction(100), Fraction(1), Fraction(1)),
            (Fraction(7, 3), Fraction(11, 5), Fraction(1, 100)),
        ]
        for L, C_s, delta in cases:
            lower = trace_lower_bound(L, C_s, delta)
            self.assertGreaterEqual(lower, Fraction(3, 8) * L)
            self.assertGreaterEqual(lower, L / 4)

    def test_l3_upgrade_from_strong_l2_and_uniform_linf(self):
        for M, eps2 in [
            (Fraction(1), Fraction(1, 1000)),
            (Fraction(7, 2), Fraction(1, 10**6)),
            (Fraction(0), Fraction(0)),
        ]:
            bound = strong_l3_cubed_upper_bound(M, eps2)
            self.assertEqual(bound, 2 * M * eps2)
            if M > 0:
                self.assertLess(bound, Fraction(1, 100))

    def test_log_annular_remainders_decay(self):
        # Diffusion/nonlinearity carry exp(-2 rho); pressure carries
        # exp(-3 rho/2) in the cited H^-1 estimate. Both exponents are > 0.
        diffusion_exponent = Fraction(2)
        pressure_exponent = Fraction(3, 2)
        self.assertGreater(diffusion_exponent, 0)
        self.assertGreater(pressure_exponent, 0)

    def test_log_trace_change_of_variables(self):
        # |Z|^2 d(log r) = r^2 |W(r theta)|^2 (dr/r),
        # which is exactly the radial trace S(r) d(log r).
        radial_power = Fraction(2) - Fraction(1)
        self.assertEqual(radial_power, Fraction(1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
