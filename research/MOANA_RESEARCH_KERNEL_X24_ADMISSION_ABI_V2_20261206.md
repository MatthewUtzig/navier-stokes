# Moana Research Kernel: X48/X24 admission and runtime ABI v2

**Date:** 2026-12-06  
**Status:** architecture specification only; no worker dispatch or runtime code replacement authorized by this document.

## Objective

Provide a reusable research execution kernel for mathematics and physics while keeping the active Navier–Stokes programme as the priority workload. The kernel is an application-level scheduler/runtime, not a modified Linux kernel. It should support later domain packages (PDEs, geometry, number theory, quantum/continuum physics) without coupling their proof logic to the scheduler.

## Current observed topology

- X48 coordinator: `ip-10-75-48-125`, private address 10.75.48.125.
- X24 candidates: `ip-10-74-16-152`, `ip-10-74-16-123`, `ip-10-74-16-24`.
- The three X24 machines were online at inspection, but online status is not worker admission.
- The existing X48 resource watcher is observation-only and explicitly records `admission_granted=false` and `dispatch_performed=false`.
- At sample 58/61 (2026-12-06 06:28:40 UTC), X48 `/home` and `/dev/shm` reported 0% available. X24-152 and X24-123 root filesystems were at 100%; X24-24 was at 96%.
- Therefore all distributed execution remains **HOLD**. Do not dispatch jobs or stage large artifacts until storage and worker admission are independently repaired.

## Control-plane/data-plane split

1. X48 owns the canonical task graph, signed worker roster, scheduler policy, evidence ledger, and final Git integration.
2. X24 workers receive immutable, content-addressed task bundles over the private VPC path only.
3. Each worker returns a signed result manifest plus bounded logs and artifacts. Large artifacts remain on the worker scratch volume until X48 explicitly accepts the manifest.
4. GitHub is a publication/control-plane endpoint, not the bulk artifact transport. Never route X24-to-X48 scientific datasets through GitHub or public internet.
5. A worker is eligible only after authenticated enrollment, host identity pinning, private-route verification, clock check, scratch admission, toolchain attestation, and an explicit task lease.

## Admission policy

A scheduler must fail closed. Suggested initial thresholds (configurable only by a reviewed policy change):

- Root and task scratch available space: at least 10% and at least 20 GiB free.
- Inodes: at least 5% free.
- Load average 1-minute / CPU count: below 0.70 for two consecutive samples.
- CPU PSI some avg10: below 5%.
- Memory PSI full avg10: below 0.05%; no OOM/oom_kill counter increments during the admission window.
- I/O PSI full avg10: below 0.5%.
- No unresolved filesystem-full, stale-lock, or journal-recovery condition.
- Worker enrollment signature and private VPC reachability both verified.
- Existing unrelated workloads must not be killed, paused, or reconfigured by the research scheduler.

A host that fails any hard gate is HOLD, not degraded dispatch. The current observations fail the storage gate on all four hosts.

## Task contract

Each job manifest should include:

- `schema_version`, `job_id`, `parent_job_id`, `research_domain`, `objective`.
- Immutable input artifact hashes and exact byte sizes.
- Executable/toolchain digests, Zig version, Python version, and dependency lock.
- CPU, memory, wall-time, scratch, and network budgets.
- Allowed private destinations and explicit network policy.
- Determinism declaration, RNG seed, and reproducibility command.
- Required result type: exploratory, validated numerical, formal proof, or theorem note.
- Acceptance tests and expected exit codes.
- Lease ID, worker identity, start/expiry, and cancellation token.

Workers must not invent a success state. A job is accepted only after X48 validates the result manifest, hashes, exit code, budget telemetry, and task-specific checks.

## Zig runtime ABI

Use Zig for the scheduler hot path and CPU-heavy deterministic kernels only after profiling demonstrates Python is the bottleneck. Keep Python as the research orchestration and symbolic-analysis layer.

- Stable C ABI boundary with fixed-width integer types, explicit buffer lengths, versioned structs, and no cross-boundary allocator ownership.
- Zig exports `moana_kernel_abi_version`, `moana_job_validate`, `moana_job_run`, `moana_job_cancel`, and `moana_result_manifest`.
- Python calls the Zig library through ctypes/cffi or a thin CPython extension; pin ABI and library hashes.
- ARM64/Graviton builds are separate target artifacts (e.g. `aarch64-linux-gnu`) and must be tested on an ARM64 worker before admission.
- Runtime replacement means atomically switching a versioned user-space plugin after signature/hash validation, quiescing active jobs, and retaining rollback. Never patch the host OS kernel or overwrite a loaded executable in place.
- Optional assembly is permitted only behind a portable reference implementation and bit-for-bit / interval-regression tests. No assembly optimization may alter proof-critical rounding semantics.

## Isolation and scientific integrity

- Separate exploratory floating-point jobs from proof-critical interval jobs.
- Proof-critical jobs must pin outward-rounded arithmetic libraries and record rounding mode and enclosure invariants.
- Never let a numerical candidate silently become a theorem. Result labels remain independent: exploratory, validated numerical, formal proof checked, semantic correspondence checked, certificate verified.
- Every task has a bounded resource budget and a lease; no uncontrolled worker fan-out.
- Use one task per worker initially. Increase concurrency only after two clean admission windows and measured headroom.
- A worker failure returns a typed failure artifact; it does not trigger automatic retries on every node.

## Moana kernel milestones

1. **M0 — Inventory and admission:** verify worker identities, storage, private routes, and watcher telemetry. Current state: HOLD.
2. **M1 — ABI conformance:** compile the Zig ABI library on X48, run ABI/version/buffer tests, and compare against a pure-Python reference.
3. **M2 — Single-worker pilot:** after a worker passes admission, send one small deterministic exact-rational Navier–Stokes audit task.
4. **M3 — X24 fan-out:** enable one worker at a time, private-VPC artifact transfer, bounded concurrency, and X48 acceptance.
5. **M4 — Runtime plugin lifecycle:** signed user-space plugin load, quiesce, atomic switch, rollback, and audit log.
6. **M5 — Domain packages:** add independently versioned math/physics kernels without changing the scheduler core.

## Immediate next action

Do not deploy. First restore safe free space on X48 and X24 using the owners' normal retention procedures, then rerun the observation-only watcher and obtain authenticated Moana enrollment records for each X24. No deletion, process termination, or global configuration change is authorized as part of this research task.
