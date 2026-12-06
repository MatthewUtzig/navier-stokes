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


## 2026-12-06 addendum — NS-10-S6 heat-response / drift-commutator audit

- Branch: `research/NS-10-S6-heat-only-bilinear-lorentz-20261206`, based on `7b77c19d472188dca38f654af437dbdaba33b313`.
- Added `research/NS-10-S6-heat-only-bilinear-lorentz-20261206.md` with a global-time Lorentz (L^1_tL^{5,1}_x) estimate for the zero-drift 5D heat model, exact concentration/viscosity scaling, and the derivative-transfer commutator for nonzero drift.
- Added `research/check_ns10_s6_heat_only_bilinear_lorentz.py`; its exact-rational exponent and scaling regression tests pass. The tests check exponent arithmetic, not the analytic heat-kernel inequalities.
- Mathematical status remains R1/model-level. The estimate is not a bound for the full drift-coupled NS trajectory and does not establish blowup.
- Next proof obligation: a same-trajectory, scale-critical estimate for the (\partial_zV\)-gradient commutator (or a closed direct (L^2)-source bootstrap) under the actual axisymmetric constraints.
- Moana: a read-only five-machine strict-four-X24 advisory could not obtain a coherent authenticated snapshot; the capture failed because the Kukulu worker configuration was absent. No worker dispatch, cross-VPC payload transfer, scheduler modification, or subagent delegation was performed. The connected tools expose no authenticated subagent-spawn endpoint.
- Fleet: X48 remains the research hub. The two online 96-vCPU hosts remain candidates only; the two other online devices are not X24 workers. No compute admission was inferred from hostnames or CPU counts.
- X48 load/pressure snapshot did not indicate 100% CPU saturation; this subtask is analytic and its exact-rational tests are negligible. No Python-to-Zig port was warranted.


## 2026-12-06 addendum — NS-10-S6-G explicit Gaussian heat-response benchmark

- Fresh-mainline branch: `research/NS-10-S6-gaussian-benchmark-mainline-20261206`, based on `d06308fb74fef11d58c80ac92d2e5d1272deb3c3`; PR #946. The old PR #906 branch was 48 commits behind/diverged after the main history update and was not merged.
- Added the exact 5D Gaussian heat identity and explicit representation for the zero-drift response with `Phi_G(x)=exp(-|x|^2/2)`, `A(s)=1+2s`, and `B(s,tau)=1+4tau-2s`.
- Fixed the Lorentz convention explicitly: `||g||_(5,1)=integral_0^infty t^(1/5) g*(t) dt/t`. Splitting at `t0=||g||_1/||g||_infty` proves the coefficient `25/4`; the Gaussian derivative has `L^1` norm `2 pi^2` and `L^infinity` norm `sqrt(2/e)`.
- Derived `||H_G(tau)||_(5,1) <= (C_G/3)(1+2tau)^(-5/2)` and `integral_0^infty ||H_G(tau)||_(5,1) dtau <= C_G/9 <= (25/36)(2 pi^2)^(1/5)(2/e)^(2/5)`. The integrand is strictly negative for `x_5>0`, so the model response is nonzero without sign cancellation.
- Updated the proof-dependency graph with a Q4 axisymmetric-swirl route. The Gaussian node is an auxiliary zero-drift benchmark; the full drift shear commutator, same-trajectory critical source control, and actual unforced blow-up remain unproved.
- Validation on X48: `git diff --check` passed; the targeted exact-rational Python regression suite passed all 5 tests after rebasing on the fresh mainline. No build or heavy numerical job was run.
- Evidence classification: R1 analytic heat-model benchmark only. This does not prove a bound for the full drift-coupled Navier-Stokes trajectory and does not establish finite-time blow-up.

## 2026-12-06 master-chat integration addendum

- NS-10-S9 is being integrated on current `main` base `3b7ed3652d4fa71b8d9338d08570d2568666f235` as `research/NS-10-S9-mainline-20261206`. Its R1 result is an axisymmetric-compatible obstruction to divergence-only pointwise control of the lifted derivative-transfer commutator. Six exact-rational/scaling tests pass in normal, `-O`, and `-OO` modes.
- The earlier PR #969 was not merged: its tree differed from current `main` by 67 paths, including unrelated deletions in research and Moana files. The replacement branch intentionally carries only the S9 note, checker, task-ledger entry, README entry, and Q4 dependency node/edges.
- Current fleet admission remains HOLD: only two connected 96-vCPU X24 candidates match the expected worker size; both need storage/runtime reconciliation, the other connected candidates are 64-vCPU and/or in a separate VPC, and the live Moana advisory returned `invalid_capture`. No worker dispatch or cross-VPC payload transfer was performed.
- Mainline replacement PR #1008 is open from `research/NS-10-S9-mainline-20261206`; exact head `aeea751b1cddf9b47768a6704a3276636e3ad62f`. The oversized PR #969 remains unmerged and is superseded.
