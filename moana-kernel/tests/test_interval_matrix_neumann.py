#!/usr/bin/env python3
import importlib.util
import sys
import unittest
from pathlib import Path

PACK = (
    Path(__file__).resolve().parents[1]
    / "packs" / "navier_stokes" / "interval_matrix_neumann"
)
SPEC = importlib.util.spec_from_file_location("moana_interval_matrix_neumann", PACK / "verify.py")
assert SPEC is not None and SPEC.loader is not None
VERIFIER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VERIFIER
SPEC.loader.exec_module(VERIFIER)


class IntervalMatrixNeumannTests(unittest.TestCase):
    def test_synthetic_box_has_exact_neumann_and_inverse_bounds(self):
        report = VERIFIER.verify_certificate(VERIFIER.example_certificate())
        self.assertEqual(report["status"], "example-only-invertible")
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "1/200")
        self.assertEqual(report["contraction_margin_lower"], "199/200")
        self.assertEqual(report["approx_inverse_norm_inf"], "3")
        self.assertEqual(report["inverse_norm_inf_upper"], "600/199")
        self.assertFalse(report["input_bounds_independently_validated"])
        self.assertFalse(report["evidence_hashes_rehashed"])

    def test_exact_point_matrix_has_zero_residual(self):
        cert = VERIFIER.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["bound_method"] = "exact-rational"
        cert["matrix_interval"] = [
            [
                {"lower": "2", "upper": "2"},
                {"lower": "1", "upper": "1"},
            ],
            [
                {"lower": "1", "upper": "1"},
                {"lower": "1", "upper": "1"},
            ],
        ]
        report = VERIFIER.verify_certificate(cert)
        self.assertEqual(report["status"], "conditional-invertibility-certified")
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "0")
        self.assertEqual(report["inverse_norm_inf_upper"], "3")

    def test_zero_approximate_inverse_is_inconclusive(self):
        cert = VERIFIER.example_certificate()
        cert["approx_inverse"] = [["0", "0"], ["0", "0"]]
        report = VERIFIER.verify_certificate(cert)
        self.assertEqual(report["status"], "inconclusive")
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "1")
        self.assertIsNone(report["inverse_norm_inf_upper"])

    def test_boundary_q_equal_one_is_not_a_certificate(self):
        cert = VERIFIER.example_certificate()
        cert["dimension"] = 1
        cert["matrix_interval"] = [[{"lower": "0", "upper": "2"}]]
        cert["approx_inverse"] = [["1"]]
        report = VERIFIER.verify_certificate(cert)
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "1")
        self.assertEqual(report["status"], "inconclusive")

    def test_non_square_interval_matrix_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["matrix_interval"].pop()
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_non_square_approximate_inverse_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["approx_inverse"][0].pop()
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_reversed_interval_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["matrix_interval"][0][0] = {"lower": "3", "upper": "2"}
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_noncanonical_rational_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["approx_inverse"][0][0] = "2/4"
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_unknown_certificate_key_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["trusted"] = True
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_boolean_dimension_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["dimension"] = True
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_invalid_evidence_hash_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["evidence"]["matrix_enclosure_sha256"] = "not-a-hash"
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_non_example_cannot_claim_synthetic_method(self):
        cert = VERIFIER.example_certificate()
        cert["example_only"] = False
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_arb_method_requires_positive_precision(self):
        cert = VERIFIER.example_certificate()
        cert["example_only"] = False
        cert["evidence"]["bound_method"] = "arb-interval"
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_duplicate_json_keys_are_rejected(self):
        with self.assertRaises(ValueError):
            VERIFIER.parse_certificate_bytes(b'{"schema_version":"a","schema_version":"b"}')

    def test_nonstandard_nan_json_token_is_rejected(self):
        with self.assertRaises(ValueError):
            VERIFIER.parse_certificate_bytes(b'{"value":NaN}')

    def test_oversized_input_is_rejected(self):
        with self.assertRaises(ValueError):
            VERIFIER.parse_certificate_bytes(b" " * (VERIFIER.MAX_INPUT_BYTES + 1))

    def test_unhashable_bound_method_is_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["evidence"]["bound_method"] = []
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_dimension_limit_is_enforced(self):
        cert = VERIFIER.example_certificate()
        cert["dimension"] = VERIFIER.MAX_DIMENSION + 1
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_rational_string_length_limit_is_enforced(self):
        cert = VERIFIER.example_certificate()
        cert["approx_inverse"][0][0] = "1" * (VERIFIER.MAX_RATIONAL_CHARS + 1)
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
