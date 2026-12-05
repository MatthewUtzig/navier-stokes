# Moana Kernel M1: safe user-space lifecycle reference

Moana Kernel is a domain-neutral, user-space scientific-computing runtime. M1
provides a fail-closed pack registry, an exact-rational certificate example,
and an in-memory generation/lease lifecycle manager.

It is not a Linux kernel module, a replacement operating-system kernel,
a dynamic library loader, or a mechanism for patching executable memory.

## M1 safety boundary

- Pack manifests and declared artifacts are read without following symlinks.
- SHA-256 digests are checked before a pack can be staged.
- A host-supplied signature verifier is mandatory before a signed pack can
  enter the trusted generation lifecycle.
- The host initializer is a trusted compatibility/preparation callback; it
  must not execute a pack entrypoint.
- runtime_execution, network, remote_dispatch, and native_build must remain
  false in M1.
- The lifecycle manager issues local accounting leases only. It does not launch
  tasks, import pack code, perform network access, or dispatch to workers.
- A generation can be replaced only after the active generation enters
  DRAINING and all in-flight leases have completed or expired.
- Rollback is permitted only at a task boundary. The previous generation is
  retained until explicitly finalized.

## Lifecycle

STAGED -> INITIALIZING -> READY -> ACTIVE -> DRAINING -> READY -> FINALIZED

An initialization failure moves the candidate to FAILED and leaves the
currently active generation unchanged. A replacement is selected atomically
only after the old generation has drained. The old generation remains a
rollback candidate until it is finalized.

## API sketch

    import sys
    sys.path.insert(0, "moana-kernel")
    from runtime import MoanaKernelRuntime

    runtime = MoanaKernelRuntime(trust_verifier=host_signature_verifier)
    runtime.stage_pack("generation-1", "/path/to/signed-pack")
    runtime.initialize_generation("generation-1", host_compatibility_check)
    runtime.activate_generation("generation-1")

    lease = runtime.issue_lease(
        "verify-certificate",
        cpu_threads=1,
        memory_mib=128,
        runtime_seconds=30,
    )
    runtime.release_lease(lease["lease_id"], checkpoint_id="checkpoint-1")

The signature verifier must validate the signature over the exact manifest
bytes using a pinned trust store. The initializer must perform only trusted
host-side preparation/ABI checks. Neither callback is implemented by this
reference package; tests use fake callbacks and do not establish production
cryptographic trust.

## Read-only worker observation probe

`worker_probe.py` is an M2 preparation utility for Linux worker candidates. It reads local procfs and filesystem metadata only and emits a JSON observation record containing load per vCPU, available memory, CPU/I/O PSI, D-state count, scratch free space, and the observed mountpoint/filesystem. It does not contact the network, read credentials, start subprocesses, create scheduler leases, or transfer artifacts.

The output is explicitly `unattested_local_observation` and sets `admission_decision` to `not_authorized`. It deliberately omits canonical worker ID, registration, signed heartbeat, private-route/application-handshake, transfer-cost, persistent-mount attestation, active-job count, CPU-slot count, ABI, kernel-digest, and dispatch fields. The authenticated X48 control plane must independently verify and attach those facts; raw worker JSON must never be promoted directly into trusted admission booleans.

Example local invocation:

    python3 moana-kernel/worker_probe.py --scratch-path /srv/x24-3

Output goes to stdout for an operator-controlled, separately authenticated collection path. It is not an authorization token and does not enable dispatch.

## Certificate example

The Navier-Stokes finite-window enstrophy pack demonstrates exact Fraction
arithmetic for the scalar consequence of a finite-window enstrophy bound. Its
inputs are assumed outward bounds. It does not recompute the PDE residual,
validate a numerical certificate, or establish a Navier-Stokes profile or
blow-up theorem. The bundled example is synthetic only.

## Finite rotation-group spectral-gap pack

The `finite_rotation_group_spectral_gap` pack computes exact spherical-harmonic
invariant dimensions for finite groups supplied either as rational O(3)
matrices or as one of the five finite SO(3) conjugacy classes. It supports
improper transformations, verifies matrix-group closure, and returns the
conditional DSS quintic-cutoff coefficient. Its output explicitly leaves
`profile_symmetry_verified=false`; the pack cannot infer that a supplied group
is a symmetry of the Navier–Stokes profile.

The pack is an unsigned M1 research artifact. The registry validates its
manifest and hashes but does not execute its entrypoint or authorize dispatch.
The Python reference CLI can be run directly for local verification. Zig and
ARM64 assembly backends are declared disabled: this exact-rational workload
has not shown CPU saturation, and native optimization requires profiling and
Kūkülü/MauiMake admission.

## Tests

Run from the repository root:

    python3 -m unittest discover -s moana-kernel/tests -p 'test_*.py' -v
    python3 moana-kernel/registry.py moana-kernel/packs/navier_stokes/finite_window_enstrophy
    python3 moana-kernel/packs/navier_stokes/finite_window_enstrophy/verify.py --self-test
    python3 moana-kernel/registry.py moana-kernel/packs/navier_stokes/finite_rotation_group_spectral_gap
    python3 moana-kernel/packs/navier_stokes/finite_rotation_group_spectral_gap/verify.py --self-test

## Fleet admission and deployment status

The repository's current pure fleet planner is research/moana_admission.py,
with its example policy in research/moana-kernel-policy.example.json. It
checks worker records for authenticated-registration, identity-attestation,
signed-heartbeat, private-route, private application-handshake,
transfer-cost-path, telemetry freshness, persistent scratch, CPU and I/O PSI,
full I/O PSI, D-state process count, resource limits, plugin ABI, and
kernel-digest evidence. The current example policy caps full I/O PSI avg10 at
5% and D-state processes at two. It does not contact hosts, verify
cryptographic signatures itself, acquire real worker leases, transfer
artifacts, or dispatch jobs. Its attestation booleans must be populated only by the
authenticated control plane after trusted verification; never copy them from
an untrusted worker JSON payload.

M1 runtime leases are local accounting records, not Moana worker leases.
They must not be used to bypass the fleet planner or the installed
Kūkülü/Moana scheduler.

The 2026-12-05 repository snapshots contain a roster conflict that must
be resolved by the canonical x24-coordinator board before any dispatch:
MOANA_CANONICAL_X24_ALLOWLIST_20261205.md records a four-compute-candidate
roster (x24-01, x24-02, x24-i8g, lanai2), while the example policy and older
role-aware documentation assign observer/control-plane roles to x24-02,
x24-i8g, and x24-original. The two rosters are not interchangeable, and
lanai2 is an x86_64 auxiliary endpoint rather than evidence of a fourth
ARM64 X24 spare. The canonical board was not accessible during this review.
Until it resolves the conflict, no logical role is inferred from an IP or
hostname and no dispatch is permitted. The reachable Desktop Commander
endpoints were not cryptographically matched to any canonical identity;
signed worker configurations, an authenticated subagent endpoint, and a
verified X48-to-X24 private route were unavailable. The example policy keeps
dispatch and operator approval false. Therefore the fleet remains
observation-only; no worker dispatch or bulk artifact transfer is authorized
by M1.

## Future stages

- M2: reconcile the conflicting worker rosters against the canonical
  x24-coordinator board, then connect the pure admission planner to the
  signed enrollment/lease service, verify private-VPC routes and transfer-cost
  paths, and add bounded dispatch only after operator approval.
- M3: sandboxed plugin ABI and native module loading.
- M4: Python-to-Zig differential kernels, ARM64 feature detection, and
  task-boundary plugin replacement.

No stage is enabled merely by adding its interface. Production trust,
provider-identity verification, private routing, sandboxing, and integration
tests must exist before dispatch or native execution is permitted.
