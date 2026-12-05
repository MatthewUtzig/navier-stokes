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

## Certificate example

The Navier-Stokes finite-window enstrophy pack demonstrates exact Fraction
arithmetic for the scalar consequence of a finite-window enstrophy bound. Its
inputs are assumed outward bounds. It does not recompute the PDE residual,
validate a numerical certificate, or establish a Navier-Stokes profile or
blow-up theorem. The bundled example is synthetic only.

## Tests

Run from the repository root:

    python3 -m unittest discover -s moana-kernel/tests -p 'test_*.py' -v
    python3 moana-kernel/registry.py moana-kernel/packs/navier_stokes/finite_window_enstrophy
    python3 moana-kernel/packs/navier_stokes/finite_window_enstrophy/verify.py --self-test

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

At the 2026-12-05 review, the design identifies gary-i8g48 as the X48
coordinator and three canonical X24 candidates. The fourth canonical X24
identity, signed worker configurations, authenticated subagent endpoint, and
verified X48-to-X24 private route were not available in the connected
environment. The example policy keeps dispatch and operator approval false.
Therefore the fleet remains observation-only; no worker dispatch or bulk
artifact transfer is authorized by M1.

## Future stages

- M2: connect the pure admission planner to the authoritative signed
  X48/four-X24 enrollment and lease service, verify private-VPC routes and
  transfer-cost paths, and add bounded dispatch only after operator approval.
- M3: sandboxed plugin ABI and native module loading.
- M4: Python-to-Zig differential kernels, ARM64 feature detection, and
  task-boundary plugin replacement.

No stage is enabled merely by adding its interface. Production trust,
provider-identity verification, private routing, sandboxing, and integration
tests must exist before dispatch or native execution is permitted.

## Four-X24 topology gate

The pure fleet planner now exposes `validate_fleet_topology` and
`plan_fleet_dispatch`. The latter requires a trusted X48 coordinator record
and exactly four canonical X24 worker identities before it calls the existing
per-worker admission and bounded parallel-cap planner. It checks that the
four X24 workers share one VPC, the X48 coordinator is in a separate VPC,
each worker's X24 mesh route and X48 private route are verified, and public
NAT fallback is excluded. Worker role and ARM64 architecture are pinned from
the authenticated roster. Hostnames and IP aliases are never accepted as
canonical identities.

The example policy deliberately leaves the coordinator ID unset, the four
worker IDs empty, and roster attestation false. It therefore fails closed.
Populate those fields only from the authenticated signed fleet roster; do not
copy attestation booleans from worker-supplied JSON. The topology planner is
still pure: it does not verify signatures, contact hosts, create leases, move
artifacts, or dispatch jobs. M1 remains observation-only until the official
Moana/Kūkülü control plane and private routes are restored.
