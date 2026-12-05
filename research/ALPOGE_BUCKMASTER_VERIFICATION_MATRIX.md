# Alpöge–Buckmaster claim-to-artifact verification matrix

**Audit date:** 2026-12-05
**Repository snapshot:** local worktree based on MatthewUtzig/navier-stokes `fork/main` at `16243e6`
**Scope:** unforced 3D Navier–Stokes blow-up claim; static artifact audit only.
**Conclusion class:** preprint claim with substantial formal work, but certificate-to-theorem chain not independently reproduced here.

## 1. Exact implication chain

The claim should be audited as a sequence of distinct implications, not as one monolithic Lean build:

```
Appendix B cell-system data
  --(finite-dimensional inequalities + interval certificate)-->
formal/analytic extended certificate
  --(coercivity + fixed point / perturbative argument)-->
nonzero weak periodic similarity profile
  --(regularity and decay upgrade, where needed)-->
admissible smooth similarity profile
  --(self-similar reconstruction and uniqueness/continuation argument)-->
finite-time breakdown conclusion for the original unforced PDE
```

A checked implication does not verify the preceding arrow. In particular, a Lean theorem conditional on `CellSystemCondition` does not establish that any concrete numerical data satisfy that condition.

## 2. Artifact-to-claim matrix

| Stage | Primary artifact in this checkout | What can be checked from it | What remains outstanding |
|---|---|---|---|
| PDE and theorem statement | `paper/finite-time-blow-up-navier-stokes.pdf`, `lean/Challenge.lean` | Read exact domain, forcing status, profile assumptions, and breakdown conclusion | Full independent proof audit |
| Certificate definition | `lean/ExtendedCertificateChallenge.lean`, `lean/CellLayerChallenge.lean` | Inspect the formal predicates and the exact data shape | Reconcile every field with the paper's Appendix B definitions |
| Cell-system theorem | `lean/CellLayerTheorems.lean`, comparator JSON | Check theorem declaration and its formal assumptions | Does not instantiate the assumptions with real data |
| Formal proof library | `lean/Breakdown/`, `lean/Solution.lean` | Inspect the formal proof dependencies and allowed axioms | A clean rebuild at the pinned toolchain is still required |
| Concrete certificate | Paper-referenced hash and Appendix B data | The paper states a hash and a certificate format | Certificate bytes and complete manifest are absent from this checkout |
| Interval arithmetic | Paper's Appendix B numerical verification description | Paper describes 128-bit Arb/FLINT interval verification | Executable verifier, exact version/rounding semantics, and actual run are not in this checkout |
| Final reconstruction | Theorem 1.1 and Section 7 proof | Paper claims a smooth solution up to a finite terminal time and a blow-up rate | Independently check every profile regularity, decay, matching and reconstruction hypothesis |

## 3. What the Lean package README says

The local `lean/README.md` explicitly describes the formalization as having theorem statements with proofs in `Solution.lean`, and states that the formalization's proofs do not follow the paper's proofs even though the authors assert the theorem statements have the same mathematical content after standard facts.

It also distinguishes the formal and paper-level results:
- Theorem 1.1's paper statement includes a smooth solution up to a finite time, a `(T-t)^(-1/4)` blow-up rate, and convergence to the profile. The formal breakdown conclusions are phrased as nonexistence of a global smooth bounded-energy solution (or the corresponding periodic-velocity solution).
- Theorem 7.1's paper proof upgrades a weak profile to a smooth profile using regularity theory. The formal statement `extended_certificate_orbit` concludes a weak profile; the README says the formalization does not record the paper's closeness-to-candidate and smoothness conclusion as part of that statement.
- Appendix B's formal cell-system theorem concludes breakdown from a formal `CellSystemCondition`. The README says the formalization contains no data.
- The README says the certificate's Appendix B conditions are checked by a rigorous interval computation that is not part of the formalization and is not included in this repository.

These are not necessarily defects: the authors may prove the missing bridges in the paper or in the external certificate computation. They are separate obligations that must be checked against the exact artifacts.

## 4. Minimum reproducibility package

Before upgrading the status from “claim under audit”, require all of the following:

1. **Certificate identity:** raw bytes, canonical serialization, hash algorithm, digest, complete file manifest, and immutable release/commit.
2. **Independent interval checker:** source code, exact Arb/FLINT and compiler versions, 128-bit precision settings, rounding mode, and all input/output logs.
3. **Arithmetic semantics:** proof that every operation encloses the exact real result; no conversion of proof-critical interval endpoints to binary floating point; explicit handling of indeterminate comparisons, NaN, infinities and malformed intervals.
4. **Coverage map:** every Appendix B inequality and structural predicate mapped to the certificate fields and the actual checker routine that evaluates it.
5. **Negative tests:** perturb each certificate condition independently and show that the verifier rejects it for the intended reason.
6. **Lean reproducibility:** pinned Lean toolchain and Mathlib revision; clean dependency resolution; clean full build; comparator checks; explicit axiom audit; record any admitted declarations and imported assumptions.
7. **Three-way theorem reconciliation:** paper statement ↔ Lean statement ↔ certificate/verifier condition, including constants, domains, derivative orders, symmetry actions, decay, pressure and interface joins.
8. **Independent profile check:** reconstruct the similarity PDE, pressure, divergence constraint, profile regularity, decay and nonvanishing from the actual certified data.
9. **Independent reconstruction check:** verify the passage from the profile to smooth initial data and the finite-time breakdown statement in both `R^3` and the periodic setting.

## 5. Immediate mathematical audit questions

These are the highest-value open questions, in order:

- Does the concrete cell certificate satisfy every condition of the *patched* Appendix B statement, including the precise multiplier, cell, tree and symmetry constraints?
- Are the interval enclosures stable under an independent implementation with different code and independently checked serialization?
- Does the certificate establish a nonzero profile with all decay and pressure bounds required by the profile theorem, not merely a weak distributional solution?
- Does the regularity upgrade apply globally on the unbounded spatial domain with the exact decay class supplied by the certificate?
- Does the reconstruction retain the unforced equation, the asserted domain and the claimed initial-data class without an unverified limiting step?

## 6. Scope and status discipline

This matrix does not refute the construction. It identifies which links are established by source-level formal statements and which require external numerical artifacts or independent analytic verification. Do not describe a missing artifact as a failed inequality, and do not describe a conditional Lean theorem as a concrete certificate verification.

**Next decisive milestone:** obtain the certificate and interval-verifier package, then independently replay the complete Appendix B check from raw inputs. Without those artifacts, additional local theorem builds cannot settle the central certificate question.
