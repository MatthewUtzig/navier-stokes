# Moana fleet role reconciliation and admission status

**Date:** 2026-12-05  
**Status:** fail-closed; no x24 jobs or builds dispatched  
**Purpose:** preserve the operator-pinned fleet contract and prevent stale candidate topology from authorizing work.

## 1. Operator-pinned topology

The logical roster is:

| Logical node | Pinned role | Permitted use |
|---|---|---|
| `x24-01` | Conditional compute | Compute only after fresh identity verification and explicit Kūkülü/Moana admission |
| `x24-02` | Observer-only | Read-only observation; never compute or compile |
| `x24-i8g` | Repository observation | Read-only repository inspection; never compute or compile |
| `x24-original` / `sparking-x24-spares` | Control-plane witness | Read-only control-plane witnessing; not a worker |
| `x48` | Main hub | Canonical task/repository coordination and controlled integration |
| `lanai2` | Auxiliary coordinator-compute | Separate auxiliary role; not a member or substitute of the four-x24 roster |

The logical role labels do not prove device identity and do not grant admission. Do not infer a pinned role from an IP hostname, instance shape, CPU count, or a stale local registry.

## 2. Reconciliation findings

The inspected Moana worktree contains an in-progress, uncommitted role registry. Its current mapping assigns `x24-01` to staging and `x24-02` to compute. That conflicts with the operator-pinned mapping above. The in-progress files were left untouched to avoid overwriting another agent's work.

The older `fleet_x48_three_x24_candidate_v1.json` topology also conflicts with the pinned contract: it treats `x24-02` and `x24-i8g` as compute candidates, omits the control-plane witness, and binds its coordinator to a different registered host than the currently designated `x48` main hub. It is a candidate artifact, not an installed or admitted topology.

The live remote inventory showed the main `x48` hub online, but the named pinned x24 registrations were not all online. Several additional IP-named x24-like hosts were reachable, but their mapping to the four logical roles was not attested. A reachable host is not a substitute for a pinned worker.

On the inspected x24 host with the installed Moana/Kūkülü client, the expected worker enrollment configuration was absent. The shared tracker/release path referenced by the repository protocol was also absent on the hosts checked. No verified worker lease or subagent-spawn endpoint was available.

## 3. Admission decision

**No x24 dispatch, compilation, or worker-role reassignment is authorized by this audit.**

The following gates must all be satisfied before any compute task:

1. A fresh, signed identity binding from each logical worker label to its exact remote device and instance identity.
2. The role mapping must match Section 1 exactly.
3. The worker must have a current enrollment/configuration file and a healthy Moana worker service.
4. A fresh, authenticated, fenced admission receipt must identify the same worker and specify CPU, memory, and concurrency limits.
5. Compile jobs must additionally be admitted by Kūkülü and pass through the shared serial MauiMake queue.
6. VPC-only routes between the x48 hub and workers must be verified before moving data; do not route research artifacts through public/NAT paths.
7. The scheduler must enforce per-role activity permissions. Role labels alone never authorize execution.

Until those gates pass, use x48 for bounded, low-priority analysis and repository integration only. x24-02 and x24-i8g remain observers; x24-original remains a witness; lanai2 remains auxiliary and cannot fill the fourth-x24 slot.

## 4. Research execution during this session

The mathematical regression checks were run on one pinned x48 CPU core at low priority. No heavy numerical search, compilation, or worker dispatch was started. No Python hot path was found that justified a Zig rewrite, and no custom assembly was introduced. This avoids adding unmeasured complexity or overloading the fleet while worker admission is unresolved.

No subagent spawning action was exposed by the connected tool surface, so no subagent jobs were claimed or dispatched.

## 5. Moana Kernel roadmap

The proposed **Moana Kernel** is a future general-purpose research runtime, not a prerequisite for the current Navier–Stokes proof work.

Recommended staged design:

1. Keep the control plane small and stable; define a versioned, typed module ABI for task inputs, outputs, capabilities, resource budgets, and checkpoints.
2. Keep Python as the orchestration and rapid-prototyping layer. Move only profiled CPU-bound kernels to Zig.
3. Build Graviton targets for AArch64 first, using portable Zig and NEON where benchmarks justify it. Add handwritten assembly only after profiling demonstrates a material bottleneck.
4. Require each module manifest to include its ABI version, target architecture, content hash, signature, resource limits, and deterministic test vectors.
5. Permit hot-swapping only after signature verification, ABI checks, resource admission, health tests, checkpoint compatibility, and a tested rollback path. Use an atomic dispatch-table/module-handle swap; never replace running code blindly.
6. Keep modules isolated by capability and resource budget so a future mathematics/physics workload cannot destabilize the Navier–Stokes research runtime.
7. Defer generalized multi-domain expansion until the primary Navier–Stokes proof chain has been independently audited.

## 6. Next actions

- Reconcile the in-progress Moana role registry with the operator-pinned roster without overwriting concurrent work.
- Restore/verify the shared Moana tracker and release runtime.
- Obtain signed device-to-role bindings for all four x24 labels.
- Enroll only `x24-01` as conditional compute; keep the other three pinned roles non-compute.
- Verify Kūkülü admission and VPC-only transfer before the first bounded task.
- Record the resulting worker and research status in the shared tracker/AvenueMaxx when those authorized surfaces are available.

This note is an operational audit and fail-closed handoff. It does not modify installed worker configuration, grant admission, or claim that the Moana Kernel has been implemented.
