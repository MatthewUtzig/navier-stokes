# Moana fleet recheck — 2026-12-06 07:50 UTC

## Result: HOLD / observation only

This is a sanitized endpoint observation, not an AWS control-plane attestation and not a signed Moana scheduler receipt.

### Coordinator

- The designated coordinator endpoint gary-i8g48 is online, ARM64, and reports 192 logical CPUs.
- Observed load averages were approximately 74.5 / 78.1 / 84.2. Keep it on coordination, Git integration, and low-cost metadata work; do not add numerical workloads.
- Root storage had headroom; home and shared-memory mounts were not capacity constrained in this observation.
- No authenticated worker-claim or dispatch authorization was established by this endpoint probe.

### Candidate workers

- ip-10-74-16-24: 96 logical CPUs, load averages approximately 1.2 / 1.5 / 1.9, home filesystem 89% used with about 229 GiB free. This is the only currently observed candidate with useful filesystem headroom.
- ip-10-74-16-152: 96 logical CPUs, load averages approximately 1.6 / 2.2 / 2.7, but its home filesystem is 100% used. Do not stage jobs or artifacts there.
- ip-10-74-16-123: 64 logical CPUs; treat as an auxiliary host, not an X24 worker.
- The fourth expected X24 worker is not present in the current online inventory; the registered X24 spare endpoints are offline.

Logical CPU count does not prove the EC2 instance type. No candidate is counted as admitted solely from a hostname or CPU count.

### Network and policy

- The coordinator and the two 96-vCPU candidates are observed in different private network ranges.
- No route-table evidence in this session proves a same-VPC, same-AZ VPC-local route from the coordinator to four eligible workers.
- No authenticated instance-type, AZ, VPC, route-table, signed heartbeat, three-sample signed telemetry, or dedicated scratch-mount receipts were collected for a complete four-worker roster.
- The existing Moana preflight remains fail-closed. Its 31 unit tests pass, but that does not authenticate the live fleet.
- No worker claims, leases, cross-host artifact transfers, or job dispatches were attempted.
- The prototype remains admission-only; it is not the installed Moana/Kukulu scheduler and does not expose an LLM-subagent spawn interface.

## Decision

Keep X48 as a low-cost coordinator only. Keep the healthy X24 candidate in observation-only status until the installed scheduler authenticates it and all four workers satisfy the signed same-VPC/same-AZ policy. Do not relabel the 64-vCPU auxiliary, bypass the policy, or move data across the unverified network boundary.

## Next admission gate

Obtain trusted scheduler receipts for exactly four eligible X24 instances and the coordinator: exact instance type, authenticated identity, VPC ID, AZ ID, route-table ID with local target, public-egress disabled, fresh signed heartbeat, at least three fresh signed telemetry samples, idle queue, CPU/I/O pressure, and dedicated scratch capacity. Only after the installed Moana scheduler accepts those receipts may a one-worker, one-CPU-slot smoke task be considered.
