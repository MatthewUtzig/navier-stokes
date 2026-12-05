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

## Future stages

- M2: authenticated X48 coordinator / four-X24 enrollment, signed leases,
  private-VPC route verification, live telemetry, and bounded dispatch.
- M3: sandboxed plugin ABI and native module loading.
- M4: Python-to-Zig differential kernels, ARM64 feature detection, and
  task-boundary plugin replacement.

No stage is enabled merely by adding its interface. Production trust,
provider-identity verification, private routing, sandboxing, and integration
tests must exist before dispatch or native execution is permitted.
