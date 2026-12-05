# Moana four-X24 identity refresh — 2026-12-05 19:20 UTC

**Purpose:** reconcile the current user instruction for four X24 workers with read-only EC2 identity observations and strengthen Moana admission so non-X24 or non-ARM hosts cannot be silently admitted.

**Decision:** dispatch remains disabled. No worker was enrolled, no subagent was spawned, no private inter-VPC transfer was attempted, and no large workload was launched.

## 1. IMDSv2 identity observations

Read-only IMDSv2 metadata identified the currently connected EC2 endpoints:

| Connected endpoint | Instance type | vCPU | VPC group | AZ | X24 classification |
|---|---|---:|---|---|---|
| **gary-i8g48** (OS host **ip-10-75-48-74**) | **i8g.48xlarge** | 192 | A | **us-east-2b** | X48 hub |
| **ip-10-74-16-24** | **m8gd.24xlarge** | 96 | B | **us-east-2b** | X24 candidate |
| **ip-10-74-16-152** | **m8gd.24xlarge** | 96 | B | **us-east-2b** | X24 candidate |
| **ip-10-74-16-123** | **r8gd.16xlarge** | 64 | B | **us-east-2b** | Not X24 |
| **ip-10-75-48-125** | **i4g.16xlarge** | 64 | A | **us-east-2b** | Not X24 |
| **lanai2** | **m7i.4xlarge** | 16 | C | **us-east-2a** | Not X24; x86_64 |

VPC groups A and B are distinct. The X48 hub is in A; the two confirmed m8gd.24xlarge X24 candidates and the r8gd.16xlarge candidate are in B. The i4g.16xlarge secondary is in A. lanai2 is in C.

This confirms only **two** currently connected physical **.24xlarge** endpoints. The r8gd.16xlarge, i4g.16xlarge, and m7i.4xlarge hosts are not substitutes for the other two X24 workers.

No instance IDs, metadata tokens, or credentials are stored in this note.

## 2. Current logical roster and policy interpretation

The latest user instruction for this research explicitly requests four X24 instances. The Navier–Stokes Moana policy template therefore uses four logical slots **x24-01** through **x24-04**, each requiring:

- role **x24-compute**;
- architecture **aarch64**;
- instance-type suffix **.24xlarge**;
- a unique canonical worker identity in the signed roster.

The earlier logical candidate list that included lanai2 is not sufficient evidence that lanai2 is a physical X24. Its live metadata identifies it as m7i.4xlarge, x86_64. Do not bind it to an X24 slot under this policy.

The two m8gd.24xlarge endpoints are not yet mapped to canonical worker IDs by a signed enrollment. Their hostnames and IMDSv2 instance types do not establish a worker identity.

## 3. Moana admission hardening

The module research/moana_admission.py now fails closed unless the policy pins both:

- required_worker_architecture;
- required_worker_instance_type_suffix.

The example policy sets these to aarch64 and .24xlarge. This is an additional check beyond matching the signed worker roster: a mistaken or stale roster cannot turn an r8gd.16xlarge, i4g.16xlarge, or x86_64 host into an X24 Graviton worker.

Regression tests now cover:
- a non-24xlarge instance rejected even when the roster is changed to match it;
- an x86_64 worker rejected even when the roster is changed to match it;
- missing architecture/size requirements;
- malformed instance-size suffixes.

The template remains dispatch_enabled=false, operator_approval=false, and requires all four workers. This change does not enroll workers or enable dispatch.

## 4. Resource and process observations

At the latest bounded host snapshot:

- X48 gary-i8g48 has many existing long-running terminal sessions, including sessions measured in hours. The last trustworthy X48 telemetry record (11:23 UTC) reported load average 110.93/111.49/102.92 on 192 logical CPUs and I/O PSI above the admission threshold. X48 remains coordination-only; do not add simulations, builds, or large scans.
- ip-10-74-16-24 reported load 8.08 on 96 CPUs and had five existing terminal sessions. It is not admitted.
- ip-10-74-16-152 reported load 11.93 on 96 CPUs and had two existing terminal sessions. It is not admitted.
- ip-10-74-16-123 reported load 6.57 on 64 CPUs and approximately 470 GiB available memory. It is an r8gd.16xlarge development endpoint, not an X24 worker. The current mathematical branch and low-footprint tests are being run locally here only.

These are diagnostic snapshots, not signed Moana telemetry receipts. Existing sessions were not interrupted.

## 5. Network and dispatch gates

- X48 is in VPC A; the two confirmed X24 candidates are in VPC B.
- Same availability zone does not prove a private X48↔X24 route.
- No current route-table, peering/Transit Gateway, security-group, NACL, DNS, flow-log, private application-handshake, or transfer-cost receipt was verified.
- No signed worker config, canonical instance-ID binding, fresh heartbeat, fenced lease, persistent scratch receipt, or scheduler admission receipt was available.
- The current Desktop Commander tool surface exposes no verified subagent-spawn endpoint.

Therefore:
- no X24 work was dispatched;
- no direct SSH or ad-hoc worker wrapper was substituted for Moana;
- no bulk artifact was transferred between VPCs;
- no public/NAT path was used for worker synchronization.

Small source-control updates to GitHub are separate from inter-instance artifact transfer.

## 6. Next deployment requirements

1. Provision or identify the two missing physical X24 instances.
2. Bind all four physical endpoints to x24-01 through x24-04 using the authenticated control plane.
3. Enroll each with a signed worker configuration and fresh heartbeat.
4. Verify architecture, .24xlarge instance type, private application handshake, VPC route, transfer cost, scratch, PSI, memory, load, and D-state limits.
5. Restore/verify the approved Moana coordinator and worker runtime.
6. Obtain operator approval and independent admission receipts before a single-worker smoke test.
7. Start with a two-worker active cap and expand only after all four identities and resource envelopes are verified.

**Bottom line:** the Moana policy is now stricter about actual X24/ARM identity, but the connected fleet currently exposes only two physical X24 candidates. Dispatch remains disabled until the remaining identities and all network/security/resource gates are independently verified.



## 20:10 UTC policy-topology update

The fail-closed example policy now supports the requested X48/X24 split-VPC topology without permitting public or NAT fallback: same-VPC paths remain allowed, and cross-VPC paths are limited to VPC peering or Transit Gateway with private-route, private application-handshake, no-NAT/IGW, public-route-disabled, same-AZ, and explicit transfer-cost evidence. The example still has dispatch and operator approval disabled, an empty unattested worker roster, and no kernel digest. No route receipt was verified and no worker was admitted.
