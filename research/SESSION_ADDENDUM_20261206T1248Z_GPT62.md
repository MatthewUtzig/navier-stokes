# Navier–Stokes research session addendum — 2026-12-06 12:48 UTC

## New Moana and interval-verification changes

- PR #1024: Moana now rejects Boolean, floating-point and string output capacities rather than silently coercing them. The local Moana kernel suite passed 12/12 tests.
- PR #1025: added an optional integration test that checks real python-flint Arb lower/upper endpoint conversion through exact dyadic mantissa/exponent values when the dependency is installed. It skips cleanly otherwise.

## Current exact interval verification

The exact-rational interval suite contains 25 passing tests plus one optional python-flint integration test. The optional test was skipped on X24-24 because python-flint is not installed there. The deterministic property checks include 250 product-box samples and 400 determinant containment samples across exact and interval 3x3 matrices.

The interval determinant helper remains fail-closed: it certifies invertibility only when the determinant enclosure excludes zero. It has not been applied to the unpublished certificate matrix.

## Current merged PRs

Mathematical and verifier PRs: #1010, #1012, #1013, #1015, #1017, #1019, #1020, #1021, #1022, #1023.

Moana PRs: #1014, #1024.

Optional Arb integration test: #1025.

Session checkpoint: #1016. Certificate/interval addendum: research/SESSION_ADDENDUM_20261206T1235Z_GPT62.md.

## Verification boundary

No actual python-flint run has been performed. The independent verifier audit remains static plus dependency-free semantic probes. The certificate itself remains unavailable. All DSS-to-physical L3 conclusions remain conditional on the stated profile-tail, recurrence and exponential L6 tracking hypotheses.

Moana admission remains closed because four exact X24 identities and private VPC/no-NAT transfer evidence are not available. The true X48 coordinator remains unresponsive to remote inspection. No cross-host dispatch or subagent execution was started.