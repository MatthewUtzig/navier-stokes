# Moana fleet observation — 2026-12-06 08:08 UTC

## Decision: HOLD / observation-only; no dispatch

This is a sanitized Desktop Commander endpoint observation, not AWS control-plane attestation and not a signed Moana scheduler receipt. It must not be used to authenticate EC2 instance type, VPC/AZ identity, route tables, or worker authorization.

## Coordinator (designated X48 endpoint)

- Online ARM64 endpoint; 192 logical CPUs observed.
- Load average: 83.50 / 86.93 / 85.32; load per logical CPU about 0.435.
- CPU PSI avg10: 0.01%; I/O PSI avg10: 1.06% some, 0.86% full.
- Memory available: approximately 1.03 TiB.
- Keep as coordinator/integration only; do not add large numerical workloads while load remains elevated.
- The current probe did not authenticate coordinator identity or recover AWS VPC/AZ/route-table evidence.

## Four connected candidate endpoints

| Candidate label | Logical CPUs | 1m load | Root filesystem | Observation |
|---|---:|---:|---:|---|
| X24-1 | 64 | 7.80 | 100%, 122 MiB free | Not a 96-vCPU candidate; no new work |
| X24-2 | 96 | 1.38 | 94%, 8.6 GiB free | Existing repository has thousands of deletions and an active Git reset; do not interfere |
| X24-3 | 96 | 2.45 | 96%, 1.5 GiB free | Only low-load 96-vCPU candidate with a separate scratch volume showing 544 GiB free; instance type and dedicated scratch-mount policy remain unverified |
| X24-4 | 64 | 28.99 | 95%, 31 GiB free | Not a 96-vCPU candidate; heavy concurrent Git pack/index processes |

Logical CPU count is not proof of EC2 instance type. None of these endpoints is admitted based on hostname or CPU count. X24-3 was used for a small, bounded, single-host research audit in volatile shared memory; no cross-host artifact transfer or fleet dispatch occurred.

## Network and authorization

- No signed evidence proves the coordinator and four eligible workers share one VPC and AZ with a VPC-local route target.
- No complete authenticated four-worker roster, signed policy receipt, signed heartbeats, or three fresh signed telemetry samples were collected.
- The current connected roster does not contain four verified 96-vCPU X24 workers.
- No public-egress or cross-VPC transfer was initiated between X24 and X48.
- No worker leases were claimed, no jobs dispatched, and no subagents spawned. The prototype has no LLM-subagent spawn interface.

## Moana preflight regression

Executed:
`python3 -m unittest discover -s infra/moana-kernel -p 'test_*.py' -v`

Result: **36 tests passed**. These validate the admission checker only; they do not authenticate the live fleet. The unconfigured worker template must continue to fail closed.

Zig ABI smoke status remains deferred because the Zig compiler was unavailable. No Zig runtime or hot-swap plugin was deployed.

## Next safe gate

Keep the current single-worker / single-CPU-slot ceiling. Before dispatch, obtain trusted scheduler receipts for exactly four actual eligible X24 instances and the X48 coordinator: exact instance type, registered identity, VPC ID, AZ ID, route-table ID and local target, public-egress disabled, signed policy receipt, signed heartbeat, three fresh signed telemetry samples, idle queues, PSI/load checks, and dedicated scratch-mount/free-space checks.

Until then, continue only bounded research on a single verified-safe host and do not weaken the policy to fit the current inventory.
