# Moana Kernel: user-space runtime contract v1

**Status:** architecture contract only. No live runtime is installed or activated by this document.

## Purpose and terminology

The **Moana Kernel** is a domain-neutral, user-space scientific compute runtime. It is not a Linux kernel module, a replacement OS kernel, or a mechanism for patching executable memory in a running process. It hosts interchangeable, versioned numerical modules for Navier–Stokes research and later mathematics/physics workloads.

Python remains the orchestration layer, experiment harness, and readable reference implementation. Zig supplies native computational kernels only where profiling demonstrates a stable CPU bottleneck.

## Runtime architecture

1. **Moana coordinator:** schedules immutable tasks, applies signed worker admission, records provenance, and owns checkpoint/rollback decisions.
2. **Python reference layer:** defines the mathematical operation, input validation, reference outputs, and regression fixtures.
3. **Zig plugin layer:** implements batch-oriented numerical kernels behind a stable C ABI. Avoid per-scalar Python↔Zig crossings.
4. **Artifact manifest:** records module name, semantic version, ABI version, source commit, target triple, compiler version, flags, dependencies, test-vector hash, and binary SHA-256.
5. **Verification layer:** compares native output with the Python oracle and checks domain-specific invariants before a module is eligible for scheduling.

## Safe module replacement

Hot swapping occurs only at task boundaries:
- stop admitting new tasks to the old module;
- allow active calls to drain and checkpoint their task state;
- verify the new artifact's signature, hash, ABI, target, and dependency manifest;
- run deterministic conformance and regression vectors;
- atomically select the new module for future tasks;
- retain the old module and checkpoint for rollback.

Never rewrite a running process's code pages, inject unverified code, hot-patch an active proof computation, or bypass the scheduler's lease and resource admission. A failed conformance check leaves the old module selected.

## Numerical correctness requirements

- Exploratory floating-point kernels must declare precision, rounding mode, and tolerated error.
- Proof-critical rational arithmetic must remain exact.
- Proof-critical interval arithmetic must use directed outward rounding and explicit enclosure checks.
- Do not use `fast-math`, approximate endpoint comparisons, or architecture-dependent reductions in proof-critical paths.
- Every native kernel must have a Python reference implementation and differential tests covering boundary, overflow, degenerate, and randomized cases.
- Preserve a scalar portable implementation; architecture-specific code is an optional optimized backend, never the only implementation.

For exact rational workloads, evaluate a pinned GMP-backed implementation or a tested limb-arithmetic module. Conversion of Python `Fraction` values should be batched; converting numerator/denominator strings for every scalar operation can erase the speedup.

## Graviton / ARM64 optimization

Target AArch64 first where the enrolled X24 fleet is actually ARM64. Use Zig's portable scalar code before adding NEON/SVE or handwritten assembly. Assembly is justified only after profiling shows a hot loop remains dominant and the assembly version passes the same differential and interval-enclosure tests. Record CPU feature detection and retain a portable fallback.

## Profiling and porting gate

Port a Python kernel only after:
- the exact task and inputs are pinned;
- CPU time and wall time are measured;
- a profiler identifies the dominant function;
- repeated runs show a sustained bottleneck (not a one-off startup or Git operation);
- the reference implementation and golden outputs are preserved.

A live Q5 path-entropy `verify.py` process on the X24-02 candidate was observed consuming approximately one CPU core for more than 25 minutes. It uses `fractions.Fraction` and is a candidate for profiling, but its full hot path has not yet been measured; the process was left untouched because that node is pinned observer-only. No Zig compiler or libgmp shared library was found by `command -v` / `ldconfig -p` on the low-load X24 development host; no toolchain installation was attempted. Do not install toolchains or run a port until the worker's admission and toolchain policy allow it.

## Fleet boundary

The intended topology is one X48 control-plane coordinator and four explicitly enrolled X24 worker slots. The X48 is not in the compute-worker map. Worker slots remain disabled until the signed role roster, actual instance IDs, private-VPC routes, fresh telemetry, and leases are verified. The strict per-job and global concurrency caps are defined by the X48/four-X24 admission policy.

This contract is a design boundary, not evidence that the Moana runtime has been patched, deployed, or tested against its pinned source release.
