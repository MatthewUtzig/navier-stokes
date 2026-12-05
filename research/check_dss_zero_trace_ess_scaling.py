#!/usr/bin/env python3
"""Exact scaling and elementary integrability checks for the zero-trace ESS route.

This checks only the similarity exponents and one-dimensional integrals. It
does not verify the PDE energy identity, suitable-solution properties, or the
Escauriaza--Seregin--Sverak theorem.
"""
from fractions import Fraction as Q
import math
import unittest


def velocity_lp_power(p: int) -> Q:
    """If u(t,x)=tau**(-1/2) W(x/sqrt(tau)), then ||u||_p**p scales as."""
    return Q(3 - p, 2)


def gradient_l2_squared_power() -> Q:
    """The squared L2 norm of grad u scales as tau**(-1/2)."""
    return Q(-1, 2)


def local_energy_time_coefficient(a: Q) -> Q:
    """For s=-a*log(tau), the local energy identity has 2a*E_R'(s)."""
    return 2 * a


def sqrt_time_integral(epsilon_root: Q) -> Q:
    """Integral_0^(epsilon_root**2) tau**(-1/2) d tau."""
    return 2 * epsilon_root


def pressure_log_time_integral(epsilon: float, radius: float) -> float:
    """Integral_0^epsilon log(radius/sqrt(tau)) d tau."""
    return epsilon * (math.log(radius / math.sqrt(epsilon)) + 0.5)


class ZeroTraceESSSimilarityScaling(unittest.TestCase):
    def test_similarity_clock_matches_local_energy_identity(self):
        self.assertEqual(local_energy_time_coefficient(Q(1)), Q(2))
        self.assertEqual(local_energy_time_coefficient(Q(1, 2)), Q(1))
        self.assertNotEqual(local_energy_time_coefficient(Q(1, 2)), Q(2))

    def test_velocity_lp_scaling(self):
        self.assertEqual(velocity_lp_power(2), Q(1, 2))
        self.assertEqual(velocity_lp_power(3), Q(0))
        self.assertEqual(velocity_lp_power(6), Q(-3, 2))

    def test_gradient_energy_is_time_integrable(self):
        exponent = gradient_l2_squared_power()
        self.assertEqual(exponent, Q(-1, 2))
        self.assertGreater(exponent, Q(-1))

    def test_gradient_time_integral_exactly(self):
        for n in (2, 4, 8, 16, 64, 256):
            root = Q(1, n)
            self.assertEqual(
                sqrt_time_integral(root), Q(2, n)
            )

    def test_pressure_log_singularity_is_time_integrable(self):
        for epsilon in (1e-2, 1e-4, 1e-6):
            value = pressure_log_time_integral(epsilon, 2.0)
            self.assertTrue(math.isfinite(value))
            self.assertGreater(value, 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
