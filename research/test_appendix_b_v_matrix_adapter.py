"""Fail-closed integration tests for the Appendix B V-matrix adapter."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from appendix_b_v_matrix_adapter import (
    prepare_companion_proof,
    verify_certificate_file,
    verify_certificate_object,
)


class VMatrixAdapterTests(unittest.TestCase):
    def test_boolean_only_is_inconclusive(self):
        result = verify_certificate_object({"d_j": ["1"], "V_invertible": True})
        self.assertEqual(result["status"], "inconclusive")
        self.assertIn("input assertion", result["reason"])

    def test_exact_identity_is_certified_without_legacy_flag(self):
        result = verify_certificate_object(
            {"d_j": ["1", "1"], "V_matrix": [["1", "0"], ["0", "1"]]}
        )
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], "0")
        self.assertEqual(result["preconditioner"], [["1", "0"], ["0", "1"]])

    def test_bracket_intervals_use_exact_rational_endpoints(self):
        result = verify_certificate_object({
            "d_j": ["1", "1"],
            "V_invertible": True,
            "V_matrix": [
                ["[1.99, 2.01]", "[0.99, 1.01]"],
                ["[0.99, 1.01]", "[1.99, 2.01]"],
            ],
        })
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], "1/50")
        self.assertEqual(result["preconditioner"][0][1], "-1/3")
        self.assertEqual(
            result["evidence"], "exact-rational interval Neumann-series bound"
        )

    def test_two_endpoint_arrays_are_supported(self):
        result = verify_certificate_object({
            "d_j": ["1"],
            "V_matrix": [[["2.0", "2.0"]]],
        })
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], "0")

    def test_box_containing_singular_matrix_is_inconclusive(self):
        result = verify_certificate_object({
            "d_j": ["1", "1"],
            "V_matrix": [["1", "0"], ["0", ["0", "2"]]],
        })
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result["q"], "1")

    def test_singular_midpoint_is_inconclusive(self):
        result = verify_certificate_object({
            "d_j": ["1", "1"],
            "V_matrix": [["1", "1"], ["1", "1"]],
        })
        self.assertEqual(result["status"], "inconclusive")
        self.assertIsNone(result["q"])

    def test_false_legacy_flag_is_not_overridden(self):
        result = verify_certificate_object({
            "d_j": ["1"],
            "V_invertible": False,
            "V_matrix": [["1"]],
        })
        self.assertEqual(result["status"], "inconclusive")

    def test_non_boolean_legacy_flag_is_invalid(self):
        result = verify_certificate_object({
            "d_j": ["1"], "V_invertible": "true", "V_matrix": [["1"]]
        })
        self.assertEqual(result["status"], "invalid")

    def test_matrix_order_must_match_d_j(self):
        result = verify_certificate_object({
            "d_j": ["1"], "V_matrix": [["1", "0"], ["0", "1"]]
        })
        self.assertEqual(result["status"], "invalid")

    def test_non_square_matrix_is_invalid(self):
        result = verify_certificate_object({
            "d_j": ["1", "1"], "V_matrix": [["1", "0"], ["1"]]
        })
        self.assertEqual(result["status"], "invalid")

    def test_float_entries_are_invalid(self):
        result = verify_certificate_object({
            "d_j": ["1"], "V_matrix": [[1.0]]
        })
        self.assertEqual(result["status"], "invalid")

    def test_malformed_bracket_interval_is_invalid(self):
        result = verify_certificate_object({
            "d_j": ["1"], "V_matrix": [["[1, 2, 3]"]]
        })
        self.assertEqual(result["status"], "invalid")

    def test_non_object_root_is_invalid(self):
        self.assertEqual(verify_certificate_object([])["status"], "invalid")

    def test_file_receipt_binds_exact_input_bytes(self):
        certificate = {
            "d_j": ["1"], "V_matrix": [["1"]], "V_invertible": True
        }
        raw = json.dumps(certificate, sort_keys=True).encode()
        with TemporaryDirectory() as directory:
            path = Path(directory) / "certificate.json"
            path.write_bytes(raw)
            result = verify_certificate_file(path)
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["certificate_sha256"], hashlib.sha256(raw).hexdigest())


    def test_companion_proof_is_bound_to_original_certificate_bytes(self):
        certificate = {"d_j": ["1", "1"]}
        matrix_input = {
            "d_j": ["1", "1"],
            "V_matrix": [
                ["[1.99, 2.01]", "[0.99, 1.01]"],
                ["[0.99, 1.01]", "[1.99, 2.01]"],
            ],
        }
        certificate_bytes = json.dumps(certificate, sort_keys=True).encode()
        with TemporaryDirectory() as directory:
            certificate_path = Path(directory) / "certificate.json"
            matrix_path = Path(directory) / "v-matrix.json"
            certificate_path.write_bytes(certificate_bytes)
            matrix_path.write_text(json.dumps(matrix_input), encoding="utf-8")
            receipt, proof_bytes = prepare_companion_proof(
                certificate_path, matrix_path
            )
            self.assertEqual(certificate_path.read_bytes(), certificate_bytes)
        self.assertEqual(receipt["status"], "certified")
        proof = json.loads(proof_bytes)
        self.assertEqual(
            proof["schema_version"], "appendix-b-v-matrix-proof.v1"
        )
        self.assertEqual(
            proof["source_certificate_sha256"],
            hashlib.sha256(certificate_bytes).hexdigest(),
        )
        self.assertEqual(proof["V_preconditioner"][0][1], "-1/3")
        self.assertEqual(proof["V_matrix"], matrix_input["V_matrix"])

    def test_companion_proof_normalizes_endpoint_arrays_for_arb(self):
        certificate = {"d_j": ["1"]}
        matrix_input = {"d_j": ["1"], "V_matrix": [[["1.99", "2.01"]]]}
        with TemporaryDirectory() as directory:
            certificate_path = Path(directory) / "certificate.json"
            matrix_path = Path(directory) / "v-matrix.json"
            certificate_path.write_text(json.dumps(certificate), encoding="utf-8")
            matrix_path.write_text(json.dumps(matrix_input), encoding="utf-8")
            receipt, proof_bytes = prepare_companion_proof(
                certificate_path, matrix_path
            )
        self.assertEqual(receipt["status"], "certified")
        proof = json.loads(proof_bytes)
        self.assertEqual(proof["V_matrix"], [["[1.99, 2.01]"]])

    def test_companion_proof_not_created_for_inconclusive_matrix(self):
        certificate = {"d_j": ["1", "1"]}
        matrix_input = {
            "d_j": ["1", "1"],
            "V_matrix": [["1", "1"], ["1", "1"]],
        }
        with TemporaryDirectory() as directory:
            certificate_path = Path(directory) / "certificate.json"
            matrix_path = Path(directory) / "v-matrix.json"
            certificate_path.write_text(json.dumps(certificate), encoding="utf-8")
            matrix_path.write_text(json.dumps(matrix_input), encoding="utf-8")
            receipt, proof_bytes = prepare_companion_proof(
                certificate_path, matrix_path
            )
        self.assertEqual(receipt["status"], "inconclusive")
        self.assertIsNone(proof_bytes)

    def test_companion_proof_rejects_mismatched_dj(self):
        certificate = {"d_j": ["1", "1"]}
        matrix_input = {"d_j": ["1"], "V_matrix": [["1"]]}
        with TemporaryDirectory() as directory:
            certificate_path = Path(directory) / "certificate.json"
            matrix_path = Path(directory) / "v-matrix.json"
            certificate_path.write_text(json.dumps(certificate), encoding="utf-8")
            matrix_path.write_text(json.dumps(matrix_input), encoding="utf-8")
            with self.assertRaises(ValueError):
                prepare_companion_proof(certificate_path, matrix_path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
