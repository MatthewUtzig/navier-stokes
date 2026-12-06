# Navier–Stokes session handoff — 2026-12-06

**Parent:** `research/master-prompt-progress-ledger-20261205-gpt62` at `e0013d3982d13eeea84acf703de8aa5717da91c3`.  
**Primary target retained:** unforced classical 3D Navier–Stokes, smooth divergence-free finite-energy initial data.  
**Evidence policy:** negative results and missing hypotheses are retained; no blow-up theorem is claimed.

## 1. Changes merged to repository main

The following research PRs were merged into `MatthewUtzig/navier-stokes:main`:
- #914 — quantitative DSS nonzero-leading-tail annular strong-L3 obstruction;
- #916 — axisymmetric Type-I backward-DSS weak-L3 no-go;
- #917 — Alpöge–Buckmaster paper/Lean correspondence audit;
- #918 — certificate provenance and third-party verifier coverage audit;
- #919 — Appendix B.1 cross-plane join regularity discrepancy;
- #922 — Appendix B.20 axisymmetric D-term interface test;
- #925 — third-party Lean rebuild/comparator/axiom evidence.

The `research/README.md` index was updated and checked to contain all six research audit sections.

## 2. Mathematical results and scope

### DSS leading-tail strong-L3 obstruction

If a profile has
[
\|a(s,\cdot)\|_{L^3(S^2)}\ge a_0>0,
\qquad
\|rW(s,r\cdot)-a(s,\cdot)\|_{L^3(S^2)}\le a_0/2
]
uniformly for large r on a positive-measure set of phases, then every dyadic annulus contributes more than (a_0^3/12) to (int |W|^3). Therefore the profile is not in strong (L^3) at those phases and the ESS strong-(L^3) endpoint route is unavailable. This does not show the Alpöge–Buckmaster profile has a nonzero leading coefficient.

### Axisymmetric Type-I weak-L3 no-go

For an axisymmetric classical solution with backward DSS profile and uniform (|W(s,y)|\le C/(1+|y|)), exact critical scaling gives a uniform (L^\infty_tL^{3,\infty}_x) bound. Nonzero periodic recurrence forces (|u(t_n)|_\infty\to\infty). This contradicts the Ożański–Palasek quantitative axisymmetric weak-L3 regularity theorem. The no-go applies only to the stated classical axisymmetric Type-I DSS class; it does not apply to general non-axisymmetric flows or all Type-II scenarios.

### Alpöge–Buckmaster proof-chain audit

The authors' source snapshot includes a 79-page paper and Lean package but not the numerical certificate or external Arb/FLINT verifier. The paper/Lean correspondence audit separates:
- formal Theorem 1.1 nonexistence statements from the paper's additional blow-up-rate/profile-convergence conclusions;
- weak-profile existence from the paper's Proposition 7.11 smoothness bridge;
- certificate definitions and Appendix B formal-only obligations.

A later independent reviewer report on the authors' PR #4 records a 10,987-job Lean build, six successful comparator checks, standard axioms only for the 27 theorem declarations, and no opaque declarations in `Breakdown.*`. That report explicitly excludes the numerical Appendix B certificate. This upgrades Lean-side evidence but does not verify the certificate.

### Appendix B interface discrepancies

- Authors' issue #2 reports a B.20 counterexample for piecewise weights with an unjoined (|y_3|) kink. Lean's `IsJoinedScalar` / `plane_joins` definitions require cross-plane joins not stated explicitly in the paper's piecewise-weight description.
- Authors' issue #3 isolates a D-term kink with an axisymmetric test. The exact normal derivative jump is (1/(2r)), creating an interface surface term. The issue's full (O(\varepsilon)) versus (O(\varepsilon^2)) estimate has not been independently replayed.
- These are paper/Lean specification gaps for the unjoined piecewise class, not demonstrations that the actual certificate violates the stronger Lean hypotheses.

### Third-party verifier audit

The public prototype verifier has documented uncovered Appendix B fields, a presence-only B3 tree check, and an input-trusted `V_invertible` flag. Current source also uses float conversion in `Iv.__eq__`, which can collapse distinct high-precision values. The authors' 64-hex certificate fingerprint lacks an author-specified hash algorithm, canonical serialization, and complete file manifest in the inspected primary sources. No real certificate replay is possible until the data and verifier contract are released.

## 3. Verification performed in this session

Local exact-arithmetic checkers passed:
- DSS dyadic annular (L^3) lower-bound coefficient and accumulation;
- exact weak-(L^3) scaling exponent and rational DSS time sequence;
- binary64 equality/underflow collision witness;
- exact (|z|) interface derivative jump;
- exact D-term derivative jump (1/(2r)).

The staged Moana task-manifest validator suite passed 37 tests. No full Lean rebuild, python-flint run, certificate replay, or full B.20 counterexample reproduction was performed.

## 4. Moana / fleet status

- X48 and three X24-labelled devices were online; the fourth pinned X24 role was not available.
- Canonical signed worker crosswalk and private-route receipts were not verified; observed IP identities were not safely assignable to the pinned Moana roles.
- Moana service checks returned inactive; the staged manifest and registry keep dispatch closed.
- Root disk usage snapshot: X48 95%, X24-24 96%, X24-123 100%, X24-152 94%. X24-24 also showed elevated full I/O pressure.
- The existing 60-minute guard has a completed prior run, but it recorded `NO_DISPATCH_NO_BUILD_NO_TRANSFER_NO_GIT_WRITE`, near-saturated CPU samples, and inadequate home/shm free space. A later guard run was incomplete at last inspection.
- No subagent was dispatched and no X24 transfer was attempted. No AWS inter-instance egress was initiated.
- The Moana Kernel design is a user-space modular research runtime, not an OS-kernel hot-patching mechanism. Module activation remains disabled. No Zig conversion was justified: the Python checks in this session were small exact-arithmetic regressions, not profiled CPU-bound kernels.

**Time honesty:** a fresh one-hour research/compute run was not completed in this session. It was not safe to launch one while the Moana admission and storage gates were closed.

## 5. Next priorities

1. Obtain the actual certificate bytes, author-specified hash algorithm, canonical serialization and complete file manifest.
2. Independently verify all fifteen Appendix B conditions; replace float-based equality, prove invertibility from matrix data, validate B3 tree matrices, and test every proof-critical field.
3. Check the actual certificate's cross-plane joins and tensor-index conventions.
4. Independently reproduce the issue #2 and #3 counterexamples with reviewed interval arithmetic.
5. Audit Proposition 7.11 and the weak-profile-to-smooth-profile bridge, including pressure, decay, regularity and convergence hypotheses.
6. Apply the DSS tail/pressure/enstrophy obstructions to the actual candidate profile when its certificate is released.
7. Keep the axisymmetric Type-I periodic class closed; any axisymmetric continuation must be genuinely non-periodic Type-II and satisfy the necessary weak-L3 growth condition.
8. Reopen Moana dispatch only after disk, I/O, signed identity, private routing, lease and reservation gates all pass. Promote Python hot loops to Zig only after profiling identifies a genuine bottleneck.
