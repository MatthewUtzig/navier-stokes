# Moana fleet recheck — 2026-12-06 09:53 UTC

## Decision: HOLD / observation only

This is a sanitized Desktop Commander endpoint observation. It is not an AWS control-plane attestation, authenticated instance-type record, route-table receipt, or signed Moana scheduler receipt.

## Current endpoint observations

### X48 coordinator candidate

- Online ARM64 host; 192 logical CPUs observed.
- Load averages at observation: approximately 95.25 / 94.69 / 95.16.
- Root filesystem: 20% used, approximately 25 GiB available.
- Keep on coordination, metadata, source review, and Git integration only. Do not add numerical workloads while the host is this busy.
- No authenticated worker-claim or dispatch authorization was established.

### Best available research worker candidate

- The host previously identified as the 96-logical-CPU X24 candidate remains online.
- Current load averages: approximately 1.47 / 1.74 / 1.79.
- Root filesystem: 96% used, approximately 1.3 GiB available.
- Home filesystem: 96% used, approximately 98 GiB available.
- A dedicated scratch mount with the required free-space reserve was not verified by this probe.
- Logical CPU count does not authenticate the EC2 instance type.

This is the only currently observed candidate suitable for low-impact, local analytical work. Do not treat it as admitted to Moana compute.

### Remaining candidates

- The second 96-logical-CPU candidate was previously observed with its home filesystem at 100% use. No new storage operation or cleanup was attempted.
- Two 64-logical-CPU endpoints are auxiliary hosts, not X24 workers.
- The fourth expected X24 worker is absent from the current online inventory; registered spare endpoints are offline.

## Network and scheduler

- No trusted AWS evidence establishes that the coordinator and four eligible workers share one VPC and AZ.
- No verified VPC-local route, worker identity, exact EC2 type, signed heartbeat, three-sample signed telemetry, or dedicated scratch-mount receipt is available for a complete roster.
- The installed Moana/Kūkülü scheduler was not authenticated from the available endpoints. The repository's Moana Kernel remains an admission-only prototype.
- No LLM-subagent spawn interface is exposed by the available tools.

## Validation and safety

- Moana preflight unit tests: 36/36 PASS.
- Live template preflight: BLOCKED, as intended.
- No worker claim, lease, dispatch, cross-host transfer, or bulk synchronization was attempted.
- No full-disk host was cleaned, no active process was killed, and no existing research worktree was reset or stashed.

## Next gate

Obtain trusted scheduler receipts for exactly four eligible X24 instances and the coordinator: exact instance type, authenticated identity, VPC ID, AZ ID, route-table ID with local target, public egress disabled, fresh signed heartbeat, three fresh signed telemetry samples, idle queue, CPU/I/O pressure, and dedicated scratch capacity. Only then consider a one-worker, one-CPU-slot smoke task.

Until then, continue small analytical work on the healthy research candidate and publish only compact, explicit Git artifacts.
