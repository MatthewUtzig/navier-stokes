#!/usr/bin/env python3
"""Unit tests for weighted_strain_certificate_gate.py."""
import unittest
from fractions import Fraction as F

from weighted_strain_certificate_gate import (
    GAMMA_HI,
    GAMMA_LO,
    evaluate_certificate,
    sqrt_interval,
)


def cert(lambda_lo: str, lambda_hi: str, *, delta=("0", "0"), residual=("0", "0")):
    return {
        "nu": "1",
        "A2": {"lower": "1", "upper": "1"},
        "B2": {"lower": "1", "upper": "1"},
        "deltaE": {"lower": delta[0], "upper": delta[1]},
        "residual_pairing": {"lower": residual[0], "upper": residual[1]},
        "Lambda": {"lower": lambda_lo, "upper": lambda_hi},
    }


class WeightedStrainGateTests(unittest.TestCase):
    def test_sqrt_interval_exact_and_nonexact(self):
        self.assertEqual(sqrt_interval(F(9, 16)), (F(3, 4), F(3, 4)))
        lo, hi = sqrt_interval(F(2), digits=8)
        self.assertLessEqual(lo * lo, 2)
        self.assertGreaterEqual(hi * hi, 2)
        self.assertEqual(hi - lo, F(1, 10**8))

    def test_gate_uses_corrected_certified_radial_constant(self):
        self.assertEqual(GAMMA_LO, F(11890275173055, 50_000_000_000_000))
        self.assertEqual(GAMMA_HI, F(11890275173056, 50_000_000_000_000))
        # The prior provisional upper endpoint is below the corrected lower endpoint.
        self.assertLess(F(1189027511, 5_000_000_000), GAMMA_LO)

    def test_rejects_small_strain_envelope(self):
        result = evaluate_certificate(cert("1", "1"))
        self.assertEqual(result["status"], "REJECTED")

    def test_passes_necessary_condition_for_large_envelope(self):
        result = evaluate_certificate(cert("10", "10"))
        self.assertEqual(result["status"], "NECESSARY_CONDITION_PASSED")

    def test_uncertain_envelope_is_inconclusive(self):
        result = evaluate_certificate(cert("1", "10"))
        self.assertEqual(result["status"], "INCONCLUSIVE")

    def test_endpoint_and_residual_terms_are_signed_correctly(self):
        # Positive residual pairing is subtracted from T.
        result = evaluate_certificate(cert("1", "1", residual=("11/10", "11/10")))
        self.assertEqual(result["status"], "NECESSARY_CONDITION_PASSED")

    def test_derives_residual_pairing_from_l2(self):
        data = cert("1", "1")
        data.pop("residual_pairing")
        data["residual_l2"] = {"lower": "0", "upper": "1/10"}
        result = evaluate_certificate(data)
        self.assertEqual(result["residual_pairing"], ["-1/10", "1/10"])
        self.assertEqual(result["status"], "REJECTED")

    def test_derives_deltaE_from_endpoint_enstrophies(self):
        data = cert("10", "10")
        data.pop("deltaE")
        data["E0"] = {"lower": "1", "upper": "1"}
        data["E1"] = {"lower": "2", "upper": "2"}
        result = evaluate_certificate(data)
        self.assertEqual(result["deltaE"], ["1/1", "1/1"])
        self.assertEqual(result["status"], "NECESSARY_CONDITION_PASSED")

    def test_rejects_bad_interval(self):
        bad = cert("1", "1")
        bad["A2"] = {"lower": "2", "upper": "1"}
        with self.assertRaises(ValueError):
            evaluate_certificate(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
