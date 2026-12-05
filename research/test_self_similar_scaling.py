"""Exact rational tests for the self-similar scaling ledger."""
import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from self_similar_scaling import (
    build_report,
    fourier_tail_behavior,
    fourier_tail_radial_exponent,
    lp_scaling_exponent,
    outer_cutoff_scaled_power,
    radial_tail_behavior,
    radial_tail_growth_exponent,
    sobolev_l2_scaling_exponent,
)


class SelfSimilarScalingTests(unittest.TestCase):
    def test_critical_lp_and_neighboring_norms(self):
        self.assertEqual(lp_scaling_exponent(2), Fraction(1, 4))
        self.assertEqual(lp_scaling_exponent(3), Fraction(0))
        self.assertEqual(lp_scaling_exponent(6), Fraction(-1, 4))
        self.assertEqual(lp_scaling_exponent(None), Fraction(-1, 2))

    def test_homogeneous_sobolev_exponents(self):
        self.assertEqual(sobolev_l2_scaling_exponent(0), Fraction(1, 4))
        self.assertEqual(sobolev_l2_scaling_exponent(Fraction(1, 2)), 0)
        self.assertEqual(sobolev_l2_scaling_exponent(1), Fraction(-1, 4))
        self.assertEqual(sobolev_l2_scaling_exponent(2), Fraction(-3, 4))

    def test_one_over_r_tail_is_l2_power_l3_log_l6_integrable(self):
        self.assertEqual(radial_tail_growth_exponent(1, 2), 1)
        self.assertEqual(radial_tail_growth_exponent(1, 3), 0)
        self.assertEqual(radial_tail_growth_exponent(1, 6), -3)
        self.assertEqual(radial_tail_behavior(1, 2)["kind"], "power_growth")
        self.assertEqual(radial_tail_behavior(1, 3)["kind"], "logarithmic_growth")
        self.assertEqual(radial_tail_behavior(1, 6)["kind"], "convergent")

    def test_gradient_tail_is_square_integrable(self):
        self.assertEqual(radial_tail_growth_exponent(2, 2), -1)
        self.assertEqual(radial_tail_behavior(2, 2)["kind"], "convergent")

    def test_outer_cutoff_keeps_kinetic_energy_order_one(self):
        self.assertEqual(outer_cutoff_scaled_power(1, 2), 0)

    def test_critical_h12_fourier_tail_is_logarithmic(self):
        self.assertEqual(fourier_tail_radial_exponent(2, Fraction(1, 2)), -1)
        self.assertEqual(
            fourier_tail_behavior(2, Fraction(1, 2)),
            "logarithmic_divergence",
        )

    def test_report_keeps_proof_status_explicit(self):
        report = build_report()
        self.assertEqual(report["formal_Lp_exponents"]["p=3"], "0")
        self.assertEqual(report["dissipation_model"]["enstrophy_power"], "-1/2")
        self.assertTrue(report["dissipation_model"]["time_integrable_near_T"])
        self.assertIn("not a blowup construction", report["status"])


if __name__ == "__main__":
    unittest.main()
