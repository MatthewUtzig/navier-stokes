# Master research and integration status — 2026-12-05

**Snapshot time:** approximately 21:55 UTC. Refresh all live state before acting.

## Canonical repository

- Repository: MatthewUtzig/navier-stokes
- Integration branch: main.
- Last observed main SHA in this survey: 27baa64680198a16c2aa9d6745af0a8958739929 at approximately 21:22 UTC. This is historical, not a safe base SHA; query the live remote before branching.
- The canonical main tree did not contain AGENTS.md, research/MASTER_PROMPT.md, research/STATE_OF_RESEARCH_2026-12-05.md, or a task ledger at the time of the audit.
- Main was not protected during the audit. Use PR-based integration regardless.

## Recent proof-relevant PRs

- #480 merged: pressure-gauge elimination and every-sphere shell-law derivative remainder.
- #646 merged: DSS zero-trace ESS similarity-time convention audit.
- #491 open at audit: zero-trace ESS exclusion. It had a factor-of-two mismatch between the similarity-time variable in the energy ODE and physical reconstruction. A review comment also requested the explicit Fatou step upgrading the almost-every-phase L2 bound to every phase. Do not merge until corrected and independently checked.
- #459 open: pinned heterogeneous X24 roles and one-worker compute cap. A review comment requested a coordinator shared-memory admission gate.
- #465 open: four-X24 policy validator. Its template still treated four worker slots as compute and allowed global concurrency two, conflicting with #459's heterogeneous role map and one-worker cap. A review comment requested reconciliation.
- #490 open: private-route attestation and Moana Kernel runtime. Review comments requested shared-memory telemetry and signed lease binding to task manifest, code revision, input digests, resource budget, worker identity, and fencing epoch.

PR status is time-sensitive; inspect live GitHub state before relying on this list.

## Alpöge–Buckmaster certificate status

- Required certificate SHA-256 recorded by the independent verifier audit: 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5.
- The certificate was absent from the inspected canonical/upstream repository tree and no upstream GitHub release/tag was found in this audit.
- The external verifier repository is JCMax1A1/ns-cert-verifier. It contains Appendix B transcription and verifier code, but the required certificate artifact was not present in its inspected release state.
- Unresolved audit issues include interval endpoint comparison semantics, endpoint ordering, and full Appendix B predicate coverage.

## Moana and fleet status

- X48 is the designated integration hub.
- Reachable device hostnames/IPs are candidate endpoints only. Canonical X24 identity is not authenticated by hostname or IP; do not infer role mappings.
- Three candidate X24 endpoints returned root-disk utilization of 93%, 89%, and 85%, with I/O PSI avg10 of 4.81%, 5.45%, and 8.62%. Their worker services were inactive.
- Fresh X48 telemetry showed /dev/shm at 249 GiB used of 249 GiB total (zero free). The v97 resource gate blocked on shared_memory_full. The only process reported by fuser was a Node process; the allocation source was not established. No descriptors were closed, files deleted, or agent restarted.
- No worker dispatch was authorized. No cross-node file transfer was performed.
- No subagent-spawn tool was available in this session; no subagent delegation is claimed.

## Q5 mathematical work staged

- Sharp anisotropic R5 mass interpolation for all p>1, with ellipsoidal optimizer and p=2 exact constants.
- Sharp affine-covariant R5 interpolation using the full covariance determinant.
- Covariance-ellipsoid localized Lp floor: optimized ellipsoid parameter t=d/(p-1); for p=2, E_9 captures at least 4/9 of the mass and gives the exact localized coefficient 10/(6561 pi^2).
- Exact-rational constant regressions passed in the analysis Python environment. These are geometric inequalities, not PDE feedback closure.

## Certificate-verifier reference work staged

- An exact rational interval reference module, unit tests, and semantics note were staged. It rejects float endpoints, implicit interval equality/truthiness, ambiguous ordering, and division through zero.
- The float-collision regression uses distinct rationals 1/2^60 and 1/2^60+1/2^120 that have the same binary64 float.
- The module is a rational reference oracle only; it does not implement transcendental interval functions and does not repair the external verifier.

## Master governance work staged

- AGENTS.md, research/MASTER_PROMPT.md, research/MASTER_STATUS_2026-12-05.md, research/TASK_LEDGER.json, research/PROOF_DEPENDENCIES.json, and a PR template were staged on X48 scratch.
- These files are not yet confirmed in canonical main.
- GitHub publication of the Q5 note and interval reference was initiated, but the remote branch/PR results were not independently confirmed in this snapshot. Do not treat either as pushed or merged until verified.

## Immediate priorities

