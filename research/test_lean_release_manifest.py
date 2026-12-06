import json
import unittest

try:
    from .check_lean_release_manifest import audit_snapshot, parse_unique_json
except ImportError:
    from check_lean_release_manifest import audit_snapshot, parse_unique_json

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]


def valid_fixture():
    manifest = {
        "challenge_module": "Challenge",
        "solution_module": "Solution",
        "theorem_names": ["Breakdown.foo"],
        "permitted_axioms": list(AXIOMS),
        "enable_nanoda": False,
    }
    files = {
        "lean/lean-toolchain": "leanprover/lean4:v4.33.1\n",
        "lean/lakefile.toml": (
            'defaultTargets = ["Challenge", "Solution"]\n'
            '[[require]]\nname = "mathlib"\n'
            'git = "https://github.com/leanprover-community/mathlib4"\n'
            f'rev = "{"a" * 40}"\n'
        ),
        "lean/README.md": "The project uses Lean v4.33.1.\n",
        "lean/Solution.lean": "theorem foo : True := by trivial\n",
        "lean/Challenge.lean": "theorem foo : True := by sorry\n",
        "lean/scripts/PrintAxioms.lean": (
            "import Solution\n#print axioms Breakdown.foo\n"
        ),
        "lean/comparator.json": json.dumps(manifest),
    }
    return files, set(files), {"foo"}, [], manifest


class LeanReleaseManifestTests(unittest.TestCase):
    def audit(self, files, paths, declarations, forbidden):
        errors, summary = audit_snapshot(
            files, paths, declarations, forbidden, "a" * 40
        )
        return errors, summary

    def test_valid_manifest_passes(self):
        files, paths, declarations, forbidden, _ = valid_fixture()
        errors, summary = self.audit(files, paths, declarations, forbidden)
        self.assertEqual(errors, [])
        self.assertEqual(summary["comparator_manifests"], 1)
        self.assertEqual(summary["comparator_theorems"], 1)
        self.assertEqual(summary["print_axioms_targets"], 1)

    def test_extra_axiom_is_rejected(self):
        files, paths, declarations, forbidden, manifest = valid_fixture()
        manifest["permitted_axioms"].append("Classical.propDecidable")
        files["lean/comparator.json"] = json.dumps(manifest)
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn(
            "permitted_axioms_not_exact_whitelist:lean/comparator.json",
            errors,
        )

    def test_nanoda_must_be_disabled(self):
        files, paths, declarations, forbidden, manifest = valid_fixture()
        manifest["enable_nanoda"] = True
        files["lean/comparator.json"] = json.dumps(manifest)
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn("nanoda_must_be_disabled:lean/comparator.json", errors)

    def test_comparator_targets_must_be_printed(self):
        files, paths, declarations, forbidden, _ = valid_fixture()
        files["lean/scripts/PrintAxioms.lean"] = "import Solution\n"
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn(
            "comparator_theorem_not_in_PrintAxioms:Breakdown.foo",
            errors,
        )

    def test_challenge_import_closure_must_declare_theorem(self):
        files, paths, declarations, forbidden, _ = valid_fixture()
        files["lean/Challenge.lean"] = "def unrelated : Nat := 0\n"
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn(
            "challenge_import_closure_theorem_missing:lean/comparator.json:Breakdown.foo",
            errors,
        )

    def test_solution_proof_declaration_must_exist(self):
        files, paths, _, forbidden, _ = valid_fixture()
        errors, _ = self.audit(files, paths, set(), forbidden)
        self.assertIn(
            "solution_proof_declaration_missing:lean/comparator.json:Breakdown.foo",
            errors,
        )

    def test_unpinned_mathlib_revision_is_rejected(self):
        files, paths, declarations, forbidden, _ = valid_fixture()
        files["lean/lakefile.toml"] = (
            'defaultTargets = ["Challenge", "Solution"]\n'
            '[[require]]\nname = "mathlib"\n'
            'git = "https://github.com/leanprover-community/mathlib4"\n'
            'rev = "main"\n'
        )
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn("mathlib_revision_not_pinned_to_full_commit", errors)

    def test_proof_admission_token_is_rejected(self):
        files, paths, declarations, _, _ = valid_fixture()
        errors, _ = self.audit(
            files, paths, declarations, ["lean/Breakdown/Foo.lean:3:sorry"]
        )
        self.assertIn(
            "proof_source_contains_forbidden_token:lean/Breakdown/Foo.lean:3:sorry",
            errors,
        )

    def test_duplicate_theorem_name_is_rejected(self):
        files, paths, declarations, forbidden, manifest = valid_fixture()
        manifest["theorem_names"] = ["Breakdown.foo", "Breakdown.foo"]
        files["lean/comparator.json"] = json.dumps(manifest)
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn("duplicate_theorem_name:lean/comparator.json", errors)

    def test_non_string_axiom_entry_is_rejected_without_crashing(self):
        files, paths, declarations, forbidden, manifest = valid_fixture()
        manifest["permitted_axioms"] = ["propext", {}, "Classical.choice"]
        files["lean/comparator.json"] = json.dumps(manifest)
        errors, _ = self.audit(files, paths, declarations, forbidden)
        self.assertIn(
            "permitted_axioms_not_exact_whitelist:lean/comparator.json",
            errors,
        )

    def test_duplicate_json_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate_json_key"):
            parse_unique_json('{"enable_nanoda": false, "enable_nanoda": true}')


if __name__ == "__main__":
    unittest.main(verbosity=2)
