#!/usr/bin/env python3
"""Regression tests for the exact-rational interval reference and verifier bugs."""
from dataclasses import dataclass
from fractions import Fraction as F
import unittest

from rational_interval_reference import RationalInterval as RI


@dataclass(frozen=True)
class PartialBall:
    """Small exact model of Arb's documented ball-order comparisons."""

    lo: F
    hi: F

    def __lt__(self, other: "PartialBall") -> bool:
        return self.hi < other.lo

    def __gt__(self, other: "PartialBall") -> bool:
        return self.lo > other.hi

    def __float__(self) -> float:
        # python-flint's float conversion returns the ball midpoint.
        return float((self.lo + self.hi) / 2)

    def __mul__(self, other: "PartialBall") -> "PartialBall":
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return PartialBall(min(products), max(products))


class RationalIntervalTests(unittest.TestCase):
    def test_decimal_strings_are_exact(self):
        interval = RI.parse("[0.1, 0.3]")
        self.assertEqual(interval.lo, F(1, 10))
        self.assertEqual(interval.hi, F(3, 10))

    def test_midpoint_equality_is_not_interval_equality(self):
        a = PartialBall(F(9, 10), F(11, 10))
        b = PartialBall(F(4, 5), F(6, 5))
        self.assertEqual(float(a), float(b))
        self.assertNotEqual((a, a), (b, b))
        self.assertNotEqual(RI(a.lo, a.hi), RI(b.lo, b.hi))
        self.assertFalse(RI(a.lo, a.hi).same_exact_value(RI(b.lo, b.hi)))

    def test_interval_inequality_does_not_prove_nonzero(self):
        d = RI.parse("[-0.1, 0.3]")
        self.assertNotEqual(d, RI.point(0))
        self.assertTrue(d.contains_zero())
        self.assertFalse(d.excludes_zero())

    def test_rational_multiplication_encloses_all_four_corners(self):
        x = RI(F(-101, 100), F(101, 100))
        y = RI(F(99, 100), F(104, 100))
        product = x * y
        expected = F(1313, 1250)
        self.assertEqual(product, RI(-expected, expected))

    def test_partial_order_min_max_can_miss_product_extrema(self):
        # Valid uncertain endpoint balls: every possible lower endpoint
        # is below every possible upper endpoint in each input interval.
        lx = PartialBall(F(-101, 100), F(-99, 100))
        hx = PartialBall(F(99, 100), F(101, 100))
        ly = PartialBall(F(99, 100), F(101, 100))
        hy = PartialBall(F(102, 100), F(104, 100))
        self.assertTrue(lx < hx)
        self.assertTrue(ly < hy)

        candidates = (lx * ly, lx * hy, hx * ly, hx * hy)
        # This reproduces Python min/max over Arb-like overlapping balls.
        buggy_lo = min(candidates)
        buggy_hi = max(candidates)
        true_lo = min(candidate.lo for candidate in candidates)
        true_hi = max(candidate.hi for candidate in candidates)

        self.assertGreater(buggy_lo.lo, true_lo)
        self.assertLess(buggy_hi.hi, true_hi)

    def test_sqrt_is_outward_rounded(self):
        root = RI.point(2).sqrt(bits=128)
        self.assertLessEqual(root.lo * root.lo, 2)
        self.assertGreaterEqual(root.hi * root.hi, 2)
        self.assertLessEqual(root.hi - root.lo, F(1, 1 << 128))

    def test_reciprocal_requires_zero_exclusion(self):
        positive = RI(F(2), F(4)).reciprocal()
        self.assertEqual(positive, RI(F(1, 4), F(1, 2)))
        with self.assertRaises(ZeroDivisionError):
            RI(F(-1, 10), F(3, 10)).reciprocal()


if __name__ == "__main__":
    unittest.main()
