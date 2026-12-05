# Moana live fleet recheck and fail-closed operating update — 2026-12-05 21:43 UTC

**Status:** observation only; no worker admitted, no job dispatched, no inter-host transfer, and no live service/configuration changed.

## Observed state

- X48 research hub is confirmed by its active checkout at /home/ubuntu/navier-stokes. It reports ARM64, 64 CPUs, load average 47–56, and /dev/shm is completely full (249 GiB used). Keep it coordinator/repository integration only; do not start numerical compute or allocate further shared-memory scratch there.
- Three ARM64 X24 candidates are reachable in the current Desktop Commander inventory. Their canonical logical roles, EC2 identities, leases, VPC/subnet membership, and private routes are not authenticated by this observation.
- Candidate resource snapshots show constrained local disks: one at 95% used (1.8 GiB free), one at 89% (3.6 GiB free), and one at 86% (4.5 GiB free). One candidate reports 64 CPUs and load ~19; another 96 CPUs and load ~47. The 95%-full candidate is excluded from new writes. Do not infer free capacity from CPU count alone.
- The fourth requested X24 is not positively identified as online.
- The earlier topology discovery artifact places the three primary compute candidates in one pseudonymous VPC group and the X48 plus fourth X24 in another, but raw AWS route-table, endpoint, IAM, peering/TGW, and application-path evidence remains unavailable. Therefore no X24-to-X48 or cross-worker transfer is authorized.
- The canonical Moana/Kukulu admission audit still reports missing worker configuration and no authenticated coordinator/worker health. The currently exposed Desktop Commander tools do not include a subagent-spawn action.

## Required Moana behavior for this observation

1. Preserve X48 as control-plane and integration-only. Block compute there while /dev/shm is full.
2. Keep all three reachable X24 candidates in discovery-only; do not map host aliases to X24-1..4 without signed identity receipts.
3. Keep dispatch_enabled=false, max_active_jobs=0, and subagent dispatch disabled until the canonical worker configuration, coordinator health, signed leases, fresh CPU/memory/I/O/disk telemetry, scratch readiness, and VPC route evidence all validate.
4. Do not use direct SCP/SSH/rsync or Git remotes as a substitute for Moana's authenticated artifact transport. Do not transfer between hosts until private endpoint/route evidence and artifact hash receipts are available.
5. After admission is genuinely restored, begin with at most one canary task per admitted worker, 25% CPU and 35% memory budgets, strict I/O backpressure, immutable content-addressed artifacts, and X48-side independent verification.
6. Keep Python as orchestration. Port only a profiled hot loop to Zig after measured saturation; do not treat an empty /dev/shm or CPU count as proof of compute readiness.
7. Moana Kernel remains a user-space runtime design. No custom OS kernel, live in-process hot-swap, or runtime replacement is enabled.

## Research-task roles once admitted

- Profile/weak-solution construction and spectral stability.
- Outward-rounded interval arithmetic and certificate reproduction.
- Independent PDE analysis and Lean proof review.
- Reproducibility, negative controls, and integration.

These are proposed roles, not current assignments. No worker identity or agent assignment is implied.

## P=NP cross-track assessment

No valid implication from P=NP (or its negation) to finite-time Navier–Stokes blow-up has been identified. A complexity result could help optimize a finite certificate search, but it cannot replace the continuum PDE estimates, compactness, or regularity/blow-up argument. Do not allocate Moana capacity to a P=NP task as a purported blow-up mechanism without a concrete theorem-level reduction.

## Reopening admission

Admission requires fresh, signed and mutually consistent evidence for all five logical nodes, including instance identity, role, VPC/subnet/AZ, route tables/endpoints, worker config, coordinator health, queue leases, scratch capacity, and CPU/memory/I/O/disk pressure. A host being online in Desktop Commander is necessary but not sufficient. Preserve this observation as a timestamped snapshot; never rewrite it as a live status claim after it becomes stale.