#!/usr/bin/env python3
import importlib.util
import sys
import unittest
from fractions import Fraction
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
        self.assertEqual(report["right_residual_norm_inf_upper"], "1/200")
        self.assertEqual(report["left_residual_norm_inf_upper"], "3/500")
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "1/200")
        self.assertEqual(report["selected_orientation"], "right")
        self.assertEqual(report["selected_norm_kind"], "unweighted-infinity")
        self.assertEqual(report["weight_vector"], ["1", "1"])
        self.assertEqual(report["weight_condition_ratio"], "1")
        self.assertFalse(report["weights_supplied"])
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
        self.assertEqual(report["right_residual_norm_inf_upper"], "0")
        self.assertEqual(report["left_residual_norm_inf_upper"], "0")
        self.assertEqual(report["selected_orientation"], "right")
        self.assertEqual(report["inverse_norm_inf_upper"], "3")

    def test_zero_approximate_inverse_is_inconclusive(self):
        cert = VERIFIER.example_certificate()
        cert["approx_inverse"] = [["0", "0"], ["0", "0"]]
        report = VERIFIER.verify_certificate(cert)
        self.assertEqual(report["status"], "inconclusive")
        self.assertEqual(report["neumann_residual_norm_inf_upper"], "1")
        self.assertEqual(report["right_residual_norm_inf_upper"], "1")
        self.assertEqual(report["left_residual_norm_inf_upper"], "1")
        self.assertEqual(report["selected_orientation"], "none")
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

    def test_closed_interval_zero_semantics(self):
        cases = [
            (VERIFIER.Interval(Fraction(-1), Fraction(1)), True, False),
            (VERIFIER.Interval(Fraction(0), Fraction(1)), True, False),
            (VERIFIER.Interval(Fraction(-1), Fraction(0)), True, False),
            (VERIFIER.Interval(Fraction(0), Fraction(0)), True, False),
            (VERIFIER.Interval(Fraction(1), Fraction(2)), False, True),
            (VERIFIER.Interval(Fraction(-2), Fraction(-1)), False, True),
        ]
        for interval, contains, excludes in cases:
            self.assertEqual(interval.contains_zero(), contains)
            self.assertEqual(interval.excludes_zero(), excludes)

    def test_exact_rational_equality_requires_singletons(self):
        value = Fraction(39, 50)
        point = VERIFIER.Interval(value)
        same_point = VERIFIER.Interval(value)
        widened = VERIFIER.Interval(value, value + Fraction(1, 10**30))
        self.assertTrue(point.is_exactly(value))
        self.assertTrue(point.equals_exact_singleton(same_point))
        self.assertFalse(widened.is_exactly(value))
        self.assertFalse(widened.equals_exact_singleton(widened))

    def test_binary64_collision_is_not_exact_interval_equality(self):
        left = VERIFIER.Interval(Fraction(1))
        right = VERIFIER.Interval(Fraction(2**60 + 1, 2**60))
        self.assertEqual(float(left.lo), float(right.lo))
        self.assertNotEqual(left.lo, right.lo)
        self.assertFalse(left.equals_exact_singleton(right))
        self.assertTrue(left.definitely_disjoint(right))

    def test_interval_objects_do_not_overload_value_equality(self):
        self.assertIs(VERIFIER.Interval.__eq__, object.__eq__)
        self.assertIs(VERIFIER.Interval.__ne__, object.__ne__)

    def test_interval_ordering_fails_closed_on_overlap_and_touch(self):
        left = VERIFIER.Interval(Fraction(0), Fraction(1))
        touching = VERIFIER.Interval(Fraction(1), Fraction(2))
        separated = VERIFIER.Interval(Fraction(2), Fraction(3))
        self.assertFalse(left.definitely_less_than(touching))
        self.assertFalse(left.definitely_disjoint(touching))
        self.assertTrue(left.definitely_leq(touching))
        self.assertTrue(left.definitely_less_than(separated))
        self.assertTrue(left.definitely_disjoint(separated))
        self.assertTrue(left.definitely_leq(separated))
        self.assertFalse(separated.definitely_less_than(touching))

    def test_exact_interval_product_handles_signs(self):
        a = VERIFIER.Interval(Fraction(-1), Fraction(2))
        b = VERIFIER.Interval(Fraction(3), Fraction(4))
        self.assertEqual(a.multiply(b).lo, Fraction(-4))
        self.assertEqual(a.multiply(b).hi, Fraction(8))
        c = VERIFIER.Interval(Fraction(-2), Fraction(-1))
        d = VERIFIER.Interval(Fraction(-3), Fraction(4))
        product = c.multiply(d)
        self.assertEqual(product.lo, Fraction(-8))
        self.assertEqual(product.hi, Fraction(6))


    def test_supplied_positive_weights_are_used(self):
        cert = VERIFIER.example_certificate()
        cert["weights"] = ["1", "2"]
        report = VERIFIER.verify_certificate(cert)
        self.assertTrue(report["weights_supplied"])
        self.assertEqual(report["weight_vector"], ["1", "2"])
        self.assertEqual(report["weight_condition_ratio"], "2")
        self.assertEqual(report["right_weighted_residual_norm_inf_upper"], "1/125")
        self.assertEqual(report["left_weighted_residual_norm_inf_upper"], "3/500")

    def test_wrong_length_weights_are_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["weights"] = ["1"]
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)

    def test_nonpositive_weights_are_rejected(self):
        cert = VERIFIER.example_certificate()
        cert["weights"] = ["1", "0"]
        with self.assertRaises(ValueError):
            VERIFIER.verify_certificate(cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
