#!/usr/bin/env python3
"""Exact-rational angular-moment checks for the third Newtonian kernel."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import unittest


def delta(a: int, b: int) -> int:
    return int(a == b)


@lru_cache(maxsize=None)
def pairing_sum(indices: tuple[int, ...]) -> int:
    """Sum of Kronecker-delta products over all pairings of even indices."""
    if not indices:
        return 1
    if len(indices) % 2:
        return 0
    first = indices[0]
    return sum(
        delta(first, indices[j]) * pairing_sum(indices[1:j] + indices[j + 1:])
        for j in range(1, len(indices))
    )


def normalized_sphere_moment(indices: tuple[int, ...]) -> Fraction:
    """Return (1/4pi) integral_S2 theta_{i1}...theta_{im} dtheta."""
    degree = len(indices)
    if degree % 2:
        return Fraction(0)
    denominator = 1
    for odd in range(3, degree + 2, 2):
        denominator *= odd
    return Fraction(pairing_sum(indices), denominator)


def h_angular_moment(i: int, j: int, k: int, extra: tuple[int, ...]) -> Fraction:
    """Angular integral of the bracket in H_ijk times the extra theta factors."""
    return (
        3 * delta(i, k) * normalized_sphere_moment((j,) + extra)
        + 3 * delta(j, k) * normalized_sphere_moment((i,) + extra)
        + 3 * delta(i, j) * normalized_sphere_moment((k,) + extra)
        - 15 * normalized_sphere_moment((i, j, k) + extra)
    )


class PressureKernelMomentTests(unittest.TestCase):
    def test_zeroth_moment_all_index_triples(self):
        checked = 0
        for i, j, k in product(range(3), repeat=3):
            self.assertEqual(h_angular_moment(i, j, k, ()), Fraction(0))
            checked += 1
        self.assertEqual(checked, 27)

    def test_first_moment_all_index_quadruples(self):
        checked = 0
        for i, j, k, ell in product(range(3), repeat=4):
            self.assertEqual(h_angular_moment(i, j, k, (ell,)), Fraction(0))
            checked += 1
        self.assertEqual(checked, 81)

    def test_second_moment_all_index_quintuples(self):
        checked = 0
        for i, j, k, ell, m in product(range(3), repeat=5):
            self.assertEqual(h_angular_moment(i, j, k, (ell, m)), Fraction(0))
            checked += 1
        self.assertEqual(checked, 243)

    def test_odd_sphere_moments_vanish_exactly(self):
        for degree in (1, 3, 5):
            for indices in product(range(3), repeat=degree):
                self.assertEqual(normalized_sphere_moment(indices), Fraction(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
