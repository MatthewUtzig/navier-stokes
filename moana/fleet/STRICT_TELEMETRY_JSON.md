# Strict JSON boundary for Moana telemetry preflight

Date: 2026-12-05. Scope: file ingestion for the two existing offline fleet preflight entrypoints; not authentication or dispatch.

Python's default JSON decoder accepts duplicate object keys using last-value-wins semantics, accepts NaN and Infinity, and converts JSON decimals to binary floats, potentially collapsing two distinct claims onto the same threshold value. A signed or authenticated upstream telemetry contract must not depend on such parser ambiguity.

The file loaders now reject:
- duplicate decoded keys, including nested objects and keys expressed through Unicode escapes;
- NaN, Infinity, and -Infinity tokens;
- a decimal that cannot round-trip numerically through a finite Python float's shortest decimal representation, including overflow, nonzero underflow, and a just-over-limit decimal rounded to the limit.

Ordinary serialized finite floats and integers remain accepted. Decimal equality ignores redundant trailing zeros and exponent spelling. This is deliberately a conservative file-boundary policy; it does not claim arbitrary-precision telemetry validation or authenticate any self-reported value. The programmatic dict APIs still validate their own typed inputs and cannot recover a discarded JSON lexeme. Integer-to-float overflow in the Kernel preflight is converted to a structured rejection rather than an uncontrolled traceback. CLI malformed-input errors remain nonzero, with dispatch denied.

The two entrypoints are standalone in their current packaging, so each contains a small local parser boundary rather than adding a cross-package import dependency.

Validation on X48 scratch, with bytecode writes disabled:
- python3 -B -m unittest discover -s moana/tests -p 'test_admission*.py' (37 tests passed).
- python3 -B -m unittest discover -s moana-kernel/tests -p 'test_fleet_admission*.py' (30 tests passed).
The tests are synthetic parser and preflight fixtures. No worker was authenticated, no signed lease or scheduler was enabled, no resource cap was relaxed, and no bulk private-route transfer was attempted.
