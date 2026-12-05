# External Arb verifier interval-semantics audit

**Date:** 2026-12-05  
**Scope:** static audit of the public `JCMax1A1/ns-cert-verifier` main branch and its open pull request #1.  
**Scientific status:** this is an audit of a third-party certificate checker, not a refutation of the Alpöge–Buckmaster theorem.

## 1. Main-branch finding

The inspected verifier main branch implemented `Iv.__eq__` by converting both Arb endpoints to Python `float` before comparing them (source: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py, around lines 772–778). The B4 signs/weights check uses interval equality for the `w == w_star` obligation and a `!= 0` check for each `d_j`. The test suite's mutation-coverage map explicitly lists `d_j` as known-uncovered (https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verify_certificate.py, around lines 863–875).

Binary64 conversion is not a valid proof predicate for high-precision interval endpoints:

- Distinct exact points such as 1 and 1.0000000000000001 both round to the same binary64 value.
- For the closed interval I=[-1e-300, 1e-300], zero belongs to I, but neither endpoint converts to 0. A wrapper whose equality test compares only the two converted endpoints can therefore report I != 0, even though I is not separated from zero.

A reduced standard-library reproduction of the exact comparison pattern confirmed both behaviors. This reproduction does not use python-flint; it isolates the lossy float conversion itself.

The old multiplication implementation also selected the minimum and maximum of Arb endpoint products using Python `min`/`max`. Overlapping Arb balls are not totally ordered, so this is not a sound substitute for an outward-rounded interval hull.

## 2. User's upstream verifier PR

MatthewUtzig has already opened the targeted fix:

https://github.com/JCMax1A1/ns-cert-verifier/pull/1

The PR changes the contract in the right direction:

- `Iv.__eq__` is true only when exact point equality is established.
- `Iv.__ne__` is the logical complement of equality; it does not claim disjointness.
- `Iv.provably_disjoint` is the explicit proof predicate for separation/nonzero.
- Multiplication uses an Arb outward-rounded hull over all four endpoint products.
- Binary-float and boolean proof inputs are rejected.
- Regression tests cover high-precision point distinctions, overlapping intervals, nonzero/separation, and multiplication hulls.
- CI pins python-flint 0.9.0.

At the time of this audit, PR #1 was OPEN and MERGEABLE, with no completed check results. GitHub Actions runs were marked `action_required`; this is pending workflow approval, not a passing test result. The X48 host does not have python-flint installed, so its Arb integration tests were not run locally.

## 3. Remaining verifier gaps

The PR itself correctly describes the verifier as partial. Even after interval semantics are fixed, the checker still needs:

1. The actual certificate bytes, exact serialization convention, and published SHA-256 match.
2. A complete loaded/enforced schema, including nested types and unknown/missing-field rejection.
3. Numerical verification of all matrix dimensions, entries, symmetry, positivity, and tree aggregation inequalities; current presence-only checks are insufficient.
4. A computed interval determinant or singular-value lower bound for invertibility rather than trusting the input `V_invertible` assertion.
5. Complete verification of symmetry actions, all B3 cells, residual/decay/closure/contraction/multiplier/adjoint conditions, and all Appendix B hypotheses.
6. A field-by-field mapping from each verifier predicate to the manuscript equation and Lean declaration.

The verifier repository's own scope document records these gaps: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/VERIFIER_SCOPE.md.

## 4. Research consequence

Do not treat a PASS from the old main-branch checker as proof of the B4 signs/weights obligations. The interval-semantics PR should be reviewed and its pinned Arb CI run completed before relying on this independent verifier.

Even after that PR merges, the missing certificate and the remaining mathematical checks prevent a conclusion about the unforced blow-up claim. This audit neither proves nor disproves the Alpöge–Buckmaster construction.
