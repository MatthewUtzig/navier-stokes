# Moana Kernel: Zig/Python hot-swappable research runtime

**Date:** 2026-12-05

**Definition:** Moana Kernel is a modular research execution runtime, not an operating-system kernel.

**Primary workload:** Navier–Stokes profile construction, validated numerics, and proof-supporting computation. The ABI is domain-neutral so later work can branch into numerical analysis, symbolic mathematics, physics, and other research domains without replacing the scheduler.

## 1. Design goals

1. Keep Python for rapid research search, orchestration, and reference implementations.
2. Move only measured CPU-bound kernels into Zig.
3. Expose a stable, versioned C ABI between Python and Zig.
4. Support safe runtime replacement of signed, versioned kernel modules.
5. Preserve deterministic inputs, hashes, test receipts, and mathematical provenance.
6. Make resource admission a first-class gate: CPU PSI, I/O PSI, memory, scratch, and cgroup quotas.
7. Keep X48 as coordinator and use X24 workers only after signed identity and private VPC transport are verified.
8. Never silently enable public egress or cross-VPC transfer.

## 2. Runtime architecture

- **Python research layer:** literature search, experiment generation, reference algorithms, proof-ledger updates, and MOANA task orchestration.
- **Zig kernel layer:** hot loops such as spectral transforms, sparse linear algebra, interval arithmetic, profile residual evaluation, and validated quadrature.
- **C ABI:** fixed-width integer fields, byte buffers, ABI version, structure size, module name, self-test, and run entrypoint. No Zig standard-library types cross the ABI.
- **Kernel registry:** records module digest, signature, ABI, target architecture, required CPU features, test vectors, mathematical domain, and provenance.
- **Scheduler:** chooses workers only after MOANA identity, resource, VPC route, and transfer-cost admission.
- **Result ledger:** stores input hash, code hash, compiler version, target CPU, deterministic seed, numerical precision, error bounds, and independent replay status.

## 3. Safe hot-swap protocol

1. Build a new module under a unique content-addressed filename; never overwrite a loaded shared object.
2. Verify its signed manifest, SHA-256, ABI version, target architecture, required CPU features, and allowed resource budget.
3. Load the candidate without changing the active module.
4. Run the module's self-test and a small deterministic reference test.
5. Atomically publish the new handle to the registry.
6. Keep the old library handle alive while any task holds a lease.
7. Retire and release the old module only after its in-flight count reaches zero.
8. If any verification or self-test fails, retain the previous active module.

Native shared libraries execute with the host process's privileges. Only trusted, signed modules may be loaded natively. Untrusted research plugins must run in a process or WASM sandbox with explicit filesystem, network, memory, and CPU limits.

The Python prototype in moana_kernel_loader.py implements the ABI validation, manifest-verifier hook, self-test, lease accounting, and atomic pointer swap. Its default verifier fails closed.

## 4. Python interoperability

Use ctypes with the stable C ABI for the first prototype. Large numerical arrays should eventually be passed through contiguous buffers or shared-memory views; avoid copying large arrays through Python objects in hot loops.

Keep a pure-Python reference implementation for every optimized kernel. Require differential tests across:
- random deterministic inputs,
- edge cases and degenerate dimensions,
- high-precision or exact-rational reference cases,
- ARM and non-ARM builds where applicable.

Only promote a Python routine to Zig after profiling shows it is a real bottleneck. A high CPU percentage by itself is not proof that Python is the bottleneck; inspect time profiles, memory bandwidth, I/O pressure, and algorithmic complexity first.

## 5. Graviton/AArch64 strategy

- Target AArch64 explicitly and record the exact Graviton generation and compiler target.
- Start with portable Zig and vector operations.
- Benchmark scalar, vectorized, and threaded implementations.
- Use NEON/SVE or inline assembly only when the target CPU actually supports the feature and measured speedup justifies the maintenance cost.
- Keep a portable fallback.
- Do not assume every ARM instance has the same SIMD feature set.
- Use cgroup CPU quotas and MOANA admission to avoid saturating the research fleet.

Suggested build command on an AArch64 worker:

    zig build-lib -dynamic -O ReleaseFast -target aarch64-linux-gnu -femit-bin=libmoana_identity.so research/moana_kernel_identity.zig

The identity-copy plugin is only an ABI smoke test, not a numerical kernel.

## 6. VPC and fleet safety

The X48 coordinator remains the hub. Current connected inventory has two m8gd.24xlarge candidates, one r8g.16xlarge auxiliary endpoint, one i4g.16xlarge auxiliary endpoint, and the i8g.48xlarge hub. The two 16xlarge endpoints are not X24 substitutes.

No worker dispatch or inter-instance synchronization is enabled until all four X24 workers have signed identities and a verified private route with public-egress and transfer-cost exclusions. The probe in moana_worker_probe.py is diagnostic only and does not prove those network conditions.

## 7. Milestones

- **M0 — ABI:** versioned C ABI and identity Zig plugin.
- **M1 — Python loader:** fail-closed manifest hook, self-test, atomic swap, and in-flight leases.
- **M2 — Native integration:** compile the Zig plugin on Graviton and test through ctypes.
- **M3 — Trust:** implement the production signature verifier and content-addressed module registry.
- **M4 — Resource control:** integrate PSI, cgroups, memory, and scratch admission with MOANA.
- **M5 — Fleet:** enroll four X24 workers and prove private VPC data paths before dispatch.
- **M6 — Math/physics expansion:** register domain-specific kernels only after the Navier–Stokes proof work has reproducible research artifacts.

Current delivery covers M0 and a Python M1 prototype. Production signature verification, actual fleet enrollment, and VPC transport are deliberately not claimed complete.
