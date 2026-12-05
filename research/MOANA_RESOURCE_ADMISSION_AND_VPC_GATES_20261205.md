# Moana Kernel: resource admission and VPC transfer gates

**Status:** implementation-ready policy proposal; not deployed by this document.
**Scope:** X48 coordinator and four X24 research workers.
**Primary workload:** Navier–Stokes profile experiments, exact/interval verification, Lean checks, and independent audits.

## 1. Admission is separate from device reachability

A Desktop Commander connection proves that a remote agent is reachable. It does not prove worker identity, AWS instance identity, VPC membership, AZ placement, available capacity, or authorization to receive a task.

Every worker admission receipt must bind:
- Stable Moana worker ID and Desktop Commander device ID.
- EC2 instance ID obtained from IMDSv2, not inferred from hostname.
- Architecture, vCPU count, memory, private IP, VPC ID, subnet ID and AZ.
- SSH host-key fingerprint and authenticated coordinator identity.
- Private route evidence in both directions, route-table/security-group evidence, and observation timestamp.
- Dedicated worktree, task lease, resource envelope and artifact manifest.

Missing or stale fields mean **not admitted**. A worker can remain online and still be ineligible for computation.

## 2. Conservative resource gates

Sample at admission and every 15 seconds while a task runs. Use effective CPU affinity/cgroup quota rather than nominal instance vCPU count.

Default policy (tunable only by a versioned configuration change):

| Signal | Admit new task | Pause dispatch / throttle |
|---|---:|---:|
| 1-minute load / effective CPUs | <= 0.65 | >= 0.85 |
| CPU PSI some avg10 | < 10% | >= 20% |
| CPU PSI full avg10 | < 1% | >= 5% |
| IO PSI full avg10 | < 1% | >= 2% |
| MemAvailable | >= 20% | < 12% |
| Filesystem free space | >= 15% and >= 20 GiB | < 10% or < 12 GiB |
| Free inodes | >= 10% | < 5% |

Use hysteresis: after a pause, require every admission signal to remain healthy for 3 consecutive samples before resuming. A hard memory/disk threshold pauses new work immediately. Never kill an unrelated process to satisfy an admission gate.

Each worker starts with one CPU-bound lease at a time. Additional leases require measured headroom and an explicit resource reservation. Set task CPU affinity, cgroup CPU quota, memory.max and IO priority where supported. Default background jobs to low CPU and idle IO priority. The coordinator itself reserves capacity for lease renewal, telemetry and artifact validation.

## 3. VPC and AWS transfer-cost gate

Do not infer zero egress cost from RFC1918 addresses or successful ping/SSH.

Before dispatching bulk artifacts:
1. Obtain both instances' IMDSv2 identity documents and verify account, region, instance IDs and AZs.
2. Verify VPC/subnet identity through authenticated AWS control-plane evidence.
3. Inspect route tables and security groups; prove the selected path is private and does not traverse a NAT gateway, internet gateway, transit gateway, peering link or other metered path unexpectedly.
4. For a zero inter-AZ transfer-cost objective, require both endpoints to be in the same AZ and verify the applicable AWS pricing/network path. Same VPC but different AZ is not sufficient.
5. Prefer worker-local execution and transfer only compressed, content-addressed result artifacts to X48.
6. If any evidence is missing, classify the route as **cost unknown** and limit transfer to small control messages.

No task may be dispatched merely because the X24 hostname or private IP looks correct.

## 4. Lease, queue and fairness model

A task lease contains:
- task ID, branch ID, immutable input commit/hash and expected output schema;
- worker admission receipt hash;
- resource envelope and wall-clock deadline;
- lease epoch, owner, heartbeat and expiry;
- idempotency key and artifact destination.

Use one active lease per worker by default. Lease renewal is conditional on healthy telemetry. Expired work is marked abandoned until its artifacts are reconciled; it is not automatically duplicated while the old process may still be running.

Prioritize independent proof audits and small exact-arithmetic checks when CPU/IO pressure is elevated. Defer large spectral searches, full Lean builds and repository repacks under resource pressure. Do not run simultaneous Git garbage collection, repack, large fetch, and certificate build operations on the same volume.

## 5. Artifact movement and repository integration

Workers write only to isolated worktrees and worker-local scratch. Each result is a manifest containing source commit, task ID, toolchain versions, command line, exit status, test log hashes, file hashes and mathematical status (observation / conditional lemma / certified computation / formal theorem).

Transfer artifacts only after completion and hash verification. Prefer a small compressed bundle over syncing an entire checkout. X48 validates the manifest, replays inexpensive checks, reviews the diff and integrates through a dedicated branch and pull request. Never reset, clean or force-push a shared dirty worktree.

## 6. Python-to-Zig acceleration gate

Do not rewrite a Python research program simply because CPU use is high. First profile and identify a stable hot kernel.

A Python kernel is eligible for Zig replacement only if:
- a reproducible benchmark shows it consumes a material share of runtime;
- the mathematical operation and numeric semantics are specified independently;
- a reference Python implementation remains available;
- property tests compare Python and Zig over adversarial and boundary inputs;
- exact rational / interval behavior is preserved where the proof requires it;
- performance improves on the target Graviton CPU after including FFI overhead.

Use Zig/Python interop for the narrow numerical kernel, not wholesale program translation. Custom assembly is a last resort after compiler output and hardware counters show a bottleneck.

## 7. Moana Kernel module lifecycle

Moana Kernel is a user-space, domain-independent research runtime, not an operating-system kernel.

A module manifest records module name, semantic version, ABI version, target triple, source revision, compiler version, build flags, artifact hash, test suite hash and mathematical/numeric contract.

Load a new module into a separate version slot. Route new tasks to it only after ABI and regression checks pass. Drain the old slot and wait for all in-flight calls to finish before unloading. Never overwrite executable code or hot-swap a function pointer while a call is active. Rollback means selecting a previously verified immutable module hash.

Domain-specific plugins (Navier–Stokes, other PDEs, numerical linear algebra, physics) must not alter the scheduler's safety invariants.

## 8. Current fleet disposition (2026-12-05 observation)

The live survey found X48 and three X24 research hosts online. The X48 load average was about 62 on a nominal 96-vCPU host; the two X24 hosts with visible research work had home volumes at approximately 90–91% used; another X24 was occupied by unrelated high-CPU workloads. These are point-in-time observations, not stable capacity guarantees.

Consequently:
- X48 remains the integration/control-plane candidate, but should not receive new large compute jobs until fresh CPU/IO and memory telemetry passes.
- The 90%+ full X24 volumes should not receive new artifact-heavy tasks; reclaim only task-owned scratch after lease and ownership checks.
- The unrelated busy X24 should not be treated as a spare worker.
- Existing long-running work is not to be interrupted merely to make room for this plan.
- Four-worker dispatch remains disabled until all worker identities, private routes, leases and storage budgets are verified.

## 9. Acceptance tests before enabling fleet dispatch

- Missing worker identity or route evidence fails closed.
- A different-AZ route is classified as potentially chargeable, not zero-cost.
- CPU/IO/memory/disk thresholds pause admission and hysteresis resumes only after three healthy samples.
- Duplicate lease epochs cannot publish the same task twice.
- Expired leases cannot overwrite a newer result.
- Artifact hashes and input commit are checked before integration.
- Zig module ABI mismatch, hash mismatch, failed parity test or in-flight unload is rejected.
- A numerical result cannot be promoted to a theorem without its stated proof/certificate obligations.

**Deployment status:** proposal only. Do not enable worker dispatch until the acceptance tests and live identity/route evidence pass.
