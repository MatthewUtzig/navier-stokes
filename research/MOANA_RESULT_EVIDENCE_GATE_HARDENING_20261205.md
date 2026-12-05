# Moana result-evidence gate hardening — 2026-12-05

## Finding

The result manifest validator accepted a nonzero process exit code and permitted
proof-grade labels when the result had no tests, failed tests, or skipped tests.
The public `classify_claim` API also defaulted its validation-error argument
to `None`, so a caller could classify an unvalidated result by supplying only
a self-reported `proof_status`. Malformed non-mapping records and unhashable
status values could also raise exceptions instead of returning fail-closed
validation errors. A result could be evaluated against an invalid task manifest.

## Change

- Require a mapping for task, result, and optional policy records.
- Validate the task manifest before validating a result tied to that task.
- Reject any result whose exit code is not the integer zero.
- Require at least one test and all tests to pass for interval, Lean-kernel,
  and independent-proof evidence levels.
- Preserve failed exploratory tests on numerical-only results without
  promoting them beyond numerical-only.
- Require callers to pass the explicit validation-error list to
  `classify_claim`; invalid validation input is rejected.
- Guard malformed nested policy, proof-status, and test-status types.

## Scope boundary

These checks validate result-record integrity and prevent false promotion.
They do not verify a certificate's numerical inequalities, load an artifact,
check a Lean theorem, prove paper-to-code correspondence, authenticate an
independent reviewer, or authorize worker dispatch.

## Regression coverage

The focused suite covers nonzero exit, missing/failing/skipped proof tests,
unvalidated classification, numerical-only preservation, malformed mappings,
nested malformed policy, and unhashable status fields.

## Validation actually run

- Research Moana tests: 51 passed.
- Moana Kernel M1 tests: 41 passed.
- Total: 92 passed, 0 failed.
- `git diff --check`: passed.
- X24-A M2 worker probe: emitted `unattested_local_observation` and
  `admission_decision=not_authorized`; I/O PSI was approximately 30.35%
  some / 30.33% full, so no worker admission or dispatch is allowed.

