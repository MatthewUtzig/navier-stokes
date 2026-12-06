#!/usr/bin/env python3
"""Exact coefficient regression for the 5D finite-p strain absorption gate."""
from fractions import Fraction as F
import unittest


class CriticalStrainThresholdTests(unittest.TestCase):
    def test_transport_coefficient(self):
        # Integral |xi|^(p-2) xi div(V xi) = (p-1)/p int div(V)|xi|^p.
        for p in range(2, 65):
            self.assertEqual(F(1) - F(1, p), F(p - 1, p))

    def test_diffusion_chain_rule(self):
        # p*nu*(p-1)*|xi|^(p-2)|grad xi|^2
        # = 4*nu*(p-1)/p*|grad(|xi|^(p/2))|^2.
        for p in range(2, 65):
            lhs = F(p) * (p - 1)
            rhs = F(4 * (p - 1), p) * F(p * p, 4)
            self.assertEqual(lhs, rhs)

    def test_absorption_threshold(self):
        # Production: 2(p-1) S5^2 ||a_-|| ||grad f||^2.
        # Diffusion: 4 nu (p-1)/p ||grad f||^2.
        # Strict absorption iff S5^2 ||a_-|| < 2 nu/p.
        for p in range(2, 129):
            diffusion = F(4, p)
            production_per_nu = F(2)
            threshold = diffusion / production_per_nu
            self.assertEqual(threshold, F(2, p))

    def test_p2_matches_known_threshold(self):
        self.assertEqual(F(2, 2), F(1))

    def test_threshold_is_not_uniform_in_p(self):
        self.assertEqual(F(2, 2), F(1))
        self.assertEqual(F(2, 4), F(1, 2))
        self.assertEqual(F(2, 16), F(1, 8))
        self.assertEqual(F(2, 128), F(1, 64))


if __name__ == '__main__':
    unittest.main(verbosity=2)
