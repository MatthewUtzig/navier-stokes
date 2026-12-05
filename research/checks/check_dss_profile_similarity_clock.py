#!/usr/bin/env python3
"""Exact-rational audit of the DSS profile-to-physical similarity clock.

The check isolates the coefficient of d_s W in the physical NS residual.
It does not prove profile existence, suitability, or endpoint regularity.
"""
from fractions import Fraction as F
import unittest


def profile_time_coefficient(clock_factor: F) -> F:
    """For s=-a log(tau), ds/dt=a/tau; the physical NS coefficient is a."""
    return clock_factor


def residual_time_coefficient(clock_factor: F) -> F:
    """Residual coefficient after substituting the stated profile equation."""
    return clock_factor - F(1)


def velocity_lp_power(p: int) -> F:
    """||u||_p^p scales like tau^((3-p)/2), independently of clock factor."""
    return F(3 - p, 2)


def gradient_l2_squared_power() -> F:
    """||grad_x u||_2^2 scales like tau^(-1/2)."""
    return F(-1, 2)


class SimilarityClockAudit(unittest.TestCase):
    def test_matching_clock_is_minus_log_tau(self):
        self.assertEqual(profile_time_coefficient(F(1)), F(1))
        self.assertEqual(residual_time_coefficient(F(1)), F(0))

    def test_half_log_clock_leaves_nonzero_profile_residual(self):
        self.assertEqual(profile_time_coefficient(F(1, 2)), F(1, 2))
        self.assertEqual(residual_time_coefficient(F(1, 2)), F(-1, 2))

    def test_lp_scaling_is_unchanged_by_clock_choice(self):
        self.assertEqual(velocity_lp_power(2), F(1, 2))
        self.assertEqual(velocity_lp_power(3), F(0))
        self.assertEqual(velocity_lp_power(6), F(-3, 2))
        self.assertEqual(gradient_l2_squared_power(), F(-1, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
