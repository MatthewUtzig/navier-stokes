#!/usr/bin/env python3
"""Exact exponent and Young-scaling checks for the NS-07 H1 inequality."""
from fractions import Fraction as Q
import unittest


class H1PerturbationScalingTests(unittest.TestCase):
    def test_l2_l6_interpolation_exponent(self):
        # 1/3 = (1/2)(1/2) + (1/2)(1/6); cubing gives powers 3/2.
        reciprocal_l3 = Q(1, 2) * Q(1, 2) + Q(1, 2) * Q(1, 6)
        self.assertEqual(reciprocal_l3, Q(1, 3))
        self.assertEqual(3 * Q(1, 2) * Q(1, 1), Q(3, 2))

    def test_young_exponents_produce_D_squared_and_X_sixth(self):
        p, q = Q(4, 3), Q(4)
        self.assertEqual(1 / p + 1 / q, 1)
        self.assertEqual(Q(3, 2) * p, 2)
        self.assertEqual(Q(3, 2) * q, 6)

    def test_viscosity_scaling(self):
        # (nu^(3/4) D^(3/2))^(4/3) -> nu D^2;
        # (nu^(-3/4) X^(3/2))^4 -> nu^-3 X^6.
        self.assertEqual(Q(3, 4) * Q(4, 3), 1)
        self.assertEqual(-Q(3, 4) * Q(4), -3)
        self.assertEqual(Q(3, 2) * Q(4, 3), 2)
        self.assertEqual(Q(3, 2) * Q(4), 6)

    def test_absorption_leaves_positive_viscous_margin(self):
        # The two displayed absorptions consume at most 3/16 + 1/4
        # of nu*D^2, leaving 9/16; the note weakens this to 1/2.
        consumed = Q(3, 16) + Q(1, 4)
        remaining = 1 - consumed
        self.assertEqual(remaining, Q(9, 16))
        self.assertGreaterEqual(remaining, Q(1, 2))

    def test_residual_young_scaling(self):
        # R*D <= nu/4 D^2 + nu^-1 R^2 has consistent homogeneity.
        self.assertEqual(Q(1, 2) * Q(2), 1)
        self.assertEqual(-Q(1), -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
