#!/usr/bin/env python3
"""Tests for exact cutoff-flux bounds in the DSS enstrophy identity."""
import unittest
from fractions import Fraction

from dss_cutoff_flux_bounds import (
    boundary_flux_bounds, cutoff_flux_bounds,
)


class CutoffFluxTests(unittest.TestCase):
    def test_cutoff_bounds_are_exact(self):
        result = cutoff_flux_bounds(
            Cw="1", COmega="2", CgradOmega="3", nu="1",
            chi_slope="2", R="10",
        )
        self.assertEqual(result["dilation"], Fraction(52, 5))
        self.assertEqual(result["advection"], Fraction(39, 1000))
        self.assertEqual(result["diffusion"], Fraction(117, 2000))
        self.assertEqual(result["total"], Fraction(4199, 400))

    def test_boundary_flux_bounds_are_exact(self):
        result = boundary_flux_bounds(
            Cw="1", COmega="2", CgradOmega="3", nu="1", R="10"
        )
        self.assertEqual(result["dilation"], Fraction(26, 5))
        self.assertEqual(result["advection"], Fraction(13, 250))
        self.assertEqual(result["diffusion"], Fraction(39, 500))
        self.assertEqual(result["total"], Fraction(533, 100))

    def test_dilation_error_decays_as_inverse_radius(self):
        a = cutoff_flux_bounds(
            Cw=1, COmega=2, CgradOmega=3, nu=1, chi_slope=2, R=10
        )
        b = cutoff_flux_bounds(
            Cw=1, COmega=2, CgradOmega=3, nu=1, chi_slope=2, R=20
        )
        self.assertEqual(b["dilation"], a["dilation"] / 2)

    def test_transport_and_diffusion_errors_decay_cubically(self):
        a = cutoff_flux_bounds(
            Cw=1, COmega=2, CgradOmega=3, nu=1, chi_slope=2, R=10
        )
        b = cutoff_flux_bounds(
            Cw=1, COmega=2, CgradOmega=3, nu=1, chi_slope=2, R=20
        )
        self.assertEqual(b["advection"], a["advection"] / 8)
        self.assertEqual(b["diffusion"], a["diffusion"] / 8)

    def test_zero_velocity_envelope_removes_transport_error(self):
        result = cutoff_flux_bounds(
            Cw=0, COmega=2, CgradOmega=3, nu=1, chi_slope=2, R=10
        )
        self.assertEqual(result["advection"], 0)

    def test_zero_gradient_envelope_removes_diffusion_flux(self):
        result = cutoff_flux_bounds(
            Cw=1, COmega=2, CgradOmega=0, nu=1, chi_slope=2, R=10
        )
        self.assertEqual(result["diffusion"], 0)

    def test_nonpositive_viscosity_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "nu must be positive"):
            cutoff_flux_bounds(
                Cw=1, COmega=2, CgradOmega=3, nu=0,
                chi_slope=2, R=10,
            )

    def test_nonpositive_cutoff_slope_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "chi_slope must be positive"):
            cutoff_flux_bounds(
                Cw=1, COmega=2, CgradOmega=3, nu=1,
                chi_slope=0, R=10,
            )

    def test_invalid_radius_is_rejected(self):
        for radius in (0, -1, 2.0, True):
            with self.subTest(radius=radius):
                with self.assertRaises(ValueError):
                    cutoff_flux_bounds(
                        Cw=1, COmega=2, CgradOmega=3, nu=1,
                        chi_slope=2, R=radius,
                    )

    def test_float_and_negative_envelopes_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact rational"):
            cutoff_flux_bounds(
                Cw=1.0, COmega=2, CgradOmega=3, nu=1,
                chi_slope=2, R=10,
            )
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            cutoff_flux_bounds(
                Cw=1, COmega=-2, CgradOmega=3, nu=1,
                chi_slope=2, R=10,
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
