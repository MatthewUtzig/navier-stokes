#!/usr/bin/env python3
"""Unit tests for exact-rational sufficient DSS transfer cutoffs."""
from fractions import Fraction as F
import unittest

from dss_l3_transfer_n0 import sufficient_condition_holds, sufficient_n0


class SufficientCutoffTests(unittest.TestCase):
    def test_exact_minimal_cutoff(self):
        args = (F(2), F(3, 2), F(1, 2), F(1, 4), F(2, 3))
        n0 = sufficient_n0(*args)
        self.assertGreaterEqual(n0, 1)
        self.assertTrue(sufficient_condition_holds(n0, *args))
        if n0 > 1:
            self.assertFalse(sufficient_condition_holds(n0 - 1, *args))

    def test_small_and_large_coefficients(self):
        small = sufficient_n0(F(1, 10), F(2), F(1), F(1), F(1))
        large = sufficient_n0(F(10), F(1, 10), F(1, 10), F(1, 20), F(1, 10))
        self.assertLessEqual(small, large)

    def test_rejects_nonpositive_inputs(self):
        with self.assertRaises(ValueError):
            sufficient_n0(1, 1, 1, 0, 1)

    def test_monotone_tail(self):
        args = (F(7, 3), F(5, 4), F(1, 3), F(2, 7), F(3, 5))
        n0 = sufficient_n0(*args)
        for n in range(n0, n0 + 50):
            self.assertTrue(sufficient_condition_holds(n, *args))


if __name__ == "__main__":
    unittest.main()
