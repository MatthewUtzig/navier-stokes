#!/usr/bin/env python3
"""Regression checks for the general power-law DSS shell obstruction."""
import math
import unittest


def shell_lower_bound(a, measure, radius, lam, width, p, alpha, k):
    beta = 3.0 - p * alpha
    scale = radius * math.exp(k * lam)
    if abs(beta) < 1e-14:
        radial = width
    else:
        radial = scale ** beta * math.expm1(width * beta) / beta
    return a ** p * measure * radial


class TestPowerLawTailThreshold(unittest.TestCase):
    def test_r_minus_one_l2_shell_mass_grows(self):
        masses = [shell_lower_bound(2, .4, 3, .7, .5, 2, 1, k)
                  for k in range(6)]
        ratio = math.exp(.7)
        for left, right in zip(masses, masses[1:]):
            self.assertAlmostEqual(right / left, ratio, places=12)

    def test_r_minus_one_l3_shell_mass_is_constant(self):
        masses = [shell_lower_bound(2, .4, 3, .7, .5, 3, 1, k)
                  for k in range(6)]
        self.assertTrue(all(abs(x - masses[0]) < 1e-12 for x in masses))

    def test_energy_threshold_alpha_three_halves_is_logarithmic(self):
        masses = [shell_lower_bound(1, .2, 2, .4, .8, 2, 1.5, k)
                  for k in range(6)]
        self.assertTrue(all(abs(x - masses[0]) < 1e-12 for x in masses))

    def test_faster_than_energy_threshold_has_summable_lower_bounds(self):
        masses = [shell_lower_bound(1, .2, 2, .4, .8, 2, 1.6, k)
                  for k in range(40)]
        self.assertLess(sum(masses), masses[0] / (1 - math.exp(-.08)) * 1.000001)

    def test_slower_than_energy_threshold_diverges_geometrically(self):
        masses = [shell_lower_bound(1, .2, 2, .4, .8, 2, 1.4, k)
                  for k in range(6)]
        ratio = math.exp(.08)
        for left, right in zip(masses, masses[1:]):
            self.assertAlmostEqual(right / left, ratio, places=12)

    def test_formula_matches_direct_quadrature(self):
        # beta=1: integral from A to A exp(d) of r^0 dr.
        a, measure, radius, lam, width = 1.3, .7, 2.1, .2, .4
        got = shell_lower_bound(a, measure, radius, lam, width, 2, 1, 3)
        A = radius * math.exp(3 * lam)
        expected = a**2 * measure * A * math.expm1(width)
        self.assertAlmostEqual(got, expected, places=12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
