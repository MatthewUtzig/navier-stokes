# Moana fleet integration: verified topology and safe execution plan

**Survey date:** 2026-12-05
**Purpose:** Correct the worker-role map, prevent accidental cross-VPC data movement, and define the admission and plugin-runtime contracts needed before distributing Navier–Stokes research.

## 1. Executive status

The user's current directive designates the actual i8g.48xlarge as the X48 coordination hub. An EC2 Instance Metadata Service v2 inspection confirmed that the X48 hub is an i8g.48xlarge-class machine with 192 vCPUs.

The same metadata inspection found that several connected hosts previously described informally as X24 workers are not all 24xlarge instances:
- one candidate is an m8gd.24xlarge;
- another is an r8gd.16xlarge;
- a third is an i4g.16xlarge;
- one additional candidate still needs an authenticated identity check.

Therefore the current connected-device inventory does **not** yet establish four authenticated X24 workers. Moana must not silently treat host aliases as proof of instance type or role.

The X48 and the confirmed m8gd.24xlarge are in different VPCs, although they are in the same availability zone. A private route and a no-cost transfer path have not been established by this survey. No bulk artifact transfer between those VPCs is authorized by this document.

## 2. Sanitized identity ledger

Operational identifiers (private IPs, instance IDs, VPC IDs, subnet IDs, and hostnames) are intentionally omitted from this public repository note. The private operator inventory should retain those values.

| Logical role | Metadata-confirmed instance class | VPC relationship | Enrollment status |
|---|---|---|---|
| X48 coordinator | i8g.48xlarge, 192 vCPUs | VPC-A | User-designated hub; compute admission is health-gated |
| X24 candidate A | m8gd.24xlarge, 96 vCPUs | VPC-B | Instance class confirmed; worker admission still requires fresh health and signed enrollment |
| Candidate B | r8gd.16xlarge, 64 vCPUs | VPC-B | Not an X24; do not assign an X24 role |
| Candidate C | i4g.16xlarge, 64 vCPUs | VPC-A | Not an X24; do not assign an X24 role |
| Candidate D | Not verified in this survey | Unknown | Do not enroll or dispatch until IMDSv2 identity is checked |

The X48-to-X24 relationship is cross-VPC, not same-VPC. Same availability zone does not by itself prove a route, a security-group path, or zero data-transfer charges. The private route and AWS billing classification must be verified independently.

## 3. Moana execution readiness

This survey did not establish a running, authenticated Moana scheduler with four signed X24 worker registrations. The v93 admission-guard work is a validation and policy layer; it must not be represented as a deployed worker fleet unless the scheduler, agent, signed enrollment records, task leases, and heartbeat path are actually present and verified.

The current chat tool surface provides authorized remote terminal/file operations, but no direct Moana subagent-dispatch action. No subagents are claimed to have been spawned. Do not simulate worker delegation by launching uncoordinated long-running shell jobs on unverified hosts.

### Required worker enrollment record

Each worker must present a signed record containing:
- EC2 instance ID and instance type, read from IMDSv2;
- architecture, region, availability zone, and VPC identity;
- declared logical role and allowlisted instance class;
- agent version and pinned toolchain versions;
- scratch capacity and memory limits;
- supported task classes and resource budgets;
- public key or workload identity used to authenticate task leases.

The scheduler must reject an alias-only identity, a role/type mismatch, an expired enrollment, an invalid signature, or an unverified VPC route.

## 4. Admission and load-shedding policy

Use separate admission tiers rather than a single broad worker pool.

### Light validation jobs

- At least 10 GiB of verified scratch space.
- CPU utilization below 70% over the admission window.
- I/O PSI below 5% average over the short window.
- No more than two D-state processes.
- At least 20% memory headroom.
- No duplicate task lease or conflicting heavy process.

### Heavy spectral, interval-arithmetic, and certificate jobs

- At least 128 GiB of verified scratch space.
- At least 25% memory headroom after estimated peak allocation.
- CPU utilization below 60% at admission.
- I/O PSI below 3% average over the short window.
- No more than one D-state process.
- A unique lease and an explicit task memory/CPU budget.

