import importlib.util
import sys
import unittest
from pathlib import Path


KERNEL_ROOT = Path(__file__).resolve().parents[1]
PACK_DIR = KERNEL_ROOT / "packs" / "navier_stokes" / "finite_rotation_group_spectral_gap"
sys.path.insert(0, str(PACK_DIR))
SPEC = importlib.util.spec_from_file_location(
    "moana_symmetry_pack_verify", PACK_DIR / "verify.py"
)
VERIFY = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VERIFY
SPEC.loader.exec_module(VERIFY)


class SymmetryPackTests(unittest.TestCase):
    def test_abstract_icosahedral_gap_is_exact_and_conditional(self):
        report = VERIFY.verify_input({
            "schema_version": "moana.kernel.symmetry-input.v1",
            "group_id": "icosahedral-test",
            "group_type": "icosahedral",
            "max_degree": 8,
        })
        self.assertEqual(report["group_order"], 60)
        self.assertEqual(report["first_invariant_degree"], 6)
        self.assertEqual(report["quintic_cutoff_coefficient"], "50/21")
        self.assertFalse(report["matrix_group_exactly_validated"])
        self.assertFalse(report["profile_symmetry_verified"])

    def test_rational_c2_matrix_group_is_exactly_validated(self):
        report = VERIFY.verify_input({
            "schema_version": "moana.kernel.symmetry-input.v1",
            "group_id": "c2-test",
            "max_degree": 8,
            "matrices": [
                [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
            ],
        })
        self.assertEqual(report["group_order"], 2)
        self.assertEqual(report["first_invariant_degree"], 1)
        self.assertEqual(report["quintic_cutoff_coefficient"], "150/7")
        self.assertTrue(report["matrix_group_exactly_validated"])
        self.assertFalse(report["profile_symmetry_verified"])

    def test_improper_c2h_group_is_supported(self):
        report = VERIFY.verify_input({
            "schema_version": "moana.kernel.symmetry-input.v1",
            "group_id": "c2h-test",
            "max_degree": 6,
            "matrices": [
                [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
                [[-1, 0, 0], [0, -1, 0], [0, 0, -1]],
                [[1, 0, 0], [0, 1, 0], [0, 0, -1]],
            ],
        })
        self.assertEqual(report["group_order"], 4)
        self.assertEqual(report["first_invariant_degree"], 2)
        self.assertEqual(report["invariant_dimensions"][2], 3)
        self.assertEqual(report["quintic_cutoff_coefficient"], "170/21")

    def test_float_and_noncanonical_rational_entries_are_rejected(self):
        base = {
            "schema_version": "moana.kernel.symmetry-input.v1",
            "group_id": "bad-matrix",
            "max_degree": 4,
            "matrices": [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]],
        }
        with self.assertRaises(ValueError):
            VERIFY.verify_input({
                **base,
                "matrices": [[[1.0, 0, 0], [0, 1, 0], [0, 0, 1]]],
            })
        with self.assertRaises(ValueError):
            VERIFY.verify_input({
                **base,
                "matrices": [[["2/4", 0, 0], [0, 1, 0], [0, 0, 1]]],
            })

    def test_nonclosed_group_and_ambiguous_input_are_rejected(self):
        quarter_turn = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
        with self.assertRaises(ValueError):
            VERIFY.verify_input({
                "schema_version": "moana.kernel.symmetry-input.v1",
                "group_id": "not-a-group",
                "max_degree": 4,
                "matrices": [
                    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                    quarter_turn,
                ],
            })
        with self.assertRaises(ValueError):
            VERIFY.verify_input({
                "schema_version": "moana.kernel.symmetry-input.v1",
                "group_id": "ambiguous",
                "group_type": "octahedral",
                "matrices": [],
                "max_degree": 4,
            })
        with self.assertRaises(ValueError):
            VERIFY.verify_input({
                "schema_version": "moana.kernel.symmetry-input.v1",
                "group_id": "bad-polyhedral-order",
                "group_type": "icosahedral",
                "order": 60,
                "max_degree": 8,
            })


if __name__ == "__main__":
    unittest.main()
