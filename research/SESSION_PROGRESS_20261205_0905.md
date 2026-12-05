# Session continuation — Navier–Stokes research

**Updated:** 2026-12-05 09:05 UTC  
**Parent session:** SESSION_PROGRESS_20261205_0818-0855.md  
**Primary target:** finite-time blow-up for unforced 3D incompressible Navier–Stokes.

## Additional merged work

- **PR #151 — independent verifier audit update.** Confirmed that the Alpöge–Buckmaster verifier revision 6a7d031 fixed the interval constructor collapse bug and added non-point operation tests. Remaining concerns are binary64 conversion in interval equality, Python min/max endpoint ordering in multiplication, incomplete coverage of proof-critical fields, and the absence of the actual certificate bytes. A Decimal-to-binary64 collision regression passed.
- **PR #159 — exact derivative of the normalized strain envelope.** Derived
  \[
  \partial_Q\alpha(c,Q)=
  \frac{48c(2Q-3c^2)^2}
  {Q^2(D-3c)(D+9c)^2}
  =\frac{c(D-9c)^2}{12Q^2(D-3c)},
  \quad D=\sqrt{9c^2+48Q}.
  \]
  This is strictly positive for \(c>0\), \(Q>3c^2/2\), and supports safeguarded interval-Newton refinement of the minimum-gradient-cap root. Finite-difference regression tests passed.

- **PR #163 — exact-rational interval root bracket.** Added dyadic square-root enclosures using integer arithmetic and Fraction-based outward evaluation, certifying the scalar minimum-cap root without binary64 or Arb/FLINT.

**Total:** twelve PRs merged during this session (#65, #70, #84, #94, #114, #125, #134, #140, #151, #159, #162, #163).

## Verification sweep

The merged mainline regression sweep passed for:
- original Sobolev strain-moment closure;
- exact shifted strain-excess envelope and matrix sharpness;
- gradient-cap Sobolev refinement;
- stable closed-form envelope;
- inverse gradient-cap obstruction;
- near-critical inverse asymptotic;
- interval equality collision demonstration;
- exact derivative and finite-difference consistency.

No high-cost simulation was started. Python regression tests were small and did not approach CPU saturation; no Zig conversion was justified.

## Moana/Kukulu deployment status

No worker dispatch or Moana sync was claimed successful. The shared tracker data root documented by the operations contract is absent on the inspected X48 and two online x24 machines; worker services are inactive. Only two online instances are confirmed to be m8gd.24xlarge; the third candidate is r8gd.16xlarge, and the fourth x24 is not identified online.

The v91 role-registry snapshot had an import-coverage inconsistency: observation-only roles were not included in the partition check and their readback path was not consistently held from compute dispatch. A separate v92 role-pinning update was observed in progress on another worktree. Do not modify that active worktree or assume its tests pass; validate the exact committed v92 revision before any deployment. The role policy remains non-interchangeable: x24-original control-plane-only, x24-01 diagnostic-only, x24-02 conditional compute candidate, x24-i8g repository-observation-only.

No signed worker snapshot, current leases, authenticated spawn/return endpoint, or mounted shared tracker was available. Do not bypass admission, transfer data over an unverified route, or run uncontrolled builds.

## Scientific status and next step

The new work sharpens necessary conditions on candidate profiles; it does not construct a singular solution. The critical missing dependency remains the actual numerical profile certificate and an independently reproducible interval-arithmetic verification. Obtain the certificate manifest and bytes, pin all toolchains, reproduce the residual and interval bounds, and reconcile every numerical hypothesis with the paper and formal theorem statements.

Keep the lower second-moment bound fixed at \(c=1/4\). The layer-cake parameter \(M\) is an auxiliary integration endpoint, not a change in moment threshold.

**Handoff:** ten merged PRs, all targeted regression checks passed, no blow-up proof, and fleet execution remains blocked by missing shared tracker/admission artifacts.
