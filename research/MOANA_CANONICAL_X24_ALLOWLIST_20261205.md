# Canonical X24 identity roster and enrollment gate — current status

**Updated:** 2026-12-05 20:10 UTC
**Status:** four logical X24 slots requested; only two physical X24 candidates identified; no worker admitted; dispatch disabled.

## 1. Required logical compute roster

The current research policy requires exactly four unique logical worker IDs:

- `x24-01`
- `x24-02`
- `x24-03`
- `x24-04`

Each must be independently enrolled as role `x24-compute`, architecture `aarch64`, and an EC2 instance type ending in `.24xlarge`. Each identity must be pinned to a signed canonical roster revision. These four names are required slots, not evidence that four physical workers are connected.

The older candidate roster containing `x24-i8g`, `lanai2`, or observer/control-plane aliases is superseded. Do not map those labels into the four compute slots.

## 2. Reconciled physical inventory

The read-only identity refresh identified:
- two physical `m8gd.24xlarge` X24 candidates;
- one `r8gd.16xlarge` host, not an X24;
- one `i4g.16xlarge` host, not an X24;
- one `m7i.4xlarge` x86_64 host, not an X24;
- one `i8g.48xlarge` X48 coordinator.

Only the two m8gd.24xlarge endpoints qualify by observed instance type and architecture. Neither is yet cryptographically bound to a canonical worker ID by signed enrollment. Two additional physical X24 instances remain to be identified or provisioned.

## 3. Private network policy

The X48 coordinator and the two confirmed X24 candidates are in separate VPCs. The example policy is configured to support:
- same-VPC private paths; or
- cross-VPC VPC peering or Transit Gateway paths, only with explicit evidence and transfer-cost approval.

Every cross-VPC worker receipt must prove a private route, private application handshake, no NAT/IGW data path, public route disabled, same-AZ placement, and explicit transfer-cost approval. The policy evaluator rejects any other cross-VPC path. No current route or cost receipt has been verified, so no worker is admitted.

## 4. Fail-closed admission settings

The checked-in example remains `dispatch_enabled=false` and `operator_approval=false`. It requires all four workers, pins `aarch64` and `.24xlarge`, caps the fleet at two concurrent jobs and one job per worker, and requires fresh signed heartbeat, identity/roster attestation, persistent scratch, ABI/kernel digests, and resource telemetry.

`moana_admission.py` is a pure policy evaluator. It does not contact machines, verify cryptographic signatures, enroll workers, acquire leases, transfer artifacts, or launch jobs. Trusted control-plane receipts are still required.

## 5. Deployment blockers

1. Restore access to the authoritative x24-coordinator board.
2. Identify or provision the two missing physical X24 instances.
3. Enroll all four with signed configurations, pinned identity and fresh heartbeats.
4. Verify private VPC routes, security controls, application handshakes and transfer costs.
5. Verify persistent scratch, current telemetry, plugin ABI and kernel digest.
6. Obtain operator approval and independent admission receipts.
7. Start with one bounded smoke test; expand only within the two-job cap.

**Decision:** retain the four-slot policy, but dispatch remains disabled. No host is promoted based on hostname, IP address, architecture alone, or a stale roster.
