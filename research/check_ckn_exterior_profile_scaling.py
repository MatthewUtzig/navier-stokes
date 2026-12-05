#!/usr/bin/env python3
"""Exact-rational geometry/scaling regressions for the CKN exterior lemma.

These tests check algebraic constants and scaling only. They do not prove CKN
epsilon regularity, pressure representation, or existence of a DSS profile.
"""
from fractions import Fraction as F
import unittest


def power_tail_integral(lower, power):
    """Exact integral of rho**(-power) from lower to infinity."""
    if lower <= 0 or type(power) is not int or power <= 1:
        raise ValueError("lower must be positive and power must exceed one")
    return lower ** (1 - power) / (power - 1)


class CKNExteriorProfileScalingTests(unittest.TestCase):
    def test_cutoff_ball_stays_away_from_origin(self):
        for eta in (F(1, 100), F(1, 32), F(1, 16), F(1, 8)):
            self.assertLessEqual(F(1, 2), 1 - 4 * eta)

    def test_near_origin_distance_lower_bound(self):
        for eta in (F(1, 100), F(1, 32), F(1, 16), F(1, 8)):
            self.assertGreaterEqual(F(1, 2) - eta, F(3, 8))

    def test_outer_region_distance_lower_bound(self):
        # |x| <= 9R/8 and |y| >= 2R imply |x-y| >= 7|y|/16.
        self.assertEqual(F(7, 16), 1 - F(9, 8) / 2)

    def test_mid_annulus_kernel_radial_integral(self):
        # Integral_r^infinity rho^(-2) d rho = 1/r.
        for r in (F(1, 100), F(1, 8), F(1, 2), F(3, 4)):
            self.assertEqual(power_tail_integral(r, 2), 1 / r)

    def test_near_origin_velocity_square_integral_bound(self):
        # rho^2/(rho+a)^2 <= 1, hence integral_0^(R/2) <= R/2.
        for rho, a in ((F(0), F(1, 3)), (F(1, 5), F(1, 7)),
                       (F(1, 2), F(1, 9)), (F(3, 4), F(1, 11))):
            self.assertLessEqual(rho * rho / ((rho + a) ** 2), 1)

    def test_outer_kernel_radial_integral(self):
        # Integral_(2R)^infinity rho^(-4) d rho = 1/(24 R^3).
        for radius in (F(1, 4), F(1), F(3, 2), F(7, 3)):
            exact = power_tail_integral(2 * radius, 4)
            self.assertEqual(exact, F(1, 24) * radius ** -3)

    def test_r_minus_three_is_absorbed_by_r_minus_two_r(self):
        # R^-3 <= (R^2 r)^-1 whenever 0 < r <= R.
        for radius, r in ((F(1), F(1, 8)), (F(2), F(1, 2)),
                          (F(3), F(2)), (F(5), F(5))):
            self.assertLessEqual(radius ** -3, (radius * radius * r) ** -1)

    def test_pressure_oscillation_scaling(self):
        # r * (R^-2 r^-1) = R^-2; L^(3/2) adds the factor r^2.
        for radius, eta in ((F(1), F(1, 8)), (F(2), F(1, 16)),
                            (F(5), F(1, 32))):
            r = eta * radius
            oscillation_sup = 1 / (radius * radius)
            l32_scale = oscillation_sup * r ** 2
            self.assertEqual(l32_scale, eta ** 2)

    def test_ckn_quantity_scales_as_eta_cubed(self):
        # r^-2 * (r^5/R^3) = (r/R)^3.
        for radius, eta in ((F(1), F(1, 8)), (F(2), F(1, 16)),
                            (F(7), F(1, 32))):
            r = eta * radius
            lhs = r ** -2 * r ** 5 / radius ** 3
            self.assertEqual(lhs, eta ** 3)

    def test_similarity_derivative_rescaling(self):
        # tau^((k+1)/2) * (eta sqrt(tau) |y|)^(-(k+1))
        # = eta^(-(k+1)) |y|^(-(k+1)); choose rational sqrt(tau).
        tau, sqrt_tau, eta, y = F(1, 16), F(1, 4), F(1, 8), F(3, 2)
        self.assertEqual(sqrt_tau * sqrt_tau, tau)
        for k in range(1, 8):
            lhs = sqrt_tau ** (k + 1) * (eta * sqrt_tau * y) ** (-(k + 1))
            rhs = eta ** (-(k + 1)) * y ** (-(k + 1))
            self.assertEqual(lhs, rhs)

    def test_dss_tail_integral_rates(self):
        # Radial measure turns r^-4, r^-6, r^-8 into L^-1, L^-3, L^-5.
        L = F(3, 2)
        self.assertEqual(power_tail_integral(L, 2), L ** -1)
        self.assertEqual(power_tail_integral(L, 4), L ** -3 / 3)
        self.assertEqual(power_tail_integral(L, 6), L ** -5 / 5)

    def test_relative_periodicity_preserves_vector_norm(self):
        O = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
        v = (F(2), F(-3, 2), F(5, 4))
        Ov = tuple(sum(F(O[i][j]) * v[j] for j in range(3)) for i in range(3))
        self.assertEqual(sum(x * x for x in Ov), sum(x * x for x in v))

    def test_relative_periodicity_preserves_matrix_frobenius_norm(self):
        O = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
        A = ((F(1), F(2), F(-1)), (F(2), F(3), F(4)), (F(-1), F(4), F(2)))
        OA = tuple(tuple(sum(F(O[i][k]) * A[k][j] for k in range(3))
                         for j in range(3)) for i in range(3))
        OAOt = tuple(tuple(sum(OA[i][k] * F(O[j][k]) for k in range(3))
                           for j in range(3)) for i in range(3))
        norm_a = sum(A[i][j] ** 2 for i in range(3) for j in range(3))
        norm_rotated = sum(OAOt[i][j] ** 2 for i in range(3) for j in range(3))
        self.assertEqual(norm_rotated, norm_a)


if __name__ == "__main__":
    unittest.main()
