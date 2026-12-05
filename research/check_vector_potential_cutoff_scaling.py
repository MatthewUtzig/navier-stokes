#!/usr/bin/env python3
"""Exact-rational radial scaling checks for the DSS vector-potential cutoff.

This checks only the radial integrals and powers used in the cutoff estimate.
It does not evaluate the Navier--Stokes profile, the vector-potential identity,
the certificate, or the full blow-up theorem. The common spherical factor 4*pi
is suppressed because it does not affect any scaling assertion.
"""
from fractions import Fraction as Q
import unittest


def annulus_radial_volume(radius: Q) -> Q:
    """Integral of rho**2 d rho over [R/2, R], without the 4*pi factor."""
    return (radius**3 - (radius / 2) ** 3) / 3


def annulus_gradient_error_sq(radius: Q) -> Q:
    """R**-4 times the annular radial volume."""
    return annulus_radial_volume(radius) / radius**4


def exterior_gradient_error_sq(radius: Q) -> Q:
    """Integral of rho**-4 rho**2 d rho from R to infinity."""
    return 1 / radius


def interior_l2_envelope_sq(radius: Q) -> Q:
    """Integral of rho**-2 rho**2 d rho from 0 to R."""
    return radius


def annulus_potential_correction_l2_sq(radius: Q) -> Q:
    """R**-2 times the annular radial volume."""
    return annulus_radial_volume(radius) / radius**2


class VectorPotentialCutoffScaling(unittest.TestCase):
    def test_annular_gradient_error_is_exactly_inverse_radius(self):
        for n in (1, 2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius * annulus_gradient_error_sq(radius), Q(7, 24)
            )

    def test_exterior_gradient_tail_is_exactly_inverse_radius(self):
        for n in (1, 2, 4, 8, 16, 64, 256):
            radius = Q(n)
            self.assertEqual(
                radius * exterior_gradient_error_sq(radius), Q(1)
            )

    def test_total_h1_error_squared_has_inverse_radius_scaling(self):
        for n in (1, 2, 4, 8, 16, 64, 256):
            radius = Q(n)
            total = (
                annulus_gradient_error_sq(radius)
                + exterior_gradient_error_sq(radius)
            )
            self.assertEqual(radius * total, Q(31, 24))

    def test_l2_envelope_and_potential_correction_scale_like_radius(self):
        for n in (1, 2, 4, 8, 16, 64, 256):
            radius = Q(n)
            interior = interior_l2_envelope_sq(radius)
            annulus = annulus_potential_correction_l2_sq(radius)
            self.assertEqual(interior / radius, Q(1))
            self.assertEqual(annulus / radius, Q(7, 24))
            self.assertEqual((interior + annulus) / radius, Q(31, 24))


if __name__ == "__main__":
    unittest.main(verbosity=2)
