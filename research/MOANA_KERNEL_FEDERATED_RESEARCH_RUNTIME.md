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

The validator in `moana_contracts.py` rejects malformed manifests, public URLs, secret-like fields, invalid digests, and resource budgets exceeding policy.

## Result and evidence contract

A result records task and worker identities, kernel and input digests, output digests and locations, exit status, elapsed and CPU time, peak RSS, tests, and proof status.

Evidence levels are deliberately distinct:
1. exploratory;
2. numerical;
3. interval-validated, with certificate digest and precision;
4. Lean-kernel-checked, with Lean version and theorem/proof digests;
5. independently-proved, with a proof artifact and recorded independent review.

A successful numerical experiment is never promoted automatically to a theorem. A Lean-checked artifact must still correspond to the intended theorem statement and hypotheses.

The result validator also requires a zero process exit code. Proof-grade
statuses (interval-validated, Lean-kernel-checked, independently-proved)
require at least one test and all listed tests to pass; failed or skipped
checks block promotion. Numerical-only results may preserve failed exploratory
tests but cannot be upgraded by classification. The classifier requires the
explicit output of result validation and fails closed when it is omitted.
These gates establish result-record integrity only; they do not independently
verify numerical certificates or paper-to-formalization correspondence.

## Admission and resource policy

The planner in `moana_admission.py` is a pure function: it does not contact hosts, launch jobs, transfer artifacts, or acquire leases. It fails closed when dispatch is disabled, operator approval is absent, identity attestation or a signed heartbeat is missing, the private route/handshake/transfer-cost path is unverified, telemetry is missing/stale/non-finite/over limits, persistent scratch is unavailable, a worker is busy, worker IDs are duplicated or their signed roles do not match the coordinator's exact canonical roster, or the kernel ABI/digest is unverified. The user-confirmed logical compute roster is `x24-01`, `x24-02`, `x24-i8g`, and `lanai2`; the separate `sparking-x24-spares` registration is a control-plane alias, not a compute worker. Each logical worker still requires an exact signed role match and independent physical identity, route, heartbeat, scratch, telemetry, and ABI attestations. The currently reachable lanai2 endpoint is x86_64, so its task ABI must be checked separately. A reachable IP or Desktop Commander device label is not an enrolled identity.

The admission function consumes attestation booleans that must be produced by the authenticated control plane after cryptographic verification. It does not itself verify signatures and must never trust booleans copied from an untrusted worker payload. Until the approved Kūkülü wrapper and signed worker configuration are restored, these fields remain unavailable and no worker can be admitted.

Default example policy:
- dispatch disabled and operator approval false;
- authenticated identity attestation and signed heartbeat required;
- private route, private application handshake, and verified transfer-cost path required; public routes forbidden;
- fresh telemetry and heartbeat no older than 30 seconds;
- load per vCPU at most 0.75; at least 16 GiB available memory;
- CPU and I/O PSI some-avg10 each at most 10%, full I/O PSI avg10 at most 5%, and at most two D-state processes;
- a verified persistent scratch mount with at least 32 GiB free;
- maximum one job and one CPU slot per worker;
- initial parallel cap two, absolute cap four;
- no implicit scale-up.

Each worker also needs independent CPU, I/O, memory, scratch, wall-time, and output quotas. Coordinator policy and worker policy must both pass. Invalid booleans, malformed thresholds, NaN/infinite telemetry, negative counters, stale heartbeats, and duplicate worker identities are rejected.

## Execution lifecycle

1. discover candidate;
2. enroll and pin identity;
3. attest private route and transfer-cost path;
4. verify signed heartbeat and runtime ABI;
5. evaluate telemetry and scratch availability;
6. produce a dry-run admission receipt;
7. require operator approval;
8. run one-worker smoke test;
9. validate result manifest and artifact digests;
10. expand only within the approved parallel cap.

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


## Worker admission v2 evidence gates (2026-12-05)

The local admission evaluator now fails closed on missing or invalid registration-attestation digest, signed-heartbeat digest/verification/freshness, persistent scratch volume/mount/filesystem identity, plugin ABI verification/pin/digest, and kernel digest verification/pin. The example worker record is deliberately offline and all new verification flags default false. The policy pins a maximum heartbeat age, required plugin ABI, and required kernel SHA-256.

The focused Moana admission suite passes 30 tests, the standalone preflight suite passes, and both policy/template JSON files parse. This is not a live fleet enrollment or a remote dispatcher: no worker is admitted without control-plane verified evidence, and no remote dispatch has been enabled. Current X24/X48 identity, scratch attestation, signed heartbeat, and private VPC route remain separate deployment gates.
