#!/usr/bin/env python3
"""Exact shell-integral regression for the r^-1 DSS energy obstruction."""
from fractions import Fraction as F
import math
import unittest


class TestCriticalTailEnergyObstruction(unittest.TestCase):
    def test_l2_shell_mass_grows_like_radius(self):
        # Integral on [R exp(k lambda), R exp(k lambda+d)]:
        # a^2 |Gamma| integral dr = a^2 |Gamma| R exp(k lambda)(exp(d)-1).
        a2, angular_measure, radius = F(3, 7), F(2, 5), F(4, 3)
        lam, d = 1, 1
        masses = [
            a2 * angular_measure * radius * math.exp(k * lam) * (math.exp(d) - 1)
            for k in range(5)
        ]
        self.assertTrue(all(masses[k + 1] > masses[k] for k in range(4)))
        ratios = [masses[k + 1] / masses[k] for k in range(4)]
        for ratio in ratios:
            self.assertAlmostEqual(ratio, math.e, places=12)

    def test_l3_shell_mass_is_scale_invariant(self):
        # Integral on each logarithmic shell is a^3 |Gamma| log(r_hi/r_lo)=a^3 |Gamma| d.
        a, angular_measure, d = F(2, 3), F(1, 4), F(3, 5)
        shell_mass = a**3 * angular_measure * d
        self.assertEqual(shell_mass, F(2, 45))
        self.assertGreater(shell_mass, 0)

    def test_general_lp_shell_exponent(self):
        # For |W|~r^-alpha, the radial integrand is r^(2-p*alpha).
        # Under r=R exp(k lambda + s), shell mass scales by exp((3-p alpha)lambda).
        for p, alpha, lam in ((2, 1, 1), (3, 1, 1), (4, 1, 1)):
            factor = math.exp((3 - p * alpha) * lam)
            expected = math.exp(1), 1.0, math.exp(-1)
            self.assertAlmostEqual(factor, expected[p - 2], places=12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
