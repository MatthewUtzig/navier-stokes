# Moana VPC fleet and kernel design

**Purpose:** define the safe execution architecture for the Navier–Stokes research fleet and the longer-term Moana Kernel. This is a design specification, not a claim that the Moana framework code has already been changed.

## 1. Fleet roles

- **X48 hub:** control plane, task ledger, result aggregation, artifact verification, and the only normal GitHub egress point. Do not use it as a bulk compute worker while it is coordinating the fleet.
- **Four X24 workers:** bounded compute workers for independent mathematical tasks, validated numerical experiments, interval verification, and test suites.
- **Network:** worker-to-hub and worker-to-worker traffic must use private VPC DNS/IP routes. Avoid public IP, NAT, S3, or Internet relays for worker synchronization. Prefer same-AZ private routes where possible; VPC cross-AZ transfer can still incur charges even when it is not Internet egress.
- **Repository state:** each worker uses an isolated worktree or immutable checkout pinned to a commit. X48 owns the canonical task ledger and merges completed work only after validation.

## 2. Admission and back-pressure

A worker is eligible only when all gates pass:
1. Pinned runtime/toolchain identity is verified (Python, Zig, Lean/Mathlib as relevant).
2. Free scratch space is at least 10 GiB, unless a task has a smaller explicitly measured footprint.
3. CPU headroom is available; do not dispatch when the host is saturated.
4. I/O PSI is below the configured Moana admission threshold.
5. No D-state process saturation or filesystem stall is present.
6. Memory headroom covers the task's measured peak with a safety margin.
7. The worker has a unique signed identity and a current heartbeat.
8. No duplicate task with the same idempotency key is active.

Admission is dynamic. Recheck before dispatch and while a long-running task is active. Pause queues rather than starting work on an unhealthy worker. X48 should apply per-worker concurrency limits and a global CPU/I/O budget.

## 3. Task and result protocol

Every task should carry:
- immutable task ID and idempotency key;
- source commit and input-artifact hashes;
- mathematical objective and exact theorem/hypothesis being tested;
- CPU, memory, scratch, and wall-time budgets;
- required toolchain versions and architecture;
- deterministic seeds and exact command line;
- expected output schema and validation command;
- cancellation/checkpoint policy.

Every result should carry:
- worker identity and architecture;
- source/input hashes and toolchain versions;
- exit code and full log;
- output hashes;
- test and invariant results;
- resource telemetry and elapsed time;
- explicit status: complete, failed, interrupted, or awaiting review.

Do not mark a task complete because a process ended or a scheduler says “completed.” Require all declared mathematical and artifact checks.

## 4. Mathematical work partitioning

The X48 hub should assign independent, non-overlapping work packages, for example:
- profile/certificate reconstruction;
- interval-arithmetic verifier audit;
- pressure and far-field estimates;
- local regularity/continuation checks;
- formal statement and proof correspondence;
- independent regression tests.

Each X24 should work in its own branch/worktree. A worker must not edit another worker's checkout. Merge results through X48 after deterministic validation. Keep a canonical queue, signed worker registry, task leases, and per-task result manifest.

## 5. Moana Kernel: safe user-space plugin runtime

The “Moana Kernel” should initially be a user-space research runtime, not an operating-system kernel and not self-modifying executable code.

### Plugin ABI
- Stable, versioned C ABI between the Zig host and research modules.
- Explicit module descriptor: ABI version, module name, architecture, capabilities, required inputs, output schema, and deterministic/reproducible flag.
- Signed manifest containing SHA-256 hashes of the module and all dependencies.
- Explicit initialization, run, checkpoint, cancellation, and teardown functions.
- No module is loaded if its signature, hash, ABI, or declared capability set fails validation.

### Hot swapping
- Swap plugins only at task boundaries or after a checkpoint.
- Stop accepting new work on the old module, drain active calls, serialize declared state, load and verify the new module, migrate state explicitly, run self-tests, then atomically switch the task router.
- Retain the previous module and state snapshot for rollback.
- Never patch machine code while it is executing, and never let a plugin rewrite another module's executable memory.

### Python/Zig workflow
- Prototype and explore in Python.
- Profile first. Convert only demonstrated hot loops to Zig when sustained CPU saturation is measured.
- Keep a Python binding through the stable C ABI (CFFI or a small CPython extension).
- Preserve a pure-Python reference implementation for differential tests.
- Require bit-for-bit or rigorously bounded numerical agreement before promoting a Zig kernel.

### Graviton / ARM64
- Compile native AArch64 builds for the actual Graviton CPU target.
- Prefer portable Zig and compiler vectorization first.
- Add NEON intrinsics or custom assembly only after benchmarks identify a specific bottleneck and the optimized implementation passes the same reference tests.
- Keep a portable fallback and record compiler flags, CPU model, and benchmark inputs.

### Isolation and resource safety
- Run plugins in separate worker processes with cgroup CPU/memory/I/O limits.
- Do not load untrusted modules into the X48 control-plane process.
- Give each task a bounded filesystem view and explicit network capabilities.
- Log every module hash, ABI version, activation, rollback, and task using it.

## 6. Rollout gates

1. Locate and pin the canonical Moana repository and its current worker registry.
2. Confirm the X48/X24 private DNS, VPC routes, AZ placement, and signed device identities.
3. Run read-only health probes on all nodes and validate admission thresholds.
4. Exercise a no-op task across one X24, then two, then all four; verify no public worker traffic and correct back-pressure.
5. Add task/result manifests and idempotent retries.
6. Add Zig/Python C-ABI prototype and differential tests.
7. Add module signature verification and checkpoint-based hot swap.
8. Only then enable multi-worker numerical experiments.

## 7. Current execution status and caution

The Navier–Stokes repository already contains merged Moana fleet-probe and X24 worker-role updates (PRs #294 and #300). PR #296 was found to point at the same head commit as the DSS tail PR and therefore did not contain a distinct Moana Kernel implementation; it was left unmerged and annotated.

The exact canonical Moana repository path, worker-registry schema, and current signed X24 identities still need to be confirmed before changing the framework or dispatching compute. A read-only probe was issued to the X24 fleet and X48 hub, but no validated telemetry report was available in the returned tool output. Do not claim all four X24 workers are healthy or schedule bulk work until their individual admission gates are verified.

The primary objective remains the unforced Navier–Stokes blow-up proof. Kernel work must support that objective, not displace it.
