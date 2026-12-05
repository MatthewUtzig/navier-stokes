#!/usr/bin/env python3
"""Exact-rational scaling checks for the DSS every-sphere shell law.

The checks verify the radial powers in the differentiated boundary-flux
identity. They do not prove the PDE energy identity or the analytic pressure
gauge lemma; those are established in the companion research notes.
"""
from fractions import Fraction as Q
import unittest


def boundary_flux_derivative_envelope(radius: Q) -> Q:
    """2 R * O(R^-3) + R**2 * O(R^-4)."""
    return 2 * radius * radius**-3 + radius**2 * radius**-4


def shell_gradient_energy_envelope(radius: Q) -> Q:
    """Surface area O(R**2) times |grad W|**2 = O(R^-4)."""
    return radius**2 * radius**-4


def shell_derivative_envelope(radius: Q, viscosity: Q) -> Q:
    """(4 nu * T(R) + |remainder'(R)|) / R."""
    return (
        4 * viscosity * shell_gradient_energy_envelope(radius)
        + boundary_flux_derivative_envelope(radius)
    ) / radius


def shell_limit_tail_envelope(radius: Q, viscosity: Q) -> Q:
    """Integral from R to infinity of (4 nu + 3) r**-3."""
    return (4 * viscosity + 3) / (2 * radius**2)


class EverySphereShellLawScaling(unittest.TestCase):
    def test_each_boundary_flux_derivative_is_inverse_square(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius**2 * boundary_flux_derivative_envelope(radius), Q(3)
            )

    def test_gradient_shell_energy_is_inverse_square(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius**2 * shell_gradient_energy_envelope(radius), Q(1)
            )

    def test_shell_derivative_is_inverse_cube(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            for viscosity in (Q(1), Q(2), Q(5)):
                self.assertEqual(
                    radius**3 * shell_derivative_envelope(radius, viscosity),
                    4 * viscosity + 3,
                )

    def test_integrated_shell_tail_is_inverse_square(self):
        for n in (2, 4, 8, 16, 64, 256):
            radius = Q(n)
            for viscosity in (Q(1), Q(2), Q(5)):
                self.assertEqual(
                    radius**2 * shell_limit_tail_envelope(radius, viscosity),
                    (4 * viscosity + 3) / 2,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
