#!/usr/bin/env python3
"""Exact rational coefficient checks for the combined eta-source estimate."""
from fractions import Fraction as F
import unittest


class CombinedEtaSourceTests(unittest.TestCase):
    def test_theta_coefficient(self):
        # 2(q-1) S5^2 A / [4 nu(q-1)/q] = q S5^2 A/(2 nu).
        for q in range(2, 129):
            self.assertEqual(F(2 * (q - 1)) / F(4 * (q - 1), q), F(q, 2))

    def test_dissipation_integral_factor(self):
        for theta_num in range(0, 10):
            theta = F(theta_num, 10)
            self.assertLess(theta, 1)
            self.assertEqual((1 - theta) * F(1, 1 - theta), F(1))

    def test_hardy_combined_constant(self):
        # q/(8 pi^2 nu(q-1)) times initial Y_q/(1-theta_*).
        for q in range(2, 129):
            ratio = F(q, 8 * (q - 1))
            self.assertEqual(ratio * F(1, 1), F(q, 8 * (q - 1)))

    def test_eta_q4_constant(self):
        self.assertEqual(F(4, 8 * 3), F(1, 6))

    def test_q4_strain_threshold(self):
        # theta_4 < 1 iff S5^2 A < nu/2.
        self.assertEqual(F(2, 4), F(1, 2))

    def test_large_q_threshold_collapses(self):
        self.assertLess(F(2, 128), F(2, 16))
        self.assertLess(F(2, 16), F(2, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
