#!/usr/bin/env python3
"""Exact-rational checks for the corrected weighted DSS energy potential."""

from fractions import Fraction as F
import unittest


class WeightedEnergyCommutatorTests(unittest.TestCase):
    def test_radial_laplacian_rho(self):
        # With x=r^2, rho=(1+x)^-1:
        # rho''(r) + 2 rho'(r)/r = -6/(1+x)^2 + 8x/(1+x)^3.
        # Clearing the positive denominator gives -6(1+x)+8x = 2(x-3).
        for x in (F(0), F(1), F(13, 3), F(7, 2), F(100)):
            lhs = -F(6) * (1 + x) + 8 * x
            rhs = 2 * (x - 3)
            self.assertEqual(lhs, rhs)
            laplacian = -F(6, (1 + x) ** 2) + F(8) * x / (1 + x) ** 3
            expected = 2 * (x - 3) / (1 + x) ** 3
            self.assertEqual(laplacian, expected)

    def test_drift_plus_diffusion_commutator(self):
        for x in (F(0), F(1), F(13, 3), F(10), F(100)):
            drift = (x - 1) / (4 * (1 + x) ** 2)
            diffusion_commutator = (3 - x) / (1 + x) ** 3
            corrected = (x * x - 4 * x + 11) / (4 * (1 + x) ** 3)
            self.assertEqual(drift + diffusion_commutator, corrected)

    def test_exact_pointwise_gap_factorization(self):
        # Polynomial identity:
        # 16(x^2-4x+11)-7(1+x)^2 = (3x-13)^2.
        lhs_coefficients = (16 * 11 - 7, 16 * -4 - 14, 16 - 7)
        rhs_coefficients = (169, -78, 9)
        self.assertEqual(lhs_coefficients, rhs_coefficients)
        for x in (F(0), F(1), F(13, 3), F(10), F(100)):
            lhs = (x * x - 4 * x + 11) / (4 * (1 + x) ** 2)
            rhs = F(7, 64) + (3 * x - 13) ** 2 / (64 * (1 + x) ** 2)
            self.assertEqual(lhs, rhs)
            self.assertGreaterEqual(lhs, F(7, 64))

    def test_pointwise_minimum(self):
        x_star = F(13, 3)
        value = (x_star * x_star - 4 * x_star + 11) / (
            4 * (1 + x_star) ** 2
        )
        self.assertEqual(value, F(7, 64))
        # The derivative numerator is 3x-13 and the denominator is positive.
        self.assertEqual(3 * x_star - 13, 0)
        self.assertGreater(F(7, 64) - F(11, 144), 0)
        self.assertEqual(F(7, 64) - F(11, 144), F(19, 576))


if __name__ == "__main__":
    unittest.main(verbosity=2)
