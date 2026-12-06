#!/usr/bin/env python3
"""Exact-rational scaling checks for NS-10-S10.

This is an exponent/consistency regression only. It does not solve the PDE,
evaluate a Leray projection, or certify the analytic proof in the companion note.
"""
from fractions import Fraction
import unittest


def exponents(alpha):
    alpha = Fraction(alpha)
    return {
        "velocity_L3": Fraction(2) - alpha,
        "velocity_Hhalf": Fraction(2) - alpha,
        "kinetic_energy": Fraction(5) - 2 * alpha,
        "lifted_gradient_L2": Fraction(3, 2) - alpha,
        "quadratic_source_L2": Fraction(3, 2) - 2 * alpha,
        "meridional_acceleration_L2": Fraction(5, 2) - 2 * alpha,
        "heat_response_L1_L51": Fraction(4) - 2 * alpha,
        "diffusive_impulse_ratio": Fraction(2) - alpha,
    }


class CriticalScalingTests(unittest.TestCase):
    def test_s6_subcritical_amplitude(self):
        e = exponents(Fraction(3, 2))
        self.assertEqual(e["velocity_L3"], Fraction(1, 2))
        self.assertEqual(e["velocity_Hhalf"], Fraction(1, 2))
        self.assertEqual(e["kinetic_energy"], Fraction(2))
        self.assertEqual(e["lifted_gradient_L2"], Fraction(0))
        self.assertEqual(e["quadratic_source_L2"], Fraction(-3, 2))
        self.assertEqual(e["meridional_acceleration_L2"], Fraction(-1, 2))
        self.assertEqual(e["heat_response_L1_L51"], Fraction(1))
        self.assertEqual(e["diffusive_impulse_ratio"], Fraction(1, 2))

    def test_navier_stokes_critical_amplitude(self):
        e = exponents(Fraction(2))
        self.assertEqual(e["velocity_L3"], Fraction(0))
        self.assertEqual(e["velocity_Hhalf"], Fraction(0))
        self.assertEqual(e["kinetic_energy"], Fraction(1))
        self.assertEqual(e["lifted_gradient_L2"], Fraction(-1, 2))
        self.assertEqual(e["quadratic_source_L2"], Fraction(-5, 2))
        self.assertEqual(e["meridional_acceleration_L2"], Fraction(-3, 2))
        self.assertEqual(e["heat_response_L1_L51"], Fraction(0))
        self.assertEqual(e["diffusive_impulse_ratio"], Fraction(0))

    def test_criticality_is_exactly_alpha_two(self):
        self.assertEqual(exponents(Fraction(2))["velocity_L3"], 0)
        self.assertGreater(exponents(Fraction(3, 2))["velocity_L3"], 0)
        self.assertLess(exponents(Fraction(5, 2))["velocity_L3"], 0)

    def test_heat_response_is_square_of_l3_scaling(self):
        for alpha in (
            Fraction(0), Fraction(1), Fraction(3, 2),
            Fraction(2), Fraction(5, 2), Fraction(3),
        ):
            e = exponents(alpha)
            self.assertEqual(
                e["heat_response_L1_L51"],
                2 * e["velocity_L3"],
            )

    def test_diffusive_impulse_tracks_critical_velocity_scaling(self):
        for alpha in (
            Fraction(0), Fraction(1), Fraction(3, 2),
            Fraction(2), Fraction(5, 2), Fraction(3),
        ):
            e = exponents(alpha)
            self.assertEqual(
                e["diffusive_impulse_ratio"],
                e["velocity_L3"],
            )

    def test_acceleration_and_source_exponents(self):
        for alpha in (
            Fraction(0), Fraction(1), Fraction(3, 2),
            Fraction(2), Fraction(5, 2), Fraction(3),
        ):
            e = exponents(alpha)
            self.assertEqual(
                e["meridional_acceleration_L2"],
                e["quadratic_source_L2"] + 1,
            )

    def test_energy_is_supercritical_relative_to_l3(self):
        for alpha in (
            Fraction(3, 2), Fraction(2), Fraction(5, 2),
        ):
            e = exponents(alpha)
            self.assertEqual(
                e["kinetic_energy"],
                2 * e["velocity_L3"] + 1,
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
