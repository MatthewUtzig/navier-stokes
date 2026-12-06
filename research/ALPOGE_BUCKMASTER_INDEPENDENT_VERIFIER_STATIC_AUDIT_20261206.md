# Static audit of the independent Alpöge–Buckmaster certificate verifier

**Date:** 2026-12-06
**Status:** static source audit only. The certificate is not public, python-flint is not installed on the inspected X24 worker, and no full certificate run was possible. Findings below are proof blockers to resolve, not a claim that the underlying Alpöge–Buckmaster theorem is false.

## Source inspected

- Independent verifier: `JCMax1A1/ns-cert-verifier`, `verify_certificate.py` (main branch).
- Companion `schema.json` and README.
- python-flint 0.9.0 documentation for Arb ball semantics.
- Published certificate hash in the verifier README: `3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5`.

## Critical interval-arithmetic concerns

### A. Built-in min/max over partially ordered Arb balls

`Iv.__mul__` forms the four endpoint products and returns `Iv(min(c), max(c))`. The entries of `c` are Arb balls, not exact real scalars. python-flint documents that comparisons on inexact balls return True only when certainly true and return False when the ordering is indeterminate. Python's built-in `min`/`max` assume a total order; for overlapping balls both directions can compare False, causing the first item to be selected rather than the true lower/upper hull. In particular, the selected upper product need not enclose the largest possible product. This can invalidate the custom interval multiplication used in every downstream inequality.

Required repair: compute outward-rounded lower and upper endpoints for every product (for example, using Arb's directed `lower()` and `upper()` bounds) and take minima/maxima over those exact endpoint values, or eliminate the custom endpoint wrapper and use native Arb interval operations throughout. Add overlapping-ball regression tests.

### B. Binary64 equality inside a 128-bit interval verifier

`Iv.__eq__` compares `float(self.lo)` and `float(o.lo)`, and similarly for the upper endpoints. This discards arbitrary precision and interval-radius information before equality is decided. The method is used by `b4_signs_weights` for the condition `w == w_star`. Distinct high-precision values can collapse to the same binary64 value, and a midpoint conversion cannot establish equality of represented intervals.

Required repair: specify the mathematical equality obligation. If exact endpoint equality is required, compare exact endpoint representations without converting to Python float and reject non-exact endpoints unless the theorem allows them. If interval overlap or inclusion is intended, use the corresponding rigorous Arb predicate explicitly; overlap is not equality.

## Completeness gaps in the eight named checks

The functions named as Appendix B checks are not all complete numerical verifications in the inspected source:

- `b1_symmetry` checks that two generator type strings occur; it does not verify their matrices, group relations, or action on the profile.
- `b1_field_form` checks that seven field names are present; it does not verify the stated field identities.
- `b2_multiplier` checks positivity of `M` and an optional `multiplier_min`; it does not recompute the multiplier or the required relation.
- `b3_cell_bounds` checks only that supplied `lower`, `value`, and `upper` entries are ordered. It does not recompute the cell values or verify coverage/partition and all certificate inequalities.
- `b3_tree_condition` checks only that every tree node has an `N_matrix` key; it does not check matrix values or the required tree inequalities.
- `b4_signs_weights` accepts `V_invertible` as a Boolean assertion from the input rather than verifying invertibility from the matrix. It also accepts empty `S` and does not establish the full expected index coverage.

These may be intended as scaffolding or partial probes, but they cannot be treated as a complete independent verification of the corresponding Appendix B groups without the missing computations and structural checks.

## Schema/implementation mismatch

`schema.json` is not invoked by `verify_certificate.py`. The `--structural` path only checks a separate `REQUIRED_KEYS` list. The JSON schema's required fields do not include several keys read by the full verifier (`kappa`, `Gamma`, `fields`, `M`, `tree`, the norm constants, adjoint fields, and sign/weight data). Thus a structural PASS is not a validation of the schema needed by the full checks.

Required repair: load and validate against the versioned schema, define one authoritative certificate model, and require every field consumed by each proof obligation with exact types, bounds, dimensions, and coverage.

## Reproducible semantic probes

The accompanying test uses exact Python fractions and a minimal interval partial-order model to demonstrate (i) binary64 collapse of distinct exact values and (ii) why built-in `min`/`max` do not compute a hull when comparisons can be indeterminate. It does not import python-flint and is not a substitute for tests against the actual Arb API.

## Consequence for our research

Treat this repository as a useful independent-verifier starting point, not as a definitive PASS/FAIL oracle in its current inspected form. Before using it to accept a future certificate, repair the interval multiplication and equality semantics, complete the eight mathematical obligations, validate the schema, and run controlled counterexamples through the actual python-flint version pinned for the verifier.

None of these software findings refutes the underlying paper. They identify gaps in this separate verifier implementation. The original certificate remains unavailable, so the claimed numerical construction remains unverified here.