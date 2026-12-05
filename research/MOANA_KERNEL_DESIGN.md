# Moana Kernel: Research Runtime Design

**Status:** design proposal; not implemented or deployed  
**Date:** 2026-12-05  
**Primary workload:** three-dimensional incompressible Navier–Stokes blow-up research  
**Future scope:** reusable mathematics, PDE, numerical analysis, and physics workloads

## 1. Purpose and naming

**Moana Kernel** is the proposed modular research runtime and scheduler-facing execution layer for coordinating independent research tasks across the X48 hub and X24 compute workers. It is not an operating-system kernel and does not replace Linux, the Moana admission controller, or a proof assistant.

The first and controlling objective remains the rigorous investigation of finite-time singularity formation for the unforced three-dimensional incompressible Navier–Stokes equations. General mathematics and physics modules are a later expansion after the Navier–Stokes work has produced reproducible, independently reviewed results.

## 2. Topology and control-plane separation

- X48 is the single integration and control-plane hub. It owns task manifests, repository integration, result aggregation, and release decisions.
- The X24 machines are compute workers. They execute only tasks admitted by Moana and return immutable, hash-addressed artifacts.
- The intended four-X24 roster is a policy target, not a statement that four worker identities are currently verified. Placeholder machine IDs must remain disabled.
- Worker-to-hub traffic must use private VPC routes. Prefer same-AZ placement where practical; private addressing alone does not guarantee that all inter-AZ transfer charges disappear.
- Do not use public Internet routes for inter-instance artifact transfer. GitHub publication is a separate, explicit integration action from the X48 hub.
- No worker may act as an alternate coordinator or write directly to the shared integration branch.

## 3. Admission and resource budgets

The kernel must treat Moana as the authoritative admission gate. A task starts only after receiving a valid lease for its exact worker, resource budget, input hashes, and code revision.

The current conservative proposal is:

| Limit | Proposed ceiling |
|---|---:|
| Global active research jobs | 2 |
| Active jobs per X24 worker | 1 |
| CPU slots per job | 1 |
| Memory per job | 4 GiB |
| Maximum load per CPU | 0.50 |
| CPU PSI threshold | 5% |
| I/O PSI threshold | 5% |
| Root filesystem use | 85% |
| Minimum available memory | 32 GiB |
| Minimum scratch space | 128 GiB |
| Maximum telemetry age | 15 seconds |

These are strict admission targets for the proposed topology, not evidence that the live fleet currently satisfies them. The latest fleet snapshot reported four active leases against a two-job research cap and no new admissible job. Therefore no new distributed workload should be launched until leases drain and the admission preflight is green.

A task that reaches its CPU, memory, I/O, disk, or time budget must checkpoint and yield. Do not increase concurrency merely because additional CPUs are visible.

## 4. Task manifest and reproducibility

Every job must have a signed or otherwise authenticated manifest containing:

- unique task ID and task type;
- source repository, branch, commit, and code SHA-256;
- immutable input artifact hashes;
- dependency lockfile and compiler/toolchain versions;
- deterministic random seed, if randomness is used;
- CPU, memory, scratch, I/O, and wall-clock budgets;
- checkpoint format and restart compatibility version;
- output schema and expected artifact hashes;
- verification plan and reviewer status.

A worker result is not a theorem. It is an artifact that must be checked, reproduced where feasible, and reviewed before integration.

## 5. Solver and module interface

Use a small, versioned C ABI as the stable boundary between the scheduler, Python orchestration, and Zig modules. Each solver module should expose equivalent operations:

1. report ABI and module version;
2. validate its configuration and input hashes;
3. initialize a task context;
4. execute one bounded step or batch;
5. checkpoint and restore state;
6. emit structured metrics and artifacts;
7. verify its own output invariants;
8. release resources cleanly.

The ABI must be versioned. A module with an unknown ABI version or incompatible checkpoint schema is rejected before execution.

## 6. Python-to-Zig acceleration policy

Python remains the reference implementation for exploration, symbolic derivations, experiment design, and quick numerical tests.

Convert a Python kernel to Zig only when profiling identifies a stable, CPU-bound hot path and a benchmark demonstrates a material benefit. The Zig implementation must be cross-checked against the Python reference on deterministic test vectors, edge cases, and randomized cases.

Use Zig's native ARM64/Graviton code generation first. Python interoperability should use a documented C ABI through an extension module, ctypes, or CFFI. Custom assembly is permitted only after target-CPU features are verified, compiler output is inspected, and benchmarks show a repeatable improvement without changing numerical results.

Do not convert code merely because total host CPU usage is high; first identify whether the bottleneck is algorithmic, memory, I/O, synchronization, or another worker.

## 7. Safe runtime module replacement

"Swap code at runtime" means controlled replacement between task boundaries, not patching instructions inside a running numerical solver.

- Build immutable, versioned modules.
- Verify module signatures, hashes, ABI version, and dependency provenance before loading.
- Drain or checkpoint running jobs before replacing a module.
- Preserve old module versions for rollback and deterministic replay.
- Never load code or certificates from untrusted worker output without validation.
- Keep the Python reference implementation available for differential testing.

## 8. Research module roadmap

The first module is **Navier–Stokes Blow-Up**. Its tasks include profile PDE analysis, certificate reproduction, interval verification, regularity audits, formal theorem checking, and numerical experiments.

Later modules may cover other PDEs, harmonic analysis, dynamical systems, geometry, quantum and classical physics, optimization, and symbolic computation. Each module must define its own mathematical contracts and verification requirements; a generic runtime cannot replace domain-specific proof.

## 9. Proof and result governance

- Keep theorem statements, hypotheses, and proof dependencies explicit.
- Distinguish numerical evidence, conditional lemmas, formalized statements, and independently verified theorems.
- Record failed experiments and counterexamples.
- Require independent review before merging mathematical claims.
- Never mark a result "proved" because a numerical job completed or a module returned success.
- The X48 hub is the only integration point for merging and publishing research branches.

## 10. Deployment gates

The design is not deployable until all of the following hold:

1. the X48 hub identity and private VPC route are confirmed;
2. all four X24 worker identities are authenticated and mapped to actual machine IDs;
3. each worker has verified scratch, memory, CPU, and telemetry configuration;
4. the strict policy patch is applied to the exact pinned Moana release and its tests pass;
5. the active-lease count is within the two-job cap;
6. a low-cost canary job completes, checkpoints, and returns a reproducible artifact;
7. rollback and worker-drain procedures are tested.

**Current status:** design only. The strict-admission branch is pushed for review but its runtime patch has not yet been validated against the pinned Moana source. No worker identities should be enabled and no new distributed jobs should be dispatched on the basis of this document alone.
