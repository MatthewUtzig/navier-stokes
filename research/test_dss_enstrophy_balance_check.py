#!/usr/bin/env python3
"""Tests for interval compatibility with the DSS enstrophy balance."""
import copy
import json
import unittest
from pathlib import Path

from dss_enstrophy_balance_check import CheckFailure, verify_payload


EXAMPLES = Path(__file__).parent / "examples"


def payload(name="dss_enstrophy_balance_compatible.json"):
    return json.loads((EXAMPLES / name).read_text())


class EnstrophyBalanceTests(unittest.TestCase):
    def test_certified_within_flux_budget(self):
        report = verify_payload(payload())
        self.assertEqual(report["status"], "CERTIFIED_WITHIN_FLUX_BUDGET")
        self.assertEqual(report["required_stretching"], "[3, 25/8]")

    def test_disjoint_intervals_are_incompatible(self):
        report = verify_payload(payload("dss_enstrophy_balance_incompatible.json"))
        self.assertEqual(report["status"], "INCOMPATIBLE")

    def test_overlap_with_wide_interval_is_inconclusive(self):
        data = payload()
        data["stretching"] = "[2, 5]"
        report = verify_payload(data)
        self.assertEqual(report["status"], "COMPATIBLE_BUT_INTERVAL_TOO_WIDE")

    def test_zero_flux_budget_accepts_exact_identity(self):
        data = {
            "schema": "dss-enstrophy-balance-real-v1",
            "nu": "2",
            "enstrophy": "8",
            "dissipation": "1",
            "stretching": "4",
            "cutoff_error_upper": "0",
        }
        report = verify_payload(data)
        self.assertEqual(report["status"], "CERTIFIED_WITHIN_FLUX_BUDGET")
        self.assertEqual(report["residual"], "[0, 0]")

    def test_interval_scalar_multiplication_is_exact_and_outward(self):
        data = {
            "schema": "dss-enstrophy-balance-real-v1",
            "nu": "2",
            "enstrophy": "[4, 8]",
            "dissipation": "[1, 3]",
            "stretching": "[4, 8]",
            "cutoff_error_upper": "0",
        }
        report = verify_payload(data)
        self.assertEqual(report["required_stretching"], "[3, 8]")

    def test_enstrophy_must_be_nonnegative(self):
        data = payload()
        data["enstrophy"] = "[-1, 2]"
        with self.assertRaisesRegex(CheckFailure, "enstrophy.*nonnegative"):
            verify_payload(data)

    def test_dissipation_must_be_nonnegative(self):
        data = payload()
        data["dissipation"] = "[-1, 2]"
        with self.assertRaisesRegex(CheckFailure, "dissipation.*nonnegative"):
            verify_payload(data)

    def test_viscosity_must_be_positive(self):
        data = payload()
        data["nu"] = "0"
        with self.assertRaisesRegex(CheckFailure, "nu.*positive"):
            verify_payload(data)

    def test_flux_budget_must_be_nonnegative(self):
        data = payload()
        data["cutoff_error_upper"] = "-1"
        with self.assertRaisesRegex(CheckFailure, "cutoff_error_upper.*nonnegative"):
            verify_payload(data)

    def test_float_inputs_are_rejected(self):
        data = payload()
        data["nu"] = 1.0
        with self.assertRaisesRegex(CheckFailure, "exact rational"):
            verify_payload(data)

    def test_unknown_schema_is_rejected(self):
        data = payload()
        data["schema"] = "other"
        with self.assertRaises(CheckFailure):
            verify_payload(data)

    def test_malformed_interval_is_rejected(self):
        data = payload()
        data["stretching"] = "not-an-interval"
        with self.assertRaises(CheckFailure):
            verify_payload(data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