1. Resolve X48 shared-memory exhaustion without deleting unknown state or restarting the remote agent without authorization.
2. Reconcile #459, #465, and #490 before any Moana dispatch.
3. Keep all compute dispatch fail-closed until signed identity, private route, fenced task lease, manifest binding, and fresh resource gates pass.
4. Resolve #491's time-coordinate mismatch and explicit phase-uniformity step.
5. Obtain the actual Appendix B certificate and complete the independent verifier audit.
6. Validate and publish the staged Q5 interpolation and interval-reference contributions through reviewed PRs.
7. Publish the master task ledger and proof dependency graph so future branch chats have one canonical coordination source.


## Late Q5 addendum — 2026-12-05, after 21:55 UTC

- Added the general covariance evolution identity for \(\partial_t f+\nabla\cdot(Uf)=\nu\Delta f+R\), including the centroid and unnormalized covariance equations.
- Derived the affine determinant clock \((\log\det S)'=2\operatorname{tr}B+2\nu M\operatorname{tr}(S^{-1})+\operatorname{tr}(S^{-1}R_2)\).
- For the Q5 power equation, retained the lifted drift divergence and the negative-semidefinite gradient sink in \(R_2\). The exact lifted equation must be checked before substituting the p=4 moment identity.
- Exact-rational diagonal affine sanity check staged. Pure trace-free affine inviscid strain preserves covariance determinant; diffusion increases it. This confirms the static affine interpolation floor alone does not produce blow-up.
- New note: Q5_COVARIANCE_EVOLUTION_IDENTITY_R5_20261205.md and checker: check_q5_covariance_evolution_identity.py. Scratch publication only; GitHub status unconfirmed.


## DSS proof-audit addendum — 2026-12-05

- Added the exact type-I similarity-time conversion for s=-log(T-t) versus eta=-1/2 log(T-t), including derivative, measure, and period factors.
- Derived the standard self-similar Navier-Stokes profile equation under the s convention and its eta form.
- Proved an a.e.-to-every-phase liminf lemma under a common equicontinuity modulus, and supplied a continuous counterexample showing Fatou/a.e. convergence alone is insufficient.
- This directly addresses the open review issues in PR #491, but the actual branch's time variable and the required uniform energy modulus must still be mapped and verified.
- New files: DSS_SIMILARITY_TIME_PHASE_UNIFORMITY_LEMMA_20261205.md and check_dss_similarity_time_phase_lemma.py. Scratch publication only; GitHub status unconfirmed.


## Post-integration master checkpoint — 2026-12-05T23:21:51Z

**Latest integrated main observed during this refresh:** cf273131a00ac0e02a156d49e6b94a18b6915a01.

### Newly merged research and infrastructure

| PR | Merge | Integrated result | Remaining boundary |
|---|---|---|---|
| #491 | merged earlier | Conditional DSS zero-trace/ESS exclusion and positive averaged shell trace | Exact profile and physical hypotheses remain open |
| #515 | 4c711c96 | Log-periodic far-field coefficient, fixed-phase/relative-return shell bounds, half-period critical-L3 consequence | Conditional on an existing profile and positive trace |
| #733 | 71efcd6 | Corrected DSS proof-dependency audit and ordering | Profile existence, stability and finite-energy construction open |
| #507 | 53e6e6c | Divergence-free annular Bogovskii cutoff, smoothing, H1/L3 budget | Conditional profile/tail input; no stable-manifold result |
| #718 | 3aa45c0 | Conditional shrinking-ball L3 concentration and L-infinity lower bound | Actual-solution tracking remains unproved |
| #725 | 4d7a9e1 | Moana Kernel M1 Zig ABI and Python hot-swap prototype | Native Zig/ARM64 build and production deployment pending |

### Proof status

The DSS route now contains a conditional positive-trace result, a conditional log-shell far-field result, a divergence-free finite-radius cutoff estimate, and a conditional shrinking-ball concentration theorem. None establishes exact nonzero DSS profile existence. Floquet stability, stable-manifold construction, smooth finite-energy data on that manifold, and the actual unforced PDE breakdown chain remain open.

The corrected phase argument is recorded in the DSS dependency audit: PR #491's upper-bound upgrade uses continuity of each finite-radius energy integral and monotone convergence. The common equicontinuity modulus in PR #748 applies to a different lower-liminf problem.

### Moana and fleet operations

PR #725 provides an M1 ABI/loader prototype only. Python loader tests passed in normal, optimized and fully optimized modes. X48 is x86_64 and native Zig compilation was not available during this checkpoint; no Graviton validation or X24 worker deployment is claimed.

Latest X48 resource sample: root filesystem / is 100% full (30 GiB), /home is 100% full (about 997 GiB), while /srv/x24-4-scratch has about 1.6 TiB free. CPU PSI avg10 was about 0.18% and I/O PSI avg10 about 0.01%. Low pressure does not clear the storage gate. No Moana worker dispatch was performed in this session; X24 admission remains fail-closed pending fresh authenticated per-node checks.

**Completion boundary:** no finite-time blow-up theorem for smooth finite-energy 3D Navier–Stokes data has been established.
