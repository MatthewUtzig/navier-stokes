# Session handoff — Navier–Stokes / Moana

**Timestamp:** 2026-12-06 08:33 UTC  
**Primary objective:** unforced 3D Navier–Stokes finite-time blow-up from smooth divergence-free finite-energy data.  
**Parent programme:** master research prompt and current repository main.  
**Status:** four research improvements merged; one-hour low-impact X24 resource monitor running; distributed compute remains fail-closed.

## 1. Merged GitHub improvements

All four changes below were merged into `MatthewUtzig/navier-stokes` main during this session.

| PR | Result | Main merge commit | Contribution |
|---|---|---|---|
| [#940](https://github.com/MatthewUtzig/navier-stokes/pull/940) | Merged | `caf47c5563bd62b196f224a7a84137e23825ab56` | Correct fixed-cell DSS recurrence: spatial dilation, not generic orthogonal recurrence; conditional scalar-lattice no-go |
| [#942](https://github.com/MatthewUtzig/navier-stokes/pull/942) | Merged | `523c283a0e6a37db9e9c9088103ca070662c863d` | Rational invertible matrix lattice Fourier/Parseval norm identity |
| [#945](https://github.com/MatthewUtzig/navier-stokes/pull/945) | Merged | `7963f23db812acbcc25f2a0b8175ed3c22f35a2c` | Read-only Moana X24 mount/cgroup/PSI preflight; six parser tests |
| [#951](https://github.com/MatthewUtzig/navier-stokes/pull/951) | Merged | `5037be7df54a317aeeedabb30eb41de56186bca2` | Stronger Fourier-support theorem for every invertible real matrix A |

The scalar and rational-matrix statements are now subsumed by the general real-matrix result in `research/DSS_GENERAL_REAL_MATRIX_LATTICE_NORM_IDENTITY_20261206.md`.

## 2. Mathematical results and exact scope

### 2.1 Fixed-cell recurrence

For a backward profile with similarity period T, a scaled spatial period lattice \(\ell(s)\mathbb Z^3\), and \(\ell(s+T)=\alpha\ell(s)\), the fixed-cell pullback

\[
q(s,z)=W(s,\ell(s)z)
\]

does not generally satisfy an orthogonal recurrence on the fixed torus. With a relative-DSS isometry Q, the induced map is

\[
q(s+T,z)=Qq(s,Az),\qquad A=\alpha Q^{-1}.
\]

### 2.2 General real-matrix norm identity

If a continuous field f is periodic under both \(\mathbb Z^3\) and \(A\mathbb Z^3\), for any invertible real 3x3 matrix A, its Fourier support is restricted to

\[
\Lambda_A=\{k\in\mathbb Z^3:A^Tk\in\mathbb Z^3\}.
\]

The map \(k\mapsto A^Tk\) is injective on this support. Fejér approximation and Parseval therefore prove

\[
\|f(A\cdot)\|_{L^2(\mathbb T^3)}
=\|f\|_{L^2(\mathbb T^3)}.
\]

An orthogonal component rotation Q preserves the norm as well.

Combining this recurrence norm equality with the exact fixed-cell profile energy inequality

\[
\frac{d}{ds}\|q(s)\|_2^2+\|q(s)\|_2^2
=-2\nu\ell(s)^{-2}\|\nabla q(s)\|_2^2\le0
\]

forces q=0 for T>0.

**Scope restriction:** this excludes only nonzero smooth DSS profiles satisfying the exact two spatial period lattices and fixed-cell PDE. It does not apply to a whole-space decaying profile with a \(1/|y|\) tail, including the Alpöge–Buckmaster candidate, nor does it automatically apply to a torus solution obtained by localization, cutoff or gluing. It is not a global regularity theorem or a refutation of the whole-space claim.

### 2.3 Validation counts

- Scalar rational dilation Fourier regression: 21 exact checks.
- Rational matrix Fourier regression: 25 exact checks.
- General real-matrix Fourier regression: 29 exact allowed-frequency/Parseval checks, including an irrational diagonal map and an irrational rotation/dilation with an invariant axial frequency sublattice.
- Moana mount/cgroup parser tests: 6/6 passed on X24-152.

The Fourier regressions check finite algebraic cases only; the general norm identity is proved analytically in the note.

## 3. Live resource and fleet audit

### X24-152 — ip-10-74-16-152

A new mount-aware preflight found a critical discrepancy:

- Root and /tmp: about 8.6 GiB free.
- Separate /home filesystem: **0 bytes free**.
- /dev/shm: ample free space.
- Cgroup v2 CPU quota and effective cpuset files were not visible to the current process; cgroup snapshot is incomplete.
- CPU and I/O PSI were low at the sampled time.
- Admission remains false.

This is why root-only disk checks are insufficient. The active repository/worktrees live under /home.

### X24-24 — ip-10-74-16-24

- Root and /tmp: about 1.5 GiB free.
- /home: about 175 GB free.
- I/O PSI full avg10 was about 57.9% at the sampled time.
- CPU load was low, but severe I/O pressure independently blocks compute dispatch.
- Cgroup CPU quota/cpuset telemetry was missing; admission remains false.

### X24-123

Earlier snapshot: root and /home essentially full. Not used for compute or writes in this session.

### X48 hub — ip-10-75-48-125

At initial inspection, root was about 95% used and load average was about 27. Its canonical Navier–Stokes worktree had pre-existing dirty changes and local main was divergent/ahead of origin. No reset, cleanup, rebase, pull, merge, or local write was performed there.

### Worker identity and routing

No owner-signed four-X24 role crosswalk, worker boot/fencing identity, active task lease, reservation release, signed private-VPC route receipt, or authenticated Kūkülü/MauiMake admission was observed. The fourth canonical X24 identity is not connected in the current device list.

The connected tool inventory exposes no separate subagent-spawn action. No delegated model agents are claimed. No inter-instance research payload was transferred; no public/NAT route was used for X24-to-X48 work.

## 4. One-hour low-impact observer

A read-only preflight monitor is running on X24-152:

- Process: PID 4174910
- Started: 2026-12-06 08:26:09 UTC
- Target: 13 samples, 300 seconds apart (approximately 60 minutes)
- Log: `/tmp/MOANA_60MIN_RESOURCE_GUARD_20261206_GPT62.log`
- Action: no dispatch, no build, no transfer, no Git write.

At handoff, the first sample had been recorded; the hour is **not yet complete**. The monitor writes to /tmp on the root filesystem, not the full /home mount.

## 5. Moana Kernel status

PR #945 adds a reusable observer/preflight utility. It is not the deployed Moana runtime and is not an admission authority. It intentionally always reports dispatch inadmissible because it does not produce signed worker identity, lease, reservation, or private-route attestations.

Before any X24 compute dispatch, Moana still needs:
1. A signed pinned worker roster and boot/fencing identity for all four canonical X24 roles.
2. A real Kūkülü/MauiMake admission and task-lease service.
3. A signed private-VPC route attestation bound to actual subnet/route-table identity, with no NAT/IGW fallback.
4. Mount/cgroup telemetry visible to the worker process, including /home and /dev/shm identities, effective CPU capacity, memory and PID headroom.
5. Two fresh task-bound resource snapshots and an explicit reservation release.
6. A cgroup-limited unprivileged worker process and immutable artifact/receipt verification.

No Zig port or custom assembly was justified: no research hot path was profiled, no CPU-bound numerical experiment was admitted, and Zig was not available on the X48 hub at the last audit. Runtime kernel/module switching should occur only at task/checkpoint boundaries, never by patching code pointers inside an active solver.

## 6. Next mathematical priorities

1. Return to the actual whole-space Alpöge–Buckmaster profile, not the excluded spatially periodic ansatz.
2. Obtain the numerical certificate, its exact hash, complete input data and external interval-arithmetic verifier; reproduce the certificate independently.
3. Map the paper's profile regularity, pressure decay, localization/gluing and perturbation topology to the existing weak-local-tracking criteria.
4. Check whether the paper's convergence to the profile implies the profile-aligned local velocity-error projection condition; do not infer a topology from the word “converges.”
5. Keep Q5 axisymmetric estimates and recursive vortex geometry as independent unforced research routes. Preserve invalidated estimates and all negative results.

## 7. Integrity / no-overclaim ledger

- No unforced blow-up solution has been constructed in this session.
- No certificate was reproduced or verified.
- No theorem was promoted beyond its explicit hypotheses.
- No pre-existing dirty worktree was reset or overwritten.
- No worker was dispatched.
- No hour-long monitor was claimed complete.
- All four GitHub improvements above are merged; the local X48 worktree was not synchronized because its existing state is dirty/divergent and resource-constrained.
