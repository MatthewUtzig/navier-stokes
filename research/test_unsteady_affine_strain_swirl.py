"""Exact rational regression tests for affine-strain swirl scaling."""
import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from unsteady_affine_strain_swirl import (
    affine_strain_sigma_prefactor,
    build_report,
    finite_horizon_power,
    gaussian_core_width_regime,
    nonzero_circulation_vorticity_power,
    pressure_coefficients,
    zero_circulation_swirl_power,
)


class AffineStrainSwirlTests(unittest.TestCase):
    def test_finite_physical_horizon_threshold(self):
        self.assertEqual(finite_horizon_power(Fraction(1, 2)), 0)
        self.assertEqual(finite_horizon_power(Fraction(3, 5)), Fraction(-1, 5))
        self.assertEqual(finite_horizon_power(1), -1)

    def test_nonzero_and_zero_circulation_have_different_rates(self):
        alpha = Fraction(3, 5)
        self.assertEqual(nonzero_circulation_vorticity_power(alpha), Fraction(1, 5))
        self.assertEqual(zero_circulation_swirl_power(alpha), Fraction(-4, 5))
        self.assertEqual(nonzero_circulation_vorticity_power(1), 1)
        self.assertEqual(zero_circulation_swirl_power(1), 0)
        self.assertEqual(zero_circulation_swirl_power(Fraction(3, 2)), 1)

    def test_strain_prefactor(self):
        self.assertEqual(affine_strain_sigma_prefactor(Fraction(3, 5)), 6)
        self.assertEqual(affine_strain_sigma_prefactor(Fraction(2, 3)), 4)
        self.assertEqual(affine_strain_sigma_prefactor(1), 2)

    def test_gaussian_width_regimes(self):
        self.assertEqual(gaussian_core_width_regime(Fraction(1, 2)),
                         {"kind": "power", "tau_power": "1/2"})
        self.assertEqual(gaussian_core_width_regime(1),
                         {"kind": "log_corrected", "asymptotic": "tau*log(1/tau)"})
        self.assertEqual(gaussian_core_width_regime(2),
                         {"kind": "leray", "tau_power": "1"})

    def test_pressure_coefficients(self):
        self.assertEqual(pressure_coefficients(2, 3),
                         (Fraction(1, 4), Fraction(-7, 2)))

    def test_report_preserves_scope_and_tail_distinction(self):
        report = build_report()
        self.assertIn("not finite-energy blow-up", report["status"])
        self.assertIn("zero_circulation_swirl_gradient", report["constant_b"])
        self.assertIn("nonzero_circulation_vorticity", report["constant_b"])


if __name__ == "__main__":
    unittest.main()
