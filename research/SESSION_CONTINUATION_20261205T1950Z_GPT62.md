# Session continuation — 2026-12-05 19:50 UTC

## Repository state

- Repository: MatthewUtzig/navier-stokes.
- Mathematical PR #452 (odd-parity pressure-resonance-free class) was independently reviewed for parity, homogeneous degrees and the explicit \(U_2\) divergence identity; its exact-rational checker was reproduced in the local Python environment.
- PR #452 merged to main at commit 191888ff7caa9294c43d5509213b7da974ddda6a.
- The latest main was fetched; the new branch starts from origin/main commit 124e784.
- New branch: research/dss-odd-parity-formal-recursion-20261205.
- The branch worktree is in /dev/shm to avoid the full /home filesystem. Only selected root/research files are checked out.

## Mathematical improvement in this branch

- Proved all-order formal pressure invertibility on the even subspace for the untwisted periodic-\(\eta\) DSS recurrence when all velocity coefficients are inversion-odd.
- The pressure operator's Fourier/spherical-harmonic symbol has no zero on even angular degrees. The explicit gap is
  \[
  \gamma_k(P_\eta)=\min\{4k+2,(4k+3)2\pi/P_\eta\}.
  \]
- The full coefficient recurrence therefore preserves odd velocity parity and even pressure parity at every formal order.
- Computed exact first and second stationary corrections \(W_1,W_2\), with pressures \(q_0,q_1\), for the axisymmetric \(l=2\) poloidal benchmark.
- Defined a non-axisymmetric \(C_{19}\)-invariant toroidal seed \(V_{19}=\nabla\times(\operatorname{Re}(x+iy)^{19}(x,y,z)/r^{20})\); the mixed seed \(U_2+\epsilon V_{19}\) belongs to the same odd formal class.
- Added an exact-rational standard-library checker and a README index entry.
- Scope is explicitly formal: no convergence, exact DSS profile, finite-energy matching, or blow-up theorem is claimed. The axisymmetric no-swirl benchmark itself is not a blow-up candidate.

## Validation status

- The exact rational polynomial identities for \(U_2,q_0,W_1,q_1,W_2\) and \(V_{19}\) were executed in the local Python analysis environment and passed.
- The remote checker file was written but not executed on the X24 host because Moana worker admission is not available and the host's /home filesystem is full. Do not claim a remote regression run.
- git diff --check, branch commit, push and PR creation remain to be completed.

## Moana and fleet status

- X48 remains the intended coordination hub, but remote health/read operations were slow and existing process activity is high.
- X24-A (.123) and X24-B (.24) have substantial active process load; X24-B is especially busy.
- X24-C (.152) is the current repository/observation host, but /home is 100% full with less than 1 GiB free. The new worktree is on tmpfs to avoid further disk pressure.
- X24-D (.75.48) is not an X24 class instance and its root filesystem is full.
- The inspected X24 worker environments do not expose the Moana fleet CLI or a signed Moana worker admission. No research job was dispatched and no worker identity was inferred from IP alone.
- No subagent-spawn endpoint was exposed by the available tools.
- Preserve all existing processes and worktrees. Do not bypass Moana admission or dispatch work to the saturated/full hosts.

## Next actions

1. Inspect the staged diff and run whitespace/structural checks only on the repo-observation host.
2. Commit and push this isolated branch, then open a PR against main.
3. Continue with the mixed \(U_2+\epsilon V_{19}\) first correction and full pressure-source angular projections.
4. Separately review the open Moana Kernel runtime PRs; do not duplicate their implementation or merge them without exact-head validation.
5. Revisit X24 worker admission only after signed enrollment, private-VPC route verification, current resource telemetry and disk recovery are available.
