# Moana Kernel: federated research runtime

**Status:** design specification; no worker dispatch is authorized by this document.

## Purpose

Moana Kernel is a domain-neutral, user-space runtime for reproducible research tasks. Navier–Stokes is the initial workload. Future mathematical and physical domains may use the same task, validation, and artifact interfaces.

It is not an operating-system kernel and must not load arbitrary self-modifying machine code into a live process.

## Topology

- X48 is the coordinator, authoritative research hub, task ledger, and integration point.
- Four X24 identities are candidate workers. A reachable host or matching CPU architecture is not proof of worker identity.
- Each worker must have a unique enrolled identity, coordinator-pinned public key, signed heartbeat, revocation path, and compatible runtime ABI.
- A worker may receive a task only after private-path attestation, authenticated application handshake, transfer-cost-path review, resource admission, and explicit operator approval.
- Public routes and unverified cross-VPC or cross-AZ transfers are prohibited by default.

## Task contract

A task manifest is immutable and identifies:
- schema version, task ID, mathematical domain, and exact research question;
- source commit and kernel name, version, ABI, target architecture, and SHA-256 digest;
- each input's private location, digest, and byte length;
- deterministic seed, CPU/memory/time/output budgets;
- explicit proof obligations and expected result schema;
- transport policy, with public egress disabled.

The validator in moana_contracts.py rejects malformed manifests, public URLs, secret-like fields, invalid digests, and resource budgets exceeding policy.

## Result and evidence contract

A result records task and worker identities, kernel and input digests, output digests and locations, exit status, elapsed and CPU time, peak RSS, tests, and proof status.

Evidence levels are deliberately distinct:
1. exploratory;
2. numerical;
3. interval-validated, with certificate digest and precision;
4. Lean-kernel-checked, with Lean version and theorem/proof digests;
5. independently-proved, with a proof artifact and recorded independent review.

A successful numerical experiment is never promoted automatically to a theorem. A Lean-checked artifact must still correspond to the intended theorem statement and hypotheses.

## Admission and resource policy

The planner in moana_admission.py is a pure function: it does not contact hosts or launch jobs. The strict adapter in moana_policy_adapter.py maps the installed v1 admission-policy shape to planner v2; it rejects missing or wrongly typed fields and never grants dispatch or worker-claim authority. Operator approval is a separate explicit input and defaults to false. Policy v2 is fail-closed and requires all of the following before a worker can be admitted:

- exact canonical worker ID matching both the scheduler identity and signed heartbeat;
- authenticated registration, pinned worker-config digest, pinned runtime-release digest, and compatible kernel/plugin ABI;
- verified private route and authenticated private application handshake, verified transfer-cost path, same VPC and same availability zone;
- explicit proof that public routes, cross-VPC sync, cross-AZ sync, and bulk artifact sync were not used;
- fresh load, memory, CPU-PSI and I/O-PSI telemetry;
- a verified persistent scratch mount with at least the configured free GiB;
- available CPU and I/O slots, no active-job overflow, and optional D-state ceiling;
- a worker claim authorized separately from global dispatch and operator approval.

Numeric telemetry must be finite and nonnegative. Missing thresholds, missing samples, stale samples, duplicate worker identities, and unsupported policy schemas fail closed. A planner decision is not a scheduler lease.

The example policy keeps dispatch_enabled=false, worker_claim_authorized=false, and operator_approval=false. Its 32-GiB scratch minimum, 10% CPU/I/O PSI ceilings, 30-second telemetry freshness, one-job/one-CPU/one-I/O worker caps, same-VPC/AZ requirements, and 65,536-byte metadata-sync ceiling are illustrative admission limits; they do not override the installed coordinator policy or any authenticated scheduler decision.

## Current fleet observations — 5 December 2026

The 09:35 UTC read-only audit found no authenticated worker among the reachable X24 candidates. Worker identity/configuration and complete runtime enrollment were absent; the canonical named X24 registrations were offline. X24-01 had less than the 32-GiB scratch minimum, X24-02 had I/O pressure above the configured ceiling, and the other reachable candidates lacked a verified persistent scratch mount and worker identity. X48 remains coordinator-only.

The active local policy snapshot also has both dispatch_authorized=false and worker_claim_authorized=false. Therefore:
- do not dispatch or claim work on any candidate;
- do not infer worker identity from a private IP or Desktop Commander device name;
- do not create credentials, worker JSON, or enrollment records;
- do not bypass the queue, leases, or resource gates;
- use read-only observation and source review until a fresh authenticated fleet advisory, exact worker enrollment, and explicit operator approval all pass.

No verified subagent-spawn endpoint is exposed in the connected tool surface. Do not claim subagents were launched or emulate them by spawning unmanaged processes.

## Execution lifecycle

1. discover candidate;
2. enroll and pin identity;
3. attest private route and transfer-cost path;
4. verify signed heartbeat and runtime ABI;
5. evaluate fresh telemetry, scratch availability, and I/O pressure;
6. produce a dry-run admission receipt;
7. require operator approval and worker-claim authorization;
8. obtain a fresh scheduler-fenced lease;
9. run one-worker smoke test;
10. validate result manifest and artifact digests;
11. expand only within the approved parallel cap.

No stage silently skips a failed gate. Cancellation, checkpoint/resume, and lease expiry must be explicit and auditable.

## Kernel modules and ARM64 optimization

A kernel module is a signed, versioned user-space research plugin behind a stable ABI. It receives only declared inputs and resource budgets. Runtime switching selects a different verified module; it does not patch executable code into an active process.

Python is the reference implementation for rapid mathematical exploration. Zig/ARM64 implementations may be added only after:
- a reference algorithm exists;
- exact or tolerance-based equivalence tests are specified;
- overflow, rounding, and floating-point behavior are documented;
- reproducible benchmarks show a material improvement;
- the module digest and toolchain are recorded.

Custom assembly is an optional optimization, never a substitute for a validated reference implementation.

## Research priority

The runtime serves the Navier–Stokes blow-up research program. It must not divert capacity to unrelated domains while the primary proof reconstruction, numerical certificate audit, and regularity analysis remain active. Broader mathematics/physics workloads can be added later through the same contracts.

## Current deployment gate

This specification does not enroll workers, establish VPC routes, authorize transfers, or start jobs. Until all four canonical worker identities and their private routes are verified and the operator approves dispatch, the fleet remains observation-only.
