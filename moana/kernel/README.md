# Moana Kernel (Zig) — safe runtime core

This directory starts the user-space Zig kernel/supervisor requested for Moana. It is deliberately not a privileged operating-system kernel and does not patch live machine code.

## Implemented scaffold

`src/core.zig` contains a pure state machine for versioned module replacement:

`active → quiescing → drained → candidate_loaded → verified → smoke_tested → switched → rollback_window → retired`

It refuses to load/retire across active calls, supports rollback to the prior known-good module at a safe point, and validates:
- ABI version;
- target architecture;
- capability allowlist;
- CPU quota at or below 60%;
- memory limit at or below 70%;
- one concurrent job per worker;
- wall-clock budget at or below one hour.

It is a policy/state-machine core, not yet a dynamic-library loader or worker scheduler. A worker task must not reach this module lifecycle until the separate Moana admission layer has verified same-VPC/same-AZ private routing, zero-egress-cost receipt provenance, a fenced lease, and the resource budgets; the pure preflight report is never a dispatch token. The runtime must not enable arbitrary plugin loading until the repository pins a Zig compiler version, defines a stable C ABI, verifies module signatures/hashes, and adds an integration test for load/swap/rollback.

## Test

```sh
zig test moana/kernel/src/core.zig
```

## Next implementation stages

1. Pin the Zig toolchain and target triple.
2. Add a signed plugin manifest and SHA-256 verification.
3. Implement a narrow C ABI and versioned registry.
4. Add quiescent task-boundary swapping and rollback.
5. Connect the worker admission validator and cgroup budgets.
6. Add a Graviton ARM64 build/test job.
7. Add Python interop only for profiled hot paths; keep a Python reference implementation for cross-checking.

Custom AArch64 assembly is not justified until a benchmark identifies a bottleneck after Zig SIMD/vectorization. The initial objective is safe, reproducible research execution, not maximum CPU utilization.
