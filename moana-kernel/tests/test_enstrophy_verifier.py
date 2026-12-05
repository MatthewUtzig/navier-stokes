import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "packs" / "navier_stokes" / "finite_window_enstrophy"
sys.path.insert(0, str(PACK))

from verify import (  # noqa: E402
    example_certificate,
    fourth_root_lower,
    machin_pi_lower,
    verify_certificate,
)


class EnstrophyVerifierTests(unittest.TestCase):
    def test_synthetic_budget_and_rational_lower_bound(self):
        report = verify_certificate(example_certificate())
        self.assertEqual(report["status"], "example-only-budget-satisfied")
        self.assertEqual(report["eta_upper"], "3/32")
        lower = F(report["rms_gradient_lower_bound_rational"])
        self.assertGreater(lower, F(20))
        self.assertLess(lower, F(21))
        self.assertFalse(report["input_bounds_independently_validated"])
        self.assertFalse(report["source_hashes_rehashed"])

    def test_exact_quarter_threshold_gives_no_positive_bound(self):
        cert = example_certificate()
        cert["bounds"] = {
            "A_lower": "1",
            "C_upper": "1/4",
            "endpoint_gap_upper": "0",
        }
        report = verify_certificate(cert)
        self.assertEqual(report["eta_upper"], "1/4")
        self.assertEqual(report["status"], "example-only-budget-not-satisfied")
        self.assertIsNone(report["rms_gradient_lower_bound_rational"])

    def test_interval_claim_is_still_conditional(self):
        cert = example_certificate()
        cert["example_only"] = False
        cert["evidence"]["bound_method"] = "arb-interval"
        report = verify_certificate(cert)
        self.assertEqual(report["status"], "budget-satisfied")
        self.assertFalse(report["input_bounds_independently_validated"])
        self.assertFalse(report["source_hashes_rehashed"])

    def test_non_example_cannot_use_synthetic_method(self):
        cert = example_certificate()
        cert["example_only"] = False
        with self.assertRaises(ValueError):
            verify_certificate(cert)

    def test_endpoint_defect_is_charged(self):
        cert = example_certificate()
        cert["bounds"] = {
            "A_lower": "1",
            "C_upper": "0",
            "endpoint_gap_upper": "1/2",
        }
        self.assertEqual(verify_certificate(cert)["eta_upper"], "1/4")

    def test_zero_area_is_rejected(self):
        cert = example_certificate()
        cert["bounds"]["A_lower"] = "0"
        with self.assertRaises(ValueError):
            verify_certificate(cert)

    def test_noncanonical_rational_is_rejected(self):
        cert = example_certificate()
        cert["viscosity"] = "2/4"
        with self.assertRaises(ValueError):
            verify_certificate(cert)

    def test_machin_pi_lower_enclosure(self):
        lower = machin_pi_lower()
        self.assertGreater(lower, F("3.1415926535"))
        self.assertLess(lower, F("3.141592654"))

    def test_fourth_root_is_outward_safe(self):
        value = F(16, 81)
        lower = fourth_root_lower(value, digits=12)
        self.assertLessEqual(lower, F(2, 3))
        self.assertGreater((lower + F(1, 10**12))**4, value)


if __name__ == "__main__":
    unittest.main()
