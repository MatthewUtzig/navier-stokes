# Moana Kernel: four-X24 admission and task-boundary execution plan

**Date:** 2026-12-06  
**Purpose:** make Moana safe for distributed Navier–Stokes research across the X24 fleet, with X48 as a control hub only after route validation.  
**Status:** design/update plan; not a deployed worker runtime.

## 1. Observed topology

Three X24 nodes are currently connected and share the same VPC/subnet (10.74.16.0/24). X48 is in a different VPC/subnet (10.75.48.64/26). The fourth canonical X24 identity is not present in the current device list.

X24-to-X24 routes are direct on the local subnet. X24-to-X48 and X48-to-X24 guest routes pass through their respective VPC gateways. Guest routing does not reveal whether the AWS route target is VPC peering, Transit Gateway, NAT, or another path. Until the route-table target is verified, the X48↔X24 data plane must remain disabled.

## 2. Separate control plane and data plane

### Control plane

May carry low-volume task metadata, commit identifiers, worker health summaries and signed receipts. It must never assume that a GitHub connection proves a private AWS route.

### Data plane

- X24-to-X24: permit only after same-subnet peer identity verification and per-task lease issuance.
- X24-to-X48: disabled until a signed route receipt proves the exact private path and no NAT/IGW fallback.
- Never stage large artifacts on a node whose selected scratch mount is full or whose cgroup/PSI telemetry is incomplete.

## 3. Worker admission state machine

Use explicit states:

1. DISCOVERED — machine appears in the device inventory.
2. IDENTIFIED — owner-signed role, stable instance ID, boot nonce and host key verified.
3. NETWORK_ATTESTED — VPC, subnet, route-table ID, route target, security groups and NACLs bound to a signed observation.
4. RESOURCE_ATTESTED — two fresh snapshots prove mount identity/free bytes/inodes, cgroup CPU quota/cpuset, memory/PID headroom and PSI.
5. LEASED — task-bound signed lease, expiry, fencing token, input commit and output destination recorded.
6. RUNNING — unprivileged cgroup-limited worker executes exactly one admitted task.
7. CHECKPOINTED — immutable output hashes, logs, test receipts and mathematical assumptions recorded.
8. RELEASED — CPU/memory/I/O reservation and lease explicitly released.
9. QUARANTINED — any identity, network, mount, cgroup, resource or receipt mismatch.

No state may be skipped. Reachability alone never implies admission.

## 4. Resource gates

The read-only preflight added in PR #945 and extended in PR #959 supplies the initial telemetry. Production admission must enforce:
- resolve the actual mount for repository, scratch, /tmp and /dev/shm independently;
- minimum free bytes and free inodes on every destination mount;
- cgroup v2 CPU quota and effective cpuset visibility;
- memory.current/max and pids.current/max;
- CPU, memory and I/O PSI over two monotonic samples;
- active-task count and a per-host reservation ceiling;
- no concurrent heavy tasks on a host with high I/O PSI or insufficient disk headroom.

Current blockers:
- X24-152: /home is full; cgroup CPU quota/cpuset telemetry is missing.
- X24-24: high I/O PSI and low root free space.
- X24-123: earlier root/home snapshot essentially full.
- X48: /home nearly full and /dev/shm full, despite free root space.

The observer is not an admission authority and intentionally does not dispatch.

## 5. VPC and route attestation

A production route receipt must bind:
- source and destination instance IDs and boot nonces;
- source/destination VPC and subnet IDs;
- route-table IDs and the selected route target;
- explicit VPC peering or Transit Gateway identity where used;
- security-group and NACL path;
- explicit evidence that no NAT gateway, internet gateway or public-IP path is selected;
- observation timestamp, signer and expiry.

IMDSv2 and ip route get are useful observations but are not signed route attestations. Do not infer no-egress from RFC1918 addressing alone.

## 6. Task manifest and Moana Kernel plugins

Each task should have an immutable manifest:
- task ID and parent research branch;
- mathematical question and exact assumptions;
- worker capability requirements;
- toolchain/compiler versions;
- CPU, memory, PID and wall-time budgets;
- input commit/artifact hashes;
- expected outputs, tests and proof obligations;
- checkpoint interval and cancellation/fencing policy.

The Moana Kernel plugin registry should be typed and versioned. Plugins are loaded only at task boundaries. A running solver must never have executable code pointers, JIT pages or kernel modules hot-patched underneath it. A task can checkpoint, release its lease, load a different verified plugin, and start a new task with a new manifest.

## 7. Python, Zig and assembly policy

Do not convert code based solely on a single 100% process reading. First profile the actual research hot path and distinguish CPU, memory, I/O and network bottlenecks.

- Keep Python for exploration, symbolic manipulation, test orchestration and fast hypothesis search.
- Port stable numeric kernels to Zig only when profiling shows sustained CPU-bound work and differential tests preserve numerical semantics.
- Use Python/Zig interop for orchestration and validated kernels.
- Use Graviton/AArch64 assembly only after benchmarking the Zig kernel and proving correctness across architectures.
- No custom runtime kernel/module swapping is required for the current research; use a task-boundary plugin loader instead.

At this audit, lean, lake and zig were not found on X24-152, X24-24 or X48. Do not install large toolchains onto full mounts; provision a dedicated verified toolchain volume first.

## 8. Immediate rollout sequence

1. Keep all heavy compute disabled while resource and identity blockers remain.
2. Reclaim/expand /home on X24-152 and X48; restore safe /dev/shm capacity on X48.
3. Reduce I/O pressure and restore scratch headroom on X24-24; reclaim/expand X24-123 storage.
4. Connect and attest the fourth canonical X24 identity.
5. Establish signed worker boot identities and leases for all four X24 roles.
6. Verify X24 same-subnet direct routes with peer identity before any task payload.
7. Have the AWS owner inspect route tables for both VPCs and issue a signed private-route receipt before enabling X48↔X24 data movement.
8. Deploy the resource gate in observer mode, then dry-run lease/reservation/release with no solver workload.
9. Start with one low-cost CPU-capped numerical validation task; expand only after receipts and resource snapshots pass.
10. Add a verified plugin registry and task-boundary Python/Zig execution once toolchains and differential tests are provisioned.

## 9. Current safety boundary

No worker dispatch, large artifact transfer, X48↔X24 payload movement, runtime code patching, Zig port or custom assembly was performed in this session. This plan is an implementation contract for the next Moana deployment slice, not a claim that the runtime is already deployed.
