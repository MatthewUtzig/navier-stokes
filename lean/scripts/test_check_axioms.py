#!/usr/bin/env python3
import unittest

from check_axioms import (
    comparator_targets,
    declared_targets,
    parse_axiom_output,
    validate_parsed,
)


class ParseAxiomOutputTests(unittest.TestCase):
    def test_parses_permitted_axioms(self):
        output = (
            "'Breakdown.foo' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n"
        )
        self.assertEqual(
            parse_axiom_output(output),
            {"Breakdown.foo": {"propext", "Classical.choice", "Quot.sound"}},
        )

    def test_parses_empty_axiom_set(self):
        output = "'Breakdown.bar' depends on axioms: []\n"
        self.assertEqual(parse_axiom_output(output), {"Breakdown.bar": set()})

    def test_parses_no_axioms_wording(self):
        output = "'Breakdown.baz' does not depend on any axioms\n"
        self.assertEqual(parse_axiom_output(output), {"Breakdown.baz": set()})

    def test_rejects_duplicate_declarations(self):
        output = (
            "'Breakdown.foo' depends on axioms: [propext]\n"
            "'Breakdown.foo' depends on axioms: [propext]\n"
        )
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_axiom_output(output)

    def test_rejects_unrecognized_axiom_line(self):
        output = "'Breakdown.foo' depends on axioms: not-a-list\n"
        with self.assertRaisesRegex(ValueError, "unrecognized"):
            parse_axiom_output(output)

    def test_rejects_empty_output(self):
        with self.assertRaisesRegex(ValueError, "no parseable"):
            parse_axiom_output("Lean build succeeded\n")

    def test_rejects_forbidden_axiom(self):
        errors = validate_parsed(
            {"Breakdown.foo": {"propext", "sorryAx"}},
            {"Breakdown.foo"},
            {"Breakdown.foo"},
        )
        self.assertTrue(any("sorryAx" in error for error in errors))

    def test_rejects_comparator_target_not_audited(self):
        errors = validate_parsed(
            {"Breakdown.foo": {"propext"}},
            {"Breakdown.foo"},
            {"Breakdown.foo", "Breakdown.bar"},
        )
        self.assertTrue(any("Breakdown.bar" in error for error in errors))

    def test_rejects_unexpected_output_declaration(self):
        errors = validate_parsed(
            {"Breakdown.foo": {"propext"}, "Breakdown.extra": set()},
            {"Breakdown.foo"},
            {"Breakdown.foo"},
        )
        self.assertTrue(any("Breakdown.extra" in error for error in errors))

    def test_repository_comparator_metadata_is_covered(self):
        expected = set(declared_targets())
        comparator, errors = comparator_targets()
        self.assertEqual(errors, [])
        self.assertTrue(comparator <= expected)


if __name__ == "__main__":
    unittest.main()
