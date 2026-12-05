"""Exact-rational tests for the algebraic far-field profile expansion."""

import unittest
from fractions import Fraction as Q

from verify_radial_profile_algebraic_tail import (
    far_field_exponents,
    leading_balance,
    next_balance,
    verify,
)


class RadialProfileAlgebraicTailTests(unittest.TestCase):
    def test_all_far_field_balance_checks_pass(self):
        report = verify()
        self.assertTrue(all(report["checks"].values()), report["checks"])

    def test_decay_exponent_is_strictly_above_two(self):
        for lam in (Q(1, 10), Q(1, 2), Q(1), Q(3), Q(10)):
            for h in (Q(1, 3), Q(1), Q(4), Q(9)):
                p, _b = far_field_exponents(lam, Q(4), h)
                self.assertGreater(p, 2)

    def test_first_two_asymptotic_orders_cancel(self):
        lam, s, h = Q(1), Q(4), Q(4)
        p, b = far_field_exponents(lam, s, h)
        self.assertEqual(leading_balance(lam, h, p), 0)
        self.assertEqual(next_balance(lam, s, h, p, b), 0)

    def test_first_correction_vanishes_when_lambda_h_equals_one(self):
        p, b = far_field_exponents(Q(1), Q(4), Q(1))
        self.assertEqual(p, 7)
        self.assertEqual(b, 0)


if __name__ == "__main__":
    unittest.main()
