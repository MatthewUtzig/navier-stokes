#!/usr/bin/env python3
"""Exact-rational checks for the NS-25 periodic enstrophy variation bound.

These checks cover the scalar periodic-variation lemma, sharpness sequence,
Young factorization, and coefficient arithmetic. They do not verify the PDE
identity or the analytic Sobolev/profile hypotheses.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def periodic_total_variation(values):
    if len(values) < 2:
        raise ValueError("a periodic sequence needs at least two knots")
    return sum(
        (abs(values[(i + 1) % len(values)] - values[i])
         for i in range(len(values))),
        F(0),
    )


class PeriodicEnstrophyVariation(unittest.TestCase):
    def test_periodic_maximum_mean_bound_exhaustive(self):
        # Uniform piecewise-linear interpolation has this same mean and TV.
        cases = 0
        for n in range(2, 8):
            for raw in product(range(4), repeat=n):
                values = tuple(F(x) for x in raw)
                mean = sum(values, F(0)) / n
                tv = periodic_total_variation(values)
                self.assertLessEqual(max(values) - mean, tv / 2)
                cases += 1
        self.assertEqual(cases, sum(4 ** n for n in range(2, 8)))

    def test_factor_one_half_is_sharp(self):
        # One triangular spike on an increasingly fine periodic mesh.
        for n in (2, 5, 10, 100, 1000):
            values = [F(0)] * n + [F(1)]
            mean = sum(values, F(0)) / len(values)
            tv = periodic_total_variation(values)
            gap = max(values) - mean
            self.assertEqual(tv, F(2))
            self.assertEqual(gap, F(n, n + 1))
            self.assertLessEqual(gap, tv / 2)
            if n >= 10:
                self.assertGreater(gap / (tv / 2), F(9, 10))

    def test_exact_young_factorization(self):
        qs = (F(1, 7), F(1, 2), F(1), F(5, 3), F(7, 2))
        ts = (F(0), F(1, 11), F(1, 2), F(3, 2), F(7, 3), F(5))
        for q, t in product(qs, ts):
            gap = F(1, 2) * t**4 - q * t**3 + F(27, 32) * q**4
            factored = (
                (2 * t - 3 * q) ** 2
                * (4 * t**2 + 4 * q * t + 3 * q**2)
                / 32
            )
            self.assertEqual(gap, factored)
            self.assertGreaterEqual(gap, 0)
        for q in qs:
            t = F(3, 2) * q
            self.assertEqual(
                F(1, 2) * t**4 - q * t**3 + F(27, 32) * q**4,
                0,
            )

    def test_sharp_sobolev_constant_sixth_power(self):
        # C_S^6 = (16/27) pi^-4.
        cs6_without_pi = F(16, 27)
        self.assertEqual(F(27, 16) * cs6_without_pi, 1)
        self.assertEqual(27 * cs6_without_pi, 16)

    def test_new_peak_bound_strictly_improves_old_bound(self):
        cs6 = F(16, 27)  # common pi^-4 factor suppressed
        samples = (
            (F(1, 3), F(1, 2), F(2, 3), F(3, 5)),
            (F(1), F(1), F(1), F(1)),
            (F(7, 2), F(2, 5), F(9, 4), F(11, 7)),
        )
        for p, nu, a, b in samples:
            old = (2 + p) * b + 4 * nu * p * a + 27 * cs6 * p**4 * a**3
            new = (
                (2 + p / 2) * b
                + 2 * nu * p * a
                + F(27, 16) * cs6 * p**4 * a**3
            )
            expected_gap = (
                p * b / 2
                + 2 * nu * p * a
                + F(405, 16) * cs6 * p**4 * a**3
            )
            self.assertEqual(old - new, expected_gap)
            self.assertGreater(expected_gap, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
