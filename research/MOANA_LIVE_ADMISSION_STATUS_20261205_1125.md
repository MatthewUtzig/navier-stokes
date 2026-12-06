# Moana live admission status — 2026-12-05 11:25 UTC

**Decision: observation-only; no dispatch, no artifact transfer, no worker enrollment.**

This note updates the Moana Kernel design with a fresh read-only inspection. It does not change credentials, worker roles, routes, scheduler state, or admission policy.

## 1. Control-plane checks

- X48 (gary-i8g48, 192 ARM64 logical CPUs): the installed kukulu-fleet health and workers commands fail because /srv/x48/home/x48-agent/.config/kukulu-fleet/worker.json is absent. The expected moana-fleet client binary at the wrapper's default path is also absent.
- X24-2 (ip-10-74-16-152, 96 ARM64 logical CPUs): the installed kukulu-moana-fleet health and workers commands fail because /home/ubuntu/.config/kukulu-fleet/worker.json is absent.
- The prior 10:59 UTC live audit found no complete worker identity/config on the other reachable candidates and an unresolved conflict in the canonical logical-role roster.
- The available tool surface exposes no independent subagent-spawn endpoint. Do not represent existing Codex processes as agents dispatched by this task.

A device label, private IP, ARM64 architecture, or reachable network interface is not a cryptographic worker identity. Do not create or copy worker credentials to bypass this gate.

## 2. Current host observations

| Endpoint | CPUs | Latest observed load | Current scheduling interpretation |
|---|---:|---:|---|
| X48 gary-i8g48 | 192 | 109.1 at initial inventory | Coordinator only; long-running Git gc/repack and pack-objects I/O wait observed |
| 10.74.16.24 | 96 | 6.5 at 11:24 | Existing Git/Codex activity; do not add a heavy job |
| 10.74.16.123 | 64 | 2.3 at initial inventory | Multiple active Git fetch/index-pack and Codex sessions; do not add a competing checkout |
| 10.74.16.152 | 96 | 5.1 at initial inventory | One Python verifier at approximately 100% of one logical CPU plus Git maintenance; inspect before changing |
| 10.75.48.125 | 64 | 19.2 at initial inventory | Physical/logical X24 identity is unverified; do not enroll by IP |

The 10.74.16.152 Python verifier had already written a result file ending in ALL DIRECTED PATH ENTROPY CHECKS PASSED, but remained runnable at approximately 100% CPU more than an hour later. It had no child process. No Zig compiler was found on X48 or any of the four reachable ARM64-looking candidates. On X24-2, py-spy was absent while perf and strace were present. The process was not attached to, modified, or terminated. Its completed output and continuing CPU use should be reconciled before any replacement implementation is trusted.

## 3. Resource and transport policy

- Keep X48 as the integration hub, but do not add heavy jobs while its Git maintenance and I/O wait remain active.
- Do not treat all four reachable ARM64-looking IP endpoints as the canonical four-worker roster. The current design records a conflicting roster and identifies lanai2 as a separate x86_64 logical candidate.
- Do not dispatch or transfer artifacts over guessed private routes. A private IP alone does not prove same-VPC/AZ routing or zero transfer cost.
- Use only bounded, low-priority local checks until signed worker identity, private application handshake, transfer-cost path, persistent scratch, fresh telemetry, runtime ABI, and explicit operator approval are all present.

## 4. Required restoration sequence

1. Obtain the authoritative X24 coordinator roster and resolve the role conflict.
2. Restore the official Kūkülü client and signed per-worker configuration on each canonical worker; keep secrets out of Git.
3. Verify canonical physical identity, coordinator-pinned public key, signed heartbeat, private route, application handshake, and transfer-cost path.
4. Verify persistent scratch with at least 32 GiB free and re-sample CPU/I/O PSI, load, memory, D-state count, and active jobs.
5. Validate the Moana task manifest and kernel ABI/digest offline.
6. Obtain explicit operator approval for one worker and one bounded smoke test.
7. Expand to two workers, then four, only after each signed result receipt passes.

Until these gates pass, the Moana Kernel remains a design/preflight framework, not an active distributed scheduler. The mathematical research result in WEAK_L2_ANNULAR_TANGENT_SELECTION.md was tested locally on X48 with a low-priority exact-rational checker; no worker dispatch was involved.

## 5. Research outputs from this session

- Added WEAK_L2_ANNULAR_TANGENT_SELECTION.md and its exact-rational checker. The result extends the uniform-tail monodromy argument to weak-L2 homogeneous velocity tangents for arbitrary positive exponent, with the alpha=1 stationary branch, the zero-flux alpha=2 monopole exclusion, and a period-independent H^-1 residual bound.
- Added APPROXIMATE_DSS_MONODROMY_STABILITY.md and its exact-rational checker. It separates profile-equation residual from one-period closure defect and gives an explicit vorticity error budget away from alpha=1.
- Both checkers were executed on X48; their rational identities were also independently exercised in the local analysis runtime. These are analytic lemmas and regression checks, not a blow-up construction or a formal proof of the Alpöge–Buckmaster certificate.
- A bounded cProfile replay of the current X24-2 verifier source produced a profile. The original approximately 100%-of-one-core process remained running more than two hours after its result file was written; its source file was modified after the process started, so its in-memory code version is uncertain. It was not attached to, modified, or terminated. A Zig user-space install/smoke-test was attempted on X24-2, but compiler availability and build success remain unverified; do not claim a Zig port.
- Git staging, commit, and push were attempted from the X48 worktree, but the remote tool did not return verifiable commit or push output while host Git maintenance was active. No merge or GitHub PR status is claimed. Confirm the branch/commit and CI before merging.

- Added DSS_MODE_RESOLVENT_CRITICAL_BRANCH.md and its exact-rational checker. It decomposes the monodromy into Q-invariant and non-invariant modes; for finite-order Q, the non-invariant spectral gap controls closure/residual errors even at alpha=1, while the invariant critical component remains an explicit Liouville problem.
