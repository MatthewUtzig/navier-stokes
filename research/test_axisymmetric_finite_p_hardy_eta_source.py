#!/usr/bin/env python3
"""Exact coefficient checks for finite-p Hardy control of the eta source."""
from fractions import Fraction as F
import unittest


class FinitePHardyEtaTests(unittest.TestCase):
    def test_dissipation_coefficient(self):
        # 4 nu(q-1)/q * (q^2/4) = nu(q-1)q.
        for q in range(2, 129):
            left = F(4 * (q - 1), q) * F(q * q, 4)
            right = F((q - 1) * q)
            self.assertEqual(left, right)

    def test_hardy_to_dissipation_ratio(self):
        # [q^2/(8 pi^2)] / [nu(q-1)q] = q/[8 pi^2 nu(q-1)].
        for q in range(2, 129):
            ratio = F(q * q, 8) / F((q - 1) * q)
            self.assertEqual(ratio, F(q, 8 * (q - 1)))

    def test_eta_source_q4_ratio(self):
        # q=4: F4 <= (1/(6 pi^2 nu)) D4.
        self.assertEqual(F(4, 8 * 3), F(1, 6))

    def test_limit_of_coefficient(self):
        # q/(q-1) decreases to 1 from above.
        previous = F(2, 1)
        for q in range(2, 129):
            current = F(q, q - 1)
            self.assertLessEqual(current, previous)
            self.assertGreater(current, F(1))
            previous = current


if __name__ == "__main__":
    unittest.main(verbosity=2)
