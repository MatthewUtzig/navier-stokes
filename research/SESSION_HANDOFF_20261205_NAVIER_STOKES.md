# Session handoff — Navier–Stokes DSS obstruction research

**Date:** 2026-12-05  
**Math branch:** `research/explicit-sobolev-strain-profile-audit-20261205`  
**Math PR:** #69 — `Strengthen DSS profile strain amplitude obstruction`  
**Fleet note branch:** `research/moana-pinned-fleet-reconciliation-20261205`  
**Fleet PR:** #70 — `Document pinned Moana fleet roles and admission gates`

## Mathematical results added

1. Corrected the gradient-enstrophy nonlinear matrix contraction to
   `N = <A^T, A^T A>_F = tr(A^T A^2)`.
2. Combined the Betchov identity, sharp trace-free strain cubic inequality,
   and Aubin–Talenti Sobolev constant to obtain the conditional necessary
   DSS peak-amplitude bound
   `max_s ||grad W||_2 >= 3 sqrt(6) pi nu^(3/4)`.
   This sharpens the earlier direct interpolation bound by a factor
   `3 sqrt(3)`.
3. Derived the peak principal-strain floor
   `sup_y lambda_max(S(s_*,y)) >= 3/8 + (3/2) nu (Y_*/X_*)^2 > 3/8`.
4. Derived a cap-dependent amplitude envelope, strain-superlevel mass
   lower bound above `lambda_max=3/8`, and a lower bound on the
   strain-energy fraction in the biaxial-extension region `det(S)<0`.
5. Constructed a compactly localizable divergence-free field attaining
   equality in pointwise Kato's inequality for `S=sym grad u`. Thus a
   uniform pointwise Kato-factor improvement is impossible in this class;
   any improved strain Sobolev constant must use global information.
6. Added an exact-rational interval auditor for future certified profile
   data. It uses dyadic enclosures for irrational constants and refuses
   to reject uncertified numerical samples.

## Regression commands

All run on x48, pinned to one CPU core at low priority:

```bash
python3 -B research/check_periodic_profile_amplitude_threshold.py
python3 -B research/check_explicit_sobolev_strain_profile_threshold.py
python3 -B research/check_peak_strain_cap_amplitude_tradeoff.py
python3 -B research/dss_profile_obstruction_audit.py --self-test
python3 -B research/dss_profile_obstruction_audit.py research/examples/dss_profile_candidate_synthetic_unverified.json
python3 -B research/check_kato_sharpness_divfree_strain.py
git diff --check
```

The exact-rational checks and synthetic auditor tests completed without
reported errors. The synthetic candidate is explicitly uncertified and
returns an inconclusive result. No actual DSS profile certificate has
been evaluated.

## Git status

The mathematical work was committed and pushed to the math branch; PR #69
was created and its body updated to enumerate the additional results and
validation commands. A merge was attempted into the research staging
branch, but a verifiable merged state was not obtained in this session;
do not assume it is merged without checking GitHub.

The Moana fleet reconciliation note was committed and pushed separately;
PR #70 was created. A merge was attempted, but its final state also needs
verification.

## Fleet and execution constraints

- x48 was used as the main hub for bounded repository and exact-rational work.
- The four logical x24 roles remain pinned: x24-01 conditional compute;
  x24-02 observer-only; x24-i8g repository observation; x24-original /
  sparking-x24-spares control-plane witness.
- lanai2 remains auxiliary and is not a substitute fourth x24.
- The in-progress Moana worktree has uncommitted changes whose role map
  conflicts with the pinned roster. It was not modified.
- Several IP-named x24-like devices were reachable but not identity-attested
  to the four logical roles. The expected worker enrollment configuration
  was absent on the inspected host. No x24 dispatch or compilation was
  performed.
- No verified Kūkülü admission receipt, shared serial MauiMake admission,
  or subagent-spawn endpoint was available. No subagent jobs were claimed.
- No inter-node transfers were performed; VPC-only routing remains to be
  verified before dispatch.
- No Python hot path was CPU-bound; all checks were single-core and low
  priority. No Zig port or custom assembly was justified.
- The shared AvenueMaxx task action was not available in the connected tool
  surface. Research logs and handoff notes are committed in the repository.

## Next research steps

1. Obtain the actual interval certificate and its provenance/hash. Run the
   new candidate auditor on rigorously certified `nu`, `X_*`, `Y_*`,
   and global `lambda_max(S)` intervals.
2. Independently verify the profile-existence certificate and the
   certificate-to-exact-DSS-profile implication. Do not treat numerical
   regression as proof.
3. Investigate whether global compatibility/decay can improve the
   strain Sobolev constant; a pointwise Kato refinement is ruled out.
4. Compare the new strain-cap and biaxial-energy constraints with the
   profile's certified numerical bounds when available.
5. Reconcile the dirty Moana role registry with the pinned roster without
   overwriting concurrent changes. Obtain signed device-to-role bindings,
   worker enrollment, Kūkülü admission, and VPC-only route verification
   before dispatch.
6. Keep the Moana Kernel as a future staged project: stable versioned ABI,
   Python orchestration, profiled Zig AArch64 kernels, signed modules,
   resource admission, health checks, atomic swap and rollback. Defer
   handwritten assembly and generalized math/physics modules until
   profiling and the primary Navier–Stokes proof work justify them.

**Scientific status:** these are necessary conditions and audit tools.
They do not construct an unforced DSS profile or prove finite-time
Navier–Stokes blow-up. A full one-hour execution block was not verified
as complete in this session.


## Endpoint-regularity / tail audit

Added `DSS_PROFILE_L3_TAIL_AND_ESS_AUDIT.md`. The reconstructed solution
satisfies `||u(t)||_3 = ||W(s)||_3`; a uniform strong-L3 bound over one
DSS period would trigger the Escauriaza–Seregin–Šverák endpoint criterion
and preclude the claimed singularity. For model tails
`r^-1 (log r)^(-alpha)`, the strong-L3 threshold is exactly
`alpha > 1/3`. The existing O(1/r) upper bound alone does not prove
non-L3; a certificate needs a uniform angular lower-tail bound or a direct
L3 divergence proof. Weak-L3 admissibility is not a blow-up proof, and
Lorentz-space criteria require separate theorem/hypothesis checks.
