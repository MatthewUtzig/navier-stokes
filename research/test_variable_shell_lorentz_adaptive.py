#!/usr/bin/env python3
"""Regression tests for exact-rational variable-shell Lorentz bounds."""
import unittest
from fractions import Fraction as F

from research.variable_shell_lorentz_adaptive import (
    cumulative_qth_power_lower,
    one_minus_rho_power_lower,
    per_shell_integral_lower,
    rational_cuberoot_upper,
)


class AdaptiveCubeRootTests(unittest.TestCase):
    def test_near_one_rho_keeps_strict_gap(self):
        for exponent in (7, 30, 100, 250):
            rho = 1 - F(1, 10**exponent)
            for q in (1, 2):
                gap = one_minus_rho_power_lower(rho, q)
                self.assertGreater(gap, 0)
                self.assertLess(rational_cuberoot_upper(rho**q), 1)

    def test_cube_root_enclosure_is_outward(self):
        for rho in (F(1, 2), F(3, 4), F(99, 100), 1 - F(1, 10**80)):
            for q in (1, 2):
                upper = rational_cuberoot_upper(rho**q)
                self.assertGreaterEqual(upper**3, rho**q)
                self.assertLess(upper, 1)

    def test_q_ge_three_uses_simple_exact_bound(self):
        rho = 1 - F(1, 10**100)
        for q in (3, 4, 16, 100):
            self.assertEqual(one_minus_rho_power_lower(rho, q), 1 - rho)

    def test_shell_sum_scales_linearly(self):
        c, rho, q = F(3, 7), 1 - F(1, 10**40), 2
        one = per_shell_integral_lower(c, rho, q)
        self.assertGreater(one, 0)
        self.assertEqual(cumulative_qth_power_lower(c, rho, q, 1000), 1000 * one)

    def test_invalid_inputs_fail_closed(self):
        for bad in (F(-1), F(2)):
            with self.assertRaises(ValueError):
                rational_cuberoot_upper(bad)
        with self.assertRaises(ValueError):
            rational_cuberoot_upper(F(1, 2), 0)
        with self.assertRaises(ValueError):
            one_minus_rho_power_lower(F(1), 1)


if __name__ == "__main__":
    unittest.main()
