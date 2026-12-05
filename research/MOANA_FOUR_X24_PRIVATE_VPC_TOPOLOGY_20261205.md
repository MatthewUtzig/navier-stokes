# Moana four-X24 worker pool with separate X48 hub VPC

**Snapshot:** 2026-12-05 (live resource sample and policy review during this session)
**Status:** policy and tests updated; live dispatch remains disabled.

## Intended topology

- X48 is the coordinator, task ledger, review/merge hub, and artifact registry. It is not counted as a compute worker.
- Four X24 workers form one worker pool and must share one verified worker VPC.
- X48 may be in a separate hub VPC. Worker-to-worker bulk data stays inside the worker VPC; X48-to-worker data/control links use only an explicitly verified private inter-VPC route.
- Public IP, Internet Gateway, NAT, and public object-storage fallbacks are forbidden.
- A private VPC route does not imply zero AWS transfer charges. Record same-AZ/cross-AZ, peering, Transit Gateway, and region costs before approving any bulk transfer.

## Admission invariants

1. The policy requires exactly four unique worker IDs with role `x24-compute`, a pinned roster revision, a canonical roster digest, and a verified roster attestation.
2. `worker_pool_vpc_id` is mandatory. Every one of the four roster entries must carry exactly that VPC ID; a mixed-VPC worker pool is rejected before assignment.
3. The coordinator may be in a different VPC. The example policy sets `require_same_vpc=false` but leaves `allow_cross_vpc_private_sync=false`, so cross-VPC work remains blocked by default.
4. Enabling cross-VPC sync requires an allowed private path (`vpc_peering` or `transit_gateway`), private-route verification, private application handshake, explicit transfer-cost-path verification, explicit cross-VPC transfer-cost approval, `no_nat_or_igw_data_path=true`, and `public_route_used=false` on every worker.
5. The same-availability-zone requirement remains mandatory. Cross-AZ admission is rejected until a separate cost policy is implemented and tested.
6. Every worker must pass identity, signed-heartbeat freshness, persistent-scratch identity, resource telemetry, plugin ABI, kernel digest, and per-worker CPU/job limits. One unhealthy worker blocks the whole four-worker plan; partial dispatch is not allowed.
7. The planner caps the pool at two concurrent jobs, one job per worker, and two CPU slots per worker. The X48 coordinator has its own one-slot control envelope.

## Current roster and endpoint reconciliation

The policy file uses `x24-01` through `x24-04` as logical placeholders. These placeholders do not prove that four physical X24 instances are enrolled.

A prior role-correction record lists `x24-01`, `x24-02`, `x24-i8g`, and `lanai2` as logical compute candidates. The latest live device audit reports the reachable `lanai2` endpoint as x86_64 with 16 vCPUs, while the connected inventory exposes only three X24-class candidates. This is an unresolved mismatch with the requested four-X24 worker pool. Do not infer canonical identity from IP address, OS hostname, or Desktop Commander device label.

A separate 64-vCPU ARM64 endpoint is reachable but is not authenticated as a canonical X24 worker. It must not be substituted for the missing fourth X24 without explicit operator confirmation and a verified instance-class/role record.

## Live safety decision

- No complete four-worker signed roster is available.
- Worker identity/configuration, signed heartbeats, persistent scratch, kernel ABI/digest, and private route attestations are incomplete.
- The X48 coordinator has elevated load and D-state/I/O pressure; it should remain a coordination and review hub, not receive more heavy numerical jobs.
- One worker candidate has elevated I/O pressure; another has nearly exhausted scratch. The healthy local research host is not thereby an authenticated Moana worker.
- The available admission planner is a pure function: it validates receipts and builds a plan but does not contact hosts, launch jobs, transfer artifacts, or spawn subagents. No live Moana dispatch or cross-VPC artifact transfer was performed.

**Decision: dispatch remains disabled.** This update makes the policy capable of representing the requested four-X24/shared-worker-VPC plus separate-X48-hub-VPC topology, but does not assert that the physical roster or private route has been verified.

## Verification

- `python3 -B -m unittest discover -s research -p 'test_moana_*.py' -v` — 71 tests pass: 49 admission, 5 strict-numeric admission, and 17 task/result contract tests.
- The new synthetic four-worker test verifies that four roster entries in one worker VPC can be planned against a separate coordinator VPC only when private-route and transfer-cost approvals are present. It is a policy simulation, not a live network test.
- The example policy schema is `moana-admission-policy-v5`; dispatch and operator approval remain false, the roster remains empty, and cross-VPC private sync remains disabled.

## Required before any smoke test

1. Confirm the four canonical X24 logical IDs and map each to an exact instance ID, instance type, architecture, VPC, and AZ using authenticated evidence.
2. Pin the shared worker VPC ID and the X48 coordinator VPC ID. Verify route tables, security groups, network ACLs, DNS, flow logs, private application handshake, and the absence of NAT/IGW/public fallback.
3. Record and approve the actual transfer-cost path, including AZ and region effects.
4. Restore signed worker enrollment/configuration and fresh heartbeats; verify persistent scratch, resource telemetry, plugin ABI, and Moana Kernel digest on every worker.
5. Re-sample coordinator and worker CPU/I/O PSI, load, memory, D-state counts, and scratch. Obtain explicit operator approval.
6. Only then run a one-worker, low-CPU smoke test. Expand to four workers only after all four independent admission receipts pass.
