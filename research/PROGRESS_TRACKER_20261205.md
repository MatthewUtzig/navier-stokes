# Navier–Stokes research progress tracker — 2026-12-05

**Master objective:** establish or rigorously rule out finite-time singularity formation for smooth, divergence-free, finite-energy initial data in unforced 3D Navier–Stokes. The work below is supporting analysis; none of these lemmas is itself a blow-up construction.

## Status definitions

- **Proved conditionally:** the stated implication has a written derivation under explicit hypotheses; those hypotheses have not been shown for the candidate profile.
- **Regression checked:** exact-rational or symbolic identities were exercised by a small checker. This is not Lean verification.
- **Blocked:** a required artifact, credential, environment, or independent review is unavailable.
- **Unverified:** an operation was attempted but no reliable success receipt was obtained.

## Mathematical work completed in this session

| ID | Result | Status | Evidence | Limitation |
|---|---|---|---|---|
| NS-DSS-101 | Weak-L2 homogeneous annular tangent selection | Proved conditionally; regression checked | WEAK_L2_ANNULAR_TANGENT_SELECTION.md; check_weak_l2_annular_tangent_selection.py | Requires a nonzero homogeneous weak tangent; does not prove one exists |
| NS-DSS-102 | Period-independent H^-1 residual stability away from alpha=1 | Proved conditionally; regression checked | Section 5 of WEAK_L2_ANNULAR_TANGENT_SELECTION.md | Controls vorticity in H^-1, not full velocity or higher derivatives |
| NS-DSS-103 | Approximate-DSS monodromy stability with a measured period defect | Proved conditionally; regression checked | APPROXIMATE_DSS_MONODROMY_STABILITY.md; check_approximate_dss_monodromy_stability.py | Requires validated H^-1 residual and closure-defect bounds |
| NS-DSS-104 | Mode-resolved monodromy and finite-order critical spectral gap | Proved conditionally; regression checked | DSS_MODE_RESOLVENT_CRITICAL_BRANCH.md; check_dss_mode_resolvent_critical_branch.py | Controls non-invariant modes; Q-invariant alpha=1 component remains open |

### Main deductions

1. For a homogeneous weak velocity tangent of degree \(-\alpha\), the vorticity satisfies \(\partial_s\Omega+(1-\alpha)\Omega/2=0\) for an exact unforced DSS profile.
2. If \(\alpha\ne1\), the tangent is curl-free. Harmonic homogeneity permits \(\alpha=\ell+2\); global zero flux removes the \(\alpha=2\) monopole. A nonzero curl-free tangent therefore requires \(\alpha\ge3\) integer.
3. At \(\alpha=1\), a homogeneous weak tangent is stationary in similarity time.
4. A profile residual contributes a period-independent gain \(2/|1-\alpha|\) in H^-1. A closure defect contributes \(1/|1-e^{-(1-\alpha)S/2}|\).
5. If the DSS orthogonal action has finite order, its non-invariant modes have a positive spectral gap even at \(\alpha=1\). The invariant critical component is not controlled by this estimate.

## Primary blow-up workstreams

| ID | Task | Status | Next concrete action |
|---|---|---|---|
| NS-AB-001 | Reconstruct Alpöge–Buckmaster unforced profile construction | In progress / not independently verified | Re-derive profile equation, recurrent closure, spectral correction, localization and nonlinear estimates |
| NS-AB-002 | Recover numerical certificate | Blocked | Obtain the certificate and interval-arithmetic source; reproduce from a clean environment |
| NS-AB-003 | Audit Lean formalization fidelity | Blocked | Rebuild exact commit and compare every encoded hypothesis and estimate with the paper |
| NS-AB-004 | Verify finite-dimensional spectral correction | Pending | Independently reconstruct monodromy/Floquet spectrum and correction bounds |
| NS-OPENAI-001 | Audit forced OpenAI construction | Pending | Compare written proof, Lean development and published critique; keep separate from unforced objective |
| NS-REG-001 | Competing regularity and critical-space analysis | Ongoing | Test each candidate tail against CKN, Prodi–Serrin and endpoint continuation criteria |

## Compute and implementation

| Area | Status | Notes |
|---|---|---|
| X48 coordinator | Admission constrained | Heavy Git maintenance and I/O wait observed; avoid new heavy jobs |
| X24 worker dispatch | Blocked | Kūkülü worker.json absent on inspected endpoints; canonical roster conflict unresolved |
| Subagent dispatch | Unavailable | No independent spawn endpoint exposed by the available tool surface |
| Zig toolchain | Unverified | No compiler found in initial ARM64 probes; user-space install/smoke-test attempted on X24-2, outcome not verified |
| Python verifier at 100% of one core | Investigating | Result file was already complete; process remained running over two hours and may hold an older in-memory source version. Do not terminate without owner confirmation |
| GitHub commit/push | Unverified | Staging, commit and push were attempted from X48; no verifiable receipt returned |
| PR merge | Not done / unverified | Do not claim merge until remote head, checks and merge receipt are confirmed |

## Immediate next actions

1. Verify X48 branch, staged files, commit hash and remote push receipt without disturbing other worktrees.
2. Verify whether the current research branch has an open PR and whether CI passes; merge only after checking the exact head commit and review requirements.
3. Recover the Alpöge–Buckmaster certificate and make the independent interval computation reproducible.
4. Determine the actual DSS orthogonal transformation \(Q\) in the candidate construction; compute its order or angular spectrum and apply NS-DSS-104.
5. Convert the measured finite-radius profile residual and period mismatch into rigorous H^-1 bounds; use NS-DSS-102/103/104 as acceptance tests.
6. Reconcile the long-running Python verifier's source hash and profile. Only port hot exact-rational kernels to Zig after a verified compiler build and bit-for-bit or theorem-preserving regression tests.
7. Restore Moana worker identity and signed admission before any multi-host dispatch. Keep X48 as integration hub and avoid direct X24↔X48 bulk transfer.

## Explicit non-claims

- No smooth-data unforced blow-up has been established by this session.
- No Alpöge–Buckmaster certificate has been reproduced.
- No Lean formalization was built or independently audited in this session.
- No Moana worker was dispatched.
- No Zig port was completed.
- No GitHub merge is claimed.