### X48 hub policy

The X48 is the coordination and aggregation hub by user instruction. It is not automatically a compute worker. If I/O pressure or D-state saturation rises, keep it to low-I/O coordination, manifests, and small source diffs. Do not run bulk decompilation, large spectral jobs, or mass artifact extraction on a saturated hub.

Every admission decision must record the observed metrics and the reason for accept/reject. Recheck metrics before dispatch and periodically during execution. If a worker crosses a threshold, stop new leases and allow safe checkpointing before rescheduling.

## 5. VPC-only transport contract

Before any X24-to-X48 bulk transfer:

1. Confirm the source and destination IMDSv2 VPC and subnet identities.
2. Verify the specific private route (peering, Transit Gateway, or another approved private path).
3. Verify security-group and network ACL rules for the exact transport.
4. Verify AWS data-transfer pricing for the actual path and availability zones.
5. Run a small signed connectivity probe before moving any research data.
6. Record transfer bytes, hashes, source commit, destination receipt, and task lease.

Do not infer that traffic is free merely because it uses RFC1918 addresses or remains within one region. Until route and billing are confirmed, use GitHub for small source changes and manifests only; do not copy large datasets or build artifacts across the VPC boundary.

For future bulk data, prefer an approved VPC endpoint or an explicitly costed private storage/compute path. Never fall back silently to public internet transfer.

## 6. Moana Kernel: safe modular research runtime

“Moana Kernel” should be an **application-level research execution runtime**, not a replacement Linux kernel and not a self-modifying privileged process. Its purpose is to let the Navier–Stokes programme later branch into other mathematics and physics workloads without weakening reproducibility or worker isolation.

### Layered architecture

1. **Coordinator:** Python control plane for task planning, admission, leases, manifests, and result aggregation.
2. **Reference implementation:** Python/NumPy/SciPy or exact-arithmetic reference code for exploration and correctness.
3. **Compute plugins:** versioned Zig modules behind a stable C ABI or a WASM boundary. Python calls validated plugins through a narrow FFI.
4. **Worker agent:** verifies signed task manifests, applies CPU/memory/scratch limits, records metrics, and writes content-addressed outputs.
5. **Evidence store:** immutable input/output hashes, compiler and dependency versions, test vectors, logs, and mathematical proof receipts.

### Zig and Graviton policy

- Keep exploratory search in Python until profiling identifies a stable CPU hotspot.
- Port only the measured hotspot to Zig; preserve the Python implementation as the reference oracle.
- Pin the Zig compiler and target AArch64/Graviton explicitly.
- Start with portable Zig vectorization and compiler-generated NEON/SVE where supported.
- Use custom assembly only when profiling demonstrates a material benefit and differential tests prove bit-for-bit or rigorously bounded agreement.
- Keep Python/Zig boundaries small, typed, and versioned.

### Runtime module replacement

Hot-swap plugin versions only at task boundaries:
- stop accepting leases for the old version;
- checkpoint and close active tasks;
- verify the new plugin hash, ABI version, signature, and regression suite;
- atomically switch the worker manifest;
- resume with a new task lease.

Do not live-patch executable pages, replace the operating-system kernel, or allow arbitrary worker code to mutate the coordinator. This provides the requested modular runtime without sacrificing process isolation or reproducibility.

## 7. Immediate next steps

1. Authenticate the remaining candidate hosts with IMDSv2 and reconcile the expected four-X24 roster.
2. Verify the private X24-to-X48 route and actual AWS billing treatment before moving large artifacts.
3. Confirm the Moana scheduler and worker-agent installation, then enroll workers using signed manifests.
4. Re-run the load/scratch admission probe on every worker; do not dispatch on stale measurements.
5. Start with one low-resource validation task and verify its lease, heartbeat, output hash, and receipt end to end.
6. Only then expand to parallel profile, spectral, interval-arithmetic, and regularity workstreams.

**Current decision:** X48 is the designated hub; no four-X24 fleet is yet authenticated; no cross-VPC bulk transfer and no worker dispatch are claimed. The mathematical objective remains rigorous unforced three-dimensional Navier–Stokes blow-up from smooth finite-energy data.


