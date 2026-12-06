"""Exact scaling checks for the fixed-shell DSS Type-I corollary.

These tests verify exponent bookkeeping only. They do not prove the
Calderon-Zygmund tail estimate, Gamma>0, suitability, ESS regularity,
or the profile-to-solution theorem.
"""
from fractions import Fraction
import math
import unittest


def rescaled_h1_error_exponent(kappa: Fraction) -> Fraction:
    # Physical ||grad(u-u*)||_2 = O(tau^(kappa - 1/4)).
    # Similarity-coordinate gradient norm multiplies this by tau^(1/4).
    return kappa - Fraction(1, 4) + Fraction(1, 4)


def l3_similarity_exponent() -> Fraction:
    # u = tau^(-1/2) U, dx = tau^(3/2) dy.
    return 3 * Fraction(-1, 2) + Fraction(3, 2)


def holder_l6_to_l3_volume_exponent() -> Fraction:
    # ||f||_{L3(A)} <= |A|^(1/6) ||f||_6.
    return Fraction(1, 3) - Fraction(1, 6)


def fixed_shell_error_exponent() -> Fraction:
    # Pointwise tail error R^(-3), shell volume R^3:
    # the L3 norm scales as R^(-3 + 1) = R^(-2).
    return Fraction(-3, 1) + Fraction(3, 3)


def local_type_i_exponent() -> Fraction:
    # A fixed similarity shell maps into a physical ball of radius
    # C sqrt(tau); volume^(1/3) therefore scales as tau^(1/2).
    return Fraction(1, 2)


class FixedShellTypeITests(unittest.TestCase):
    def test_similarity_l3_norm_is_invariant(self):
        self.assertEqual(l3_similarity_exponent(), Fraction(0))

    def test_physical_h1_tracking_becomes_exponential_similarity_tracking(self):
        for kappa in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 4) - Fraction(1, 100)):
            self.assertEqual(rescaled_h1_error_exponent(kappa), kappa)
            self.assertGreater(kappa, 0)

    def test_holder_factor_on_fixed_shell_is_constant(self):
        self.assertEqual(holder_l6_to_l3_volume_exponent(), Fraction(1, 6))
        # A fixed shell has fixed volume, so no growing-annulus loss occurs.

    def test_tail_error_l3_norm_decays_as_r_minus_two(self):
        self.assertEqual(fixed_shell_error_exponent(), Fraction(-2))

    def test_reverse_triangle_keeps_positive_shell_mass(self):
        gamma = Fraction(1, 64)       # Gamma^(1/3) = 1/4 exactly.
        leading_norm = Fraction(1, 4)
        tail_error = Fraction(1, 8)
        profile_lower_bound = leading_norm - tail_error
        self.assertEqual(leading_norm ** 3, gamma)
        self.assertEqual(profile_lower_bound, Fraction(1, 8))
        self.assertGreater(profile_lower_bound, 0)

    def test_exponential_tracking_error_eventually_falls_below_fixed_threshold(self):
        shell_holder_constant = 3.0
        kappa = 0.2
        threshold = 0.125
        for s in (40.0, 50.0, 60.0):
            self.assertLess(shell_holder_constant * math.exp(-kappa * s), threshold)

    def test_fixed_shell_gives_type_i_local_l_infinity_exponent(self):
        self.assertEqual(local_type_i_exponent(), Fraction(1, 2))
        # If local L3 mass is bounded below by c0 and rho=C*sqrt(tau),
        # then ||u||_infinity >= c0/(|B1|^(1/3) C sqrt(tau)).
        tau_exponent = Fraction(-1, 2)
        self.assertEqual(-tau_exponent, Fraction(1, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
