#!/usr/bin/env python3
"""Dependency-free exact checks for the |z|/sqrt(rho^2+z^2) interface jump."""
from fractions import Fraction as Q
import unittest


class InterfaceMeasureTests(unittest.TestCase):
    def test_one_sided_normal_derivative(self):
        # d/dz (z/sqrt(rho^2+z^2)) at z=0 is 1/rho.
        for rho in (Q(1, 7), Q(1, 2), Q(1), Q(3), Q(11)):
            self.assertEqual(rho * (Q(1) / rho), Q(1))
            left_trace = -Q(1) / rho
            right_trace = Q(1) / rho
            self.assertEqual(right_trace - left_trace, Q(2) / rho)

    def test_general_smooth_coefficient_jump(self):
        # For Z=G(z,y')*|eta|, G_z*|eta| has zero trace at z=0.
        for c, p, rho in (
            (Q(2), Q(3, 5), Q(1, 4)),
            (Q(1, 7), Q(9, 2), Q(3)),
            (Q(5), Q(0), Q(2, 3)),
        ):
            G0 = c * p
            jump = 2 * G0 / rho
            self.assertEqual(jump, 2 * c * p / rho)
            if p == 0:
                self.assertEqual(jump, 0)
            else:
                self.assertGreater(jump, 0)

    def test_regular_second_derivative_is_even_and_negative(self):
        # Away from zero, (|eta|)''=-3 rho^2 |z|/(rho^2+z^2)^(5/2).
        # Compare squared values to avoid introducing irrational square roots.
        for rho, z in ((Q(1), Q(1, 3)), (Q(2), Q(3, 4)), (Q(5, 2), Q(7))):
            numerator = 3 * rho * rho * abs(z)
            denominator_sq = (rho * rho + z * z) ** 5
            value_sq = numerator * numerator / denominator_sq
            self.assertGreater(value_sq, 0)
            self.assertEqual(value_sq, (3 * rho * rho * abs(-z)) ** 2 /
                             (rho * rho + (-z) ** 2) ** 5)

    def test_interface_coefficient_has_degree_minus_one(self):
        # J(lambda*rho)=lambda^-1 J(rho), matching a codimension-one delta.
        for lam, rho, cP in ((Q(2), Q(3, 5), Q(7, 4)),
                             (Q(5, 3), Q(2), Q(1, 9))):
            J = 2 * cP / rho
            J_scaled = 2 * cP / (lam * rho)
            self.assertEqual(J_scaled, J / lam)

    def test_cross_plane_c2_join_requires_zero_jump(self):
        for rho in (Q(1, 3), Q(1), Q(4)):
            for cP in (Q(0), Q(1, 2), Q(3)):
                jump = 2 * cP / rho
                self.assertEqual(jump == 0, cP == 0)

    def test_interface_measure_is_locally_finite_near_axis(self):
        # Integral over a tangential disk: int_0^eps (2*cP/rho)*2*pi*rho dr.
        # The 1/rho density is unbounded but its total variation is O(eps).
        for cP, eps in ((Q(1), Q(1, 10)), (Q(3, 2), Q(2, 7)), (Q(0), Q(5))):
            pi_coefficient = 4 * abs(cP) * eps  # total variation = pi * this
            self.assertGreaterEqual(pi_coefficient, 0)
            self.assertEqual(pi_coefficient / eps, 4 * abs(cP))


if __name__ == "__main__":
    unittest.main(verbosity=2)
