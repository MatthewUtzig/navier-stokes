# Moana X24 roster conflict — reconciled status

**Updated:** 2026-12-05 20:10 UTC
**Status:** dispatch disabled; no worker is admitted.

This note supersedes the earlier inventory interpretation in this file. The older statement that three connected ARM64-looking endpoints were X24 candidates was incorrect: architecture alone does not establish the instance family or size.

## 1. Reconciled physical inventory

The read-only identity refresh records:
- X48 coordinator: one i8g.48xlarge host.
- Confirmed X24 compute candidates: two m8gd.24xlarge hosts.
- Other connected ARM64 hosts: one r8gd.16xlarge and one i4g.16xlarge; neither is an X24.
- Additional connected x86 host: one m7i.4xlarge; not an X24 and not an ARM worker.

Thus the four logical slots requested by the user (x24-01 through x24-04) are a desired roster, not proof that four physical X24 workers are connected. Two physical X24 endpoints remain unidentified/unavailable.

## 2. Canonical roster and identity

The canonical x24-coordinator board was not accessible through the current connected tool surface. No signed enrollment binds the two physical X24 candidates to canonical worker IDs. Hostname, private address, architecture, and instance metadata are not substitutes for a signed worker identity.

The policy must continue to require exactly four unique workers, each with:
- role x24-compute;
- architecture aarch64;
- instance type ending in .24xlarge;
- a pinned canonical worker identity and revision;
- signed registration and fresh heartbeat.

The older logical roster that included lanai2, x24-i8g, or an observer/control-plane witness must not be used as a compute roster without a fresh authoritative board decision.

## 3. Network and resource admission

The X48 coordinator and the two confirmed X24 candidates are in separate VPCs. Same-AZ placement does not prove a private route. No current route-table, peering/Transit Gateway, security-group, NACL, private application-handshake, no-NAT/no-IGW data-path, or transfer-cost receipt was verified.

The X48 host has many existing long-running sessions. Its last trustworthy telemetry snapshot recorded high load and I/O pressure above the admission threshold; current remote inspection calls timed out. The two X24 candidates also have existing sessions and point-in-time workloads. These are not signed Moana telemetry receipts.

No direct SSH, ad-hoc wrapper, public/NAT transfer, or ungoverned worker dispatch is permitted as a substitute for Moana admission.

## 4. Current policy

The merged policy hardening requires aarch64 and a .24xlarge instance suffix independently of the signed roster. The example remains dispatch-disabled and approval-disabled, but supports the requested topology: same-VPC traffic is allowed, and cross-VPC traffic is allowed only over VPC peering or Transit Gateway with verified private route, private application handshake, no NAT/IGW data path, public route disabled, same-AZ evidence, and explicit transfer-cost approval. The route has not been verified, so this configuration does not admit any current worker.

The policy evaluator is pure: it does not contact hosts, enroll workers, create leases, or launch tasks. Passing its unit tests does not mean any real worker has been admitted.

## 5. Subagents and Moana Kernel

The current Desktop Commander tool surface exposes no subagent-spawn endpoint. No subagent was spawned or claimed. The Zig Moana Kernel is not installed on the current development host; no runtime was deployed. Keep the kernel as a user-space, versioned, capability-checked plugin runtime until the ABI, digest verification, safe-point swap, rollback, and worker admission paths are implemented and tested.

## 6. Required next steps

1. Restore access to the authoritative x24-coordinator board.
2. Identify or provision the two missing physical X24 instances.
3. Enroll all four with signed worker configurations and fresh heartbeats.
4. Verify same-VPC or approved private inter-VPC routes, no NAT/IGW data path, and transfer cost.
5. Verify scratch mounts, resource telemetry, D-state counts, plugin ABI and kernel digest.
6. Obtain operator approval.
7. Admit one bounded smoke-test task; only expand to two concurrent jobs after successful receipts.

**Decision:** keep dispatch disabled. Continue local mathematical work and source-control updates only. Do not describe the four logical slots as four connected X24 instances.