## 8. Admission implementation update — 2026-12-05

The four-slot Moana preflight now requires worker and hub region/AZ equality in addition to the existing same-VPC/private-IP checks. Each worker must carry a route-receipt SHA-256 and attest bidirectional direct private-IP reachability, same VPC/region/AZ, no cross-VPC/NAT/internet-gateway/cross-AZ/cross-region/public-IP path, and zero estimated egress cost per GB. Missing or malformed evidence fails closed. The digest is shape-checked only: this pure preflight does not authenticate the receipt, inspect AWS route tables, or establish billing treatment. The trusted control plane must verify those facts before a fenced lease.

The live integration inventory reports that the designated X48 hub and the confirmed m8gd.24xlarge candidate are in different VPCs. Cross-VPC traffic remains prohibited; no private route or zero-cost path is established. Therefore the new policy intentionally blocks that candidate until topology and transfer-cost evidence are independently verified. The canonical four-worker roster is not authenticated, and no worker dispatch is enabled.

Validation: `moana.tests.test_admission` passes 45/45 under normal Python, `-O`, and `-OO`. The example manifest continues to produce zero eligible workers, zero admitted workers, and `dispatch_permitted=false`. The resource gate also requires CPU/I/O PSI, D-state, root-disk, and verified-scratch limits; the current sample fails those gates on all three reachable endpoints.



## 9. Live resource recheck — 2026-12-05 21:46 UTC

A read-only sample was collected from the three currently reachable ARM64-looking candidate endpoints. These endpoint labels are not canonical worker identities, and the measurements are not signed worker attestations.

| Reachable endpoint | Logical CPUs | Load 1m / 5m / 15m | CPU PSI some avg10 | I/O PSI some / full avg10 | D-state | Root disk used | Separate data volume |
|---|---:|---:|---:|---:|---:|---:|---:|
| Endpoint A | 64 | 19.59 / 18.04 / 15.80 | 0.00% | 4.06% / 3.96% | 3 | 89% | /home 73% used |
| Endpoint B | 96 | 13.25 / 29.74 / 31.81 | 0.00% | 6.28% / 6.26% | 1 | 86% | /home and /srv/x24-3 71% used |
| Endpoint C | 96 | 8.63 / 10.08 / 9.85 | 0.00% | 0.00% / 0.00% | 0 | 95% | /home and /voltmp 73% used |

The live Moana resource gate added to this branch requires CPU PSI some-avg10 <= 5%, I/O PSI some/full-avg10 <= 5%, zero D-state processes, root filesystem usage <= 85%, and at least 32 GiB of independently verified persistent scratch on both hub and workers. Unknown values deny admission.

Under that gate, all three reachable endpoints fail at least the root-filesystem threshold. Endpoint A also has three D-state processes; Endpoint B exceeds the I/O PSI threshold and has one D-state process. Endpoint C passes those sampled pressure checks but has 95% root-disk usage. The separate /home and /srv/x24-3 or /voltmp capacity readings are not by themselves a scratch-volume identity/mount attestation.

X48 was not re-sampled at this time because remote filesystem operations on the coordinator were responding slowly. Its last recorded 10:59 UTC observation showed load 92.70 on 192 logical CPUs, I/O PSI some/full 11.66% / 9.23%, 56 D-state processes, and 93% use of /srv/x48. Treat that as stale, not current telemetry; retain X48 as low-I/O coordinator-only until a fresh sample passes.

An additional reachable endpoint remains an unverified role and is not counted as a worker. Prior metadata work established that the connected candidates are not four identical X24 instances: only one candidate was confirmed as an m8gd.24xlarge; other candidates were r8gd.16xlarge and i4g.16xlarge, with one identity unresolved. Do not map an endpoint to a canonical X24 slot without IMDSv2 and signed enrollment evidence.

**Decision remains dispatch disabled.** No worker identity, signed heartbeat, same-VPC/AZ route receipt, transfer-cost attestation, scratch-volume identity, or operator approval was created by this sample. No task was dispatched and no bulk artifact was transferred.
