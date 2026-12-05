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

## Admission and resource policy

The planner in `moana_admission.py` is a pure function: it does not contact hosts or launch jobs. It fails closed when dispatch is disabled, operator approval is absent, identity/handshake/route evidence is missing, telemetry is missing or over limits, a worker is busy, or the kernel ABI/digest is unverified.

Default example policy:
- dispatch disabled and operator approval false;
- private authenticated transport only;
- maximum one job and one CPU slot per worker;
- initial parallel cap two, absolute cap four;
- finite, nonnegative load and memory telemetry;
- CPU PSI plus both I/O PSI `some` and `full` avg10 thresholds, each constrained to [0, 100];
- verified workspace and scratch mounts with independent free-space minima;
- no implicit scale-up.

Each worker also needs independent CPU, I/O, memory, workspace, scratch, wall-time, and output quotas. Coordinator policy and worker policy must both pass.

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


The 2026-12-05 admission hardening requires both I/O PSI `some` and `full` avg10 telemetry, finite and within [0, 100], bounded separately from CPU PSI. It also requires finite nonnegative free-space telemetry on a verified workspace mount, in addition to the scratch mount. Missing, nonfinite, out-of-range, or over-limit telemetry blocks admission. The planner remains pure; dispatch and operator approval remain disabled, and no live worker roles or route configuration are changed.

## Admission hardening recorded 2026-12-05

The pure admission planner now fails closed unless the coordinator supplies a verified enrollment/heartbeat receipt with a nonempty worker ID, a pinned 64-character lowercase SHA-256 worker-key fingerprint, an explicit non-revoked state, a verified heartbeat signature, matching worker ID and key fingerprint, and a finite nonnegative heartbeat age no greater than 60 seconds. The planner consumes verifier-produced fields; it does not itself perform cryptographic signature verification.

Scratch admission now requires finite nonnegative free-space telemetry and at least 32 GiB on the verified scratch mount. Missing, NaN, infinite, negative, or insufficient scratch telemetry blocks admission. The example policy keeps dispatch and operator approval disabled, same-VPC transport required, and the hub VPC identity unset until verified.

Regression coverage: 16 Moana admission/contract tests pass. Live fleet health remains unavailable because the x48 coordinator's authenticated worker configuration is absent; no worker dispatch, transfer, or remote execution was attempted.

## Moana Kernel module execution contract (design; not yet deployed)

The kernel is domain-neutral: each task declares a domain namespace (for example navier-stokes, analysis, number-theory, geometry, or physics) and an immutable module identity containing name, semantic version, ABI version, target architecture, and SHA-256 digest. A module may be loaded only after its signed release manifest, digest, ABI, architecture, resource envelope, and deterministic test vectors have been checked against the coordinator registry.

Runtime replacement occurs only at task boundaries. Never hot-patch a proof-critical process or replace a kernel while an interval certificate is being generated. For validated mathematics, the Python reference implementation remains the oracle; Zig/ARM64 kernels must reproduce exact rational endpoints or rigorously outward-rounded interval enclosures and pass differential tests before admission. Floating-point or custom-assembly search kernels may propose candidates but cannot certify them.

Use Zig's stable C ABI for Python interop, with a Graviton/ARM64 assembly backend selected only by explicit target detection and measured benchmarks. Resource admission remains governed by CPU, memory, scratch, same-VPC transfer, heartbeat freshness, and operator-approval gates. This contract is an architecture specification, not evidence that a hot-swap runtime or distributed worker pool is currently deployed.
