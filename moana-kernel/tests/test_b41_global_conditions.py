import importlib.util
import unittest
from pathlib import Path


PACK = (
    Path(__file__).resolve().parents[1]
    / "packs"
    / "navier_stokes"
    / "b41_global_conditions"
    / "verify.py"
)
SPEC = importlib.util.spec_from_file_location("b41_global_conditions_verify", PACK)
VERIFY = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(VERIFY)


class B41GlobalConditionsTests(unittest.TestCase):
    def test_reference_example_passes_with_exact_budget(self):
        report = VERIFY.verify_certificate(VERIFY.example_certificate())
        self.assertEqual(report["status"], "reference-only-verified")
        self.assertFalse(report["upstream_mapping_verified"])
        self.assertTrue(report["root_front_psd_verified"])
        self.assertTrue(report["global_pivot_coverage_verified"])
        self.assertTrue(report["positive_pivot_slacks_verified"])
        self.assertTrue(report["global_column_bijection_verified"])
        self.assertTrue(report["global_column_count_computed"])
        self.assertTrue(report["paper_column_count_condition_verified"])
        self.assertTrue(report["rank_based_dimension_condition_verified"])
        self.assertEqual(report["global_realified_column_count"], 3)
        self.assertEqual(report["global_column_rank"], 3)
        self.assertEqual(report["free_variable_count"], 3)
        self.assertEqual(report["column_budget_margin"], 0)
        self.assertEqual(report["paper_column_count_margin"], 0)
        self.assertEqual(report["dimension_bound_method"], "paper-column-count")

    def test_complex_column_real_and_imaginary_parts_are_distinct(self):
        report = VERIFY.verify_certificate(VERIFY.example_certificate())
        counts = {item["node_id"]: item["realified_y_columns"]
                  for item in report["per_node_realified_column_counts"]}
        self.assertEqual(counts, {"root": 1, "child": 2})

    def test_missing_global_pivot_is_rejected(self):
        cert = VERIFY.example_certificate()
        child = cert["nodes"][1]
        child["pivots"].remove("b2")
        del child["pivot_slack"]["b2"]
        with self.assertRaisesRegex(VERIFY.CertificateError, "never pivoted"):
            VERIFY.verify_certificate(cert)

    def test_nonpositive_pivot_slack_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["nodes"][1]["pivot_slack"]["a1"] = "0"
        with self.assertRaisesRegex(VERIFY.CertificateError, "nonpositive"):
            VERIFY.verify_certificate(cert)

    def test_global_column_table_must_include_imaginary_part(self):
        cert = VERIFY.example_certificate()
        cert["global_columns"] = [
            col for col in cert["global_columns"]
            if not (col["node_id"] == "child" and col["component"] == "imag")
        ]
        with self.assertRaisesRegex(VERIFY.CertificateError, "bijection failed"):
            VERIFY.verify_certificate(cert)

    def test_equal_vector_values_are_counted_but_rank_does_not_increase(self):
        cert = VERIFY.example_certificate()
        vector = ["1", "0", "0", "0", "0"]
        cert["nodes"][0]["y_columns"].append({"id": "r1", "vector": vector})
        cert["global_columns"].append({
            "id": "root:r1:real",
            "node_id": "root",
            "local_id": "r1",
            "component": "real",
            "vector": vector,
        })
        report = VERIFY.verify_certificate(cert)
        self.assertEqual(report["global_realified_column_count"], 4)
        self.assertEqual(report["global_column_rank"], 3)
        self.assertFalse(report["paper_column_count_condition_verified"])
        self.assertTrue(report["rank_based_dimension_condition_verified"])
        self.assertEqual(report["dimension_bound_method"], "exact-rational-rank-generalization")
        self.assertEqual(report["column_budget_margin"], 0)
        self.assertEqual(report["paper_column_count_margin"], -1)

    def test_nonidentical_linear_combination_does_not_increase_rank(self):
        cert = VERIFY.example_certificate()
        vector = ["1", "1", "0", "0", "0"]
        cert["nodes"][0]["y_columns"].append({"id": "r1", "vector": vector})
        cert["global_columns"].append({
            "id": "root:r1:real",
            "node_id": "root",
            "local_id": "r1",
            "component": "real",
            "vector": vector,
        })
        report = VERIFY.verify_certificate(cert)
        self.assertEqual(report["global_realified_column_count"], 4)
        self.assertEqual(report["global_column_rank"], 3)
        self.assertEqual(report["dimension_bound_method"], "exact-rational-rank-generalization")

    def test_independent_extra_column_exceeds_rank_budget(self):
        cert = VERIFY.example_certificate()
        vector = ["0", "0", "0", "1", "0"]
        cert["nodes"][0]["y_columns"].append({"id": "r1", "vector": vector})
        cert["global_columns"].append({
            "id": "root:r1:real",
            "node_id": "root",
            "local_id": "r1",
            "component": "real",
            "vector": vector,
        })
        with self.assertRaisesRegex(VERIFY.CertificateError, "rank condition fails"):
            VERIFY.verify_certificate(cert)

    def test_root_front_requires_exact_gram_witness(self):
        cert = VERIFY.example_certificate()
        cert["root_front"]["matrix"][0][0] = "1"
        with self.assertRaisesRegex(VERIFY.CertificateError, "Gram witness mismatch"):
            VERIFY.verify_certificate(cert)

    def test_unknown_pivot_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["nodes"][0]["pivots"].append("not-a-variable")
        cert["nodes"][0]["pivot_slack"]["not-a-variable"] = "1"
        with self.assertRaisesRegex(VERIFY.CertificateError, "unknown variables"):
            VERIFY.verify_certificate(cert)

    def test_noncanonical_rational_is_rejected(self):
        cert = VERIFY.example_certificate()
        cert["nodes"][0]["pivot_slack"]["a0"] = "2/4"
        with self.assertRaisesRegex(VERIFY.CertificateError, "not canonical"):
            VERIFY.verify_certificate(cert)

    def test_global_column_vector_must_match_local_y_column(self):
        cert = VERIFY.example_certificate()
        cert["global_columns"][0]["vector"][0] = "2"
        with self.assertRaisesRegex(VERIFY.CertificateError, "disagrees"):
            VERIFY.verify_certificate(cert)

    def test_malformed_root_gram_rows_are_rejected(self):
        cert = VERIFY.example_certificate()
        cert["root_front"]["gram_factor"][0] = "not-a-row"
        with self.assertRaisesRegex(VERIFY.CertificateError, "rectangular"):
            VERIFY.verify_certificate(cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
