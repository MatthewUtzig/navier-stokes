"""Exact algebra checks for the correctly scaled constant-strain swirl equation."""
import unittest
from fractions import Fraction as Q


def swirl_laplacian_power(n):
    # L[rho^n] = F'' + F'/rho - F/rho^2 = (n^2 - 1) rho^(n-2).
    return n * n - 1


def stationary_swirl_coefficients():
    # The Euler ODE has characteristic roots n=+1 and n=-1:
    # F(rho)=A*rho+B/rho.
    return (1, -1)


def is_regular_and_decaying(A, B):
    # For F=A*rho+B/rho, regularity removes B and decay removes A.
    return B == 0 and A == 0


class CorrectedUniformStrainProfileTests(unittest.TestCase):
    def test_power_laplacian_and_stationary_modes(self):
        self.assertEqual(swirl_laplacian_power(1), 0)
        self.assertEqual(swirl_laplacian_power(-1), 0)
        self.assertEqual(swirl_laplacian_power(3), 8)
        self.assertEqual(swirl_laplacian_power(5), 24)
        self.assertEqual(stationary_swirl_coefficients(), (1, -1))

    def test_regular_axis_and_decay_force_zero_stationary_profile(self):
        self.assertFalse(is_regular_and_decaying(Q(1), Q(0)))
        self.assertFalse(is_regular_and_decaying(Q(0), Q(1)))
        self.assertFalse(is_regular_and_decaying(Q(1), Q(1)))
        self.assertTrue(is_regular_and_decaying(Q(0), Q(0)))


if __name__ == "__main__":
    unittest.main()
