#!/usr/bin/env python3
"""Exact-rational power-counting checks for DSS pressure-gauge elimination.

This verifies the radial exponents and elementary integral coefficients used
in the companion proof note. It does not verify the PDE, the singular-integral
representation, the interior elliptic estimate, or Liouville's theorem.
"""
from fractions import Fraction as Q
import unittest


def bounded_moment_surface_scale(radius: Q) -> Q:
    """R**2 surface area factor times the |W|**2 = O(R**-2) envelope."""
    return radius**2 * radius**-2


def inner_pressure_remainder_scale(radius: Q) -> Q:
    """R**-3 times the bound integral_0^(R/2) r**3/(1+r)**3 dr <= R/2."""
    return radius**-3 * (radius / 2)


def near_kernel_pressure_scale(radius: Q) -> Q:
    """R**-3 times integral_0^(R/2) dz, from |z|**-2 in three dimensions."""
    return radius**-3 * (radius / 2)


def middle_pressure_scale(radius: Q) -> Q:
    """Kernel R**-2 * source R**-3 * volume R**3."""
    return radius**-2 * radius**-3 * radius**3


def far_pressure_scale(radius: Q) -> Q:
    """Exact integral integral_(2R)^infinity r**-3 dr."""
    return Q(1, 2) * (2 * radius) ** -2


def gradient_from_pressure_value(radius: Q) -> Q:
    """Interior estimate term R**-1 * sup|q_c|, with q_c=O(R**-2)."""
    return radius**-1 * radius**-2


def gradient_from_poisson_source(radius: Q) -> Q:
    """Interior estimate term R * sup|Delta q_c|, with Delta q_c=O(R**-4)."""
    return radius * radius**-4


class PressureGaugePowerCounting(unittest.TestCase):
    def test_bounded_moment_surface_scaling(self):
        for n in (2, 4, 8, 16, 64, 256):
            self.assertEqual(bounded_moment_surface_scale(Q(n)), Q(1))

    def test_all_four_pressure_regions_are_inverse_square(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius**2 * inner_pressure_remainder_scale(radius), Q(1, 2)
            )
            self.assertEqual(
                radius**2 * near_kernel_pressure_scale(radius), Q(1, 2)
            )
            self.assertEqual(
                radius**2 * middle_pressure_scale(radius), Q(1)
            )
            self.assertEqual(radius**2 * far_pressure_scale(radius), Q(1, 8))

    def test_both_interior_gradient_terms_are_inverse_cube(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius**3 * gradient_from_pressure_value(radius), Q(1)
            )
            self.assertEqual(
                radius**3 * gradient_from_poisson_source(radius), Q(1)
            )

    def test_profile_equation_remainder_is_at_most_inverse_radius(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            drift = radius * radius**-2
            convection = radius**-1 * radius**-2
            diffusion = radius**-3
            pressure_gradient = radius**-3
            self.assertEqual(radius * drift, Q(1))
            self.assertLessEqual(radius * convection, Q(1))
            self.assertLessEqual(radius * diffusion, Q(1))
            self.assertLessEqual(radius * pressure_gradient, Q(1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
