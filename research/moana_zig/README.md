# Moana Zig ring-kernel prototype

This directory contains a small **user-space** Zig shared-library prototype for the coaxial vortex-ring Biot–Savart interaction kernel. The Zig source and Python ctypes test are authored; the final compile/runtime receipt is pending independent verification, so this prototype is not counted as validated. It is not an operating-system kernel and is not yet integrated into Moana's signed plugin/lease runtime.

## ABI

- `moana_abi_version() -> u32`: currently returns ABI version 1.
- `moana_ring_kernel(rt, rs, h, n, out_r, out_z) -> i32`: computes midpoint-quadrature kernels with no source-circulation factor. The axial separation h is signed: the radial kernel is odd in h and the axial kernel is even. Multiply outputs by the source ring circulation.
- Return codes: 0 success; 1 invalid geometry/sample count; 2 invalid denominator; 3 null output pointer.
- Inputs require positive radii/separation and 16–10,000,000 quadrature samples.

## Build and Python interop

Build on the ARM64 X24-2 host, placing generated binaries on its scratch filesystem:

```sh
zig build-lib -dynamic -O ReleaseFast \
  -femit-bin=/srv/x24-2-scratch/moana-kernel-build/libmoana_ring.so \
  research/moana_zig/moana_ring_kernel.zig
PYTHONDONTWRITEBYTECODE=1 python3 -B \
  research/moana_zig/test_moana_ring_kernel_ctypes.py \
  /srv/x24-2-scratch/moana-kernel-build/libmoana_ring.so
```

The Python test compares the Zig result with an independent Python midpoint quadrature and exercises invalid-input/null-pointer controls. The shared object is dynamically loadable through `ctypes.CDLL`, allowing a new library build to be selected at runtime without changing the Python reference implementation.

## Research boundary

This kernel only evaluates a thin-filament geometric interaction. It does not model finite-core vorticity, viscosity, reconnection, pressure feedback, or Navier–Stokes evolution. It must not be used to claim ring collapse or blow-up. Runtime integration additionally requires a signed plugin manifest, artifact hash, resource budget, and Moana worker lease. Build and integration status must be recorded from actual test receipts; source presence alone is not validation.
