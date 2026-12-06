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


## 10. Live fleet revalidation (2026-12-06 07:14 UTC)

Read-only observations only; this section is not an admission receipt.

### Logical roster and EC2 classes

The connected inventory and prior IMDSv2 readbacks show a heterogeneous four-slot pool:
- X24-1: r8gd.16xlarge;
- X24-2: m8gd.24xlarge;
- X24-3: m8gd.24xlarge;
- X24-4: i4g.16xlarge.

Only X24-2 and X24-3 are actual 24xlarge EC2 classes. The true X48 coordinator is gary-i8g48 (i8g.48xlarge); the i4g.16xlarge endpoint is a separate logical worker slot, not the coordinator. Existing comments and template role labels are not yet reconciled into a signed active roster. Until that is done, treat the four endpoints as heterogeneous roles, not four compute workers; retain the stricter one-conditional-compute-worker ceiling from the role-policy review.

### Resource gate observations

- X48: 192 visible CPUs; load average 136.48 at the initial sample; CPU PSI low; IO PSI full 5.5%; the observed /srv/x48 filesystem was 91% used. A prior read-only check found /dev/shm full, and a prior attempt to create a scoped directory on /mnt/voltmp returned EACCES. Neither /dev/shm capacity nor scratch writeability was freshly cleared in this session, so both remain explicit blockers.
- X24-3 (m8gd.24xlarge): root filesystem 96% used with about 1.5 GiB free; IO PSI full 57.25%.
- X24-2 (m8gd.24xlarge): home filesystem 100% used with about 2.6 GiB free; IO PSI full 38.81%.
- X24-1 (r8gd.16xlarge): root/home filesystems were full, with about 113 MiB free.
- X24-4 (i4g.16xlarge): home filesystem was full and root was about 95% used.

No process was killed, no scratch was deleted, and no worker was admitted.

### Network and transfer gate

IMDSv2 confirms the X48 and the three worker-pool endpoints X24-1/2/3 are in different VPCs; those three worker endpoints share a VPC. X24-4 is in the hub-side VPC. The reported AZ name is us-east-2b, but physical AZ-ID equality is not verified for every endpoint. AWS CLI/control-plane route-table and peering evidence was unavailable. A host route lookup traversed a gateway and is not proof of a private-only, non-metered path. Keep X48-to-worker-pool bulk transfer classified as cost/route unknown; do not transfer solver states or large artifacts.

### Fail-closed disposition

- Zero worker slots are admitted for new compute. In particular, neither m8gd.24xlarge passes the current IO/disk gates.
- X48 is coordination-only; its current IO/disk state and unresolved /dev/shm/scratch-writeability gates block new heavy jobs.
- The worker-role count, compute eligibility, physical AZ IDs, reciprocal route evidence, and per-mount scratch budgets must be reconciled before any lease.
- Resource receipts must report root, home/repository, designated scratch, /dev/shm, and free inodes separately. Missing or stale mount telemetry is HOLD; zero /dev/shm free bytes or an unwritable required scratch path is a hard block.
- No Moana lease was issued, no subagent was dispatched, no new compute job was started, and no cross-VPC data was transferred.

This section records a temporary fleet state. It does not enable dispatch or change runtime configuration.


## 11. Admission-gate implementation audit (2026-12-06)

A read-only review of the open Moana fleet-gate implementation branch found useful fail-closed policy code, but not a deployable or fully evidenced fleet admission path:

- The role enum defines x24-01 (conditional compute), x24-02 (observer-only), x24-i8g (repository observation), and x24-original (control-plane witness). These are role labels, not a signed mapping to the four current EC2 identities.
- The candidate objects receive expected identities from a caller. The tests use synthetic instance IDs, VPCs, subnets and private IPs. No signed active worker-roster manifest was found in the reviewed package.
- The resource probe accepts one scratch path and reports one scratch-free-space number. It does not independently enumerate root, home/repository, designated scratch, /dev/shm, mount writeability, or free inodes. It therefore cannot yet detect all blockers observed in section 10.
- The dispatch evidence contains a caller-supplied private_route_verified boolean. The reviewed package does not include a complete authenticated route-table/peering evidence provider or signature-verification path.
- Kūkülü admission and serial-build readiness are also supplied as booleans by external providers. Production scheduler integration, lease receipt/heartbeat, signed route evidence, and artifact-transfer authorization remain separate requirements.

Accordingly, the implementation branch is useful scaffolding but must remain unmerged/un-deployed until the pinned roster is signed, evidence providers are implemented and tested, the per-mount probe is expanded, and a scheduler integration test proves that missing or stale evidence never invokes the dispatcher. Do not promote the current boolean adapter into production authorization.
