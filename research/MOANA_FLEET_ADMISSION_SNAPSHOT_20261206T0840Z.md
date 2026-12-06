# Moana fleet admission snapshot — 2026-12-06 08:40 UTC

Status: observation-only. No remote task dispatch, artifact replication, or X24/X48 cross-VPC transfer was performed.

## Observed endpoints

All measurements below are local procfs/filesystem snapshots collected on the named connected endpoint. They are not signed identity, VPC-route, or AWS transfer-cost attestations.

| Endpoint | vCPU | Load1/vCPU | Root disk used | MemAvailable | CPU PSI some avg10 | IO PSI some/full avg10 | D-state |
|---|---:|---:|---:|---:|---:|---:|---:|
| gary-i8g48 (candidate X48 hub) | 192 | 0.579 | 19% | 904 GiB | 0.01% | 1.19% / 1.09% | 23 |
| ip-10-74-16-24 | 96 | 0.023 | 96% | 304 GiB | 0.00% | 38.20% / 38.20% | 1 |
| ip-10-74-16-152 | 96 | 0.019 | 94% | 356 GiB | 0.00% | 0.00% / 0.00% | 0 |
| ip-10-75-48-125 | 64 | 0.391 | 95% | 176 GiB | 0.54% | 0.00% / 0.00% | 0 |
| ip-10-74-16-123 | 64 | 0.078 | 100% | 193 GiB | 0.00% | 0.95% / 0.92% | 0 |

GiB values are rounded from MemAvailable. Load1/vCPU is a simple normalized load indicator, not instantaneous CPU utilization.

## Admission result

The current Moana example policy is intentionally fail-closed and requires:
- four enrolled worker identities with unique signed roles;
- signed heartbeat, fresh telemetry, and pinned runtime ABI;
- private application handshake and verified private route/transfer-cost path;
- no public/NAT/IGW data path;
- root disk usage no higher than 85%, at least 32 GiB verified persistent scratch;
- CPU/I/O PSI, memory, D-state, and per-worker concurrency within policy;
- coordinator resource admission and explicit operator approval.

The observed worker roots are 94–100% full, above the configured 85% ceiling. The candidate hub has 23 D-state processes and load1/vCPU about 0.579, above the configured 0.5 coordinator ceiling. Worker identity, VPC identity, signed route evidence, persistent scratch, and transfer-cost path were not established by this snapshot.

**Decision: reject fleet dispatch.** In particular, do not send compute or large artifacts to the 94–100%-full workers, and do not use cross-VPC sync until private-path and transfer-cost attestations exist. This preserves the requested no-egress topology and avoids increasing I/O pressure.

## Next safe steps

1. Recover disk headroom on each worker through operator-approved cleanup of known disposable artifacts; do not delete research data automatically.
2. Re-run telemetry and storage checks after cleanup.
3. Verify exact EC2 instance IDs, VPC IDs, AZs, security-group paths, and private-only routes from the authenticated control plane.
4. Restore/verify signed worker identity, heartbeat, ABI digest, and persistent scratch evidence.
5. Re-run the pure Moana admission planner in dry-run mode; require operator approval before dispatch.
6. Start with one tiny, one-CPU-slot smoke task on a single admitted worker. Keep parallelism at or below the configured cap.

## Interpretation

The present blocker is resource and trust admission, not a lack of available CPU cores. Converting Python to Zig or adding assembly would not fix full disks, I/O pressure, unverified identities, or missing network-cost evidence. The Zig ABI smoke record in the research repository says deferred because the compiler was unavailable; do not claim ARM64 Zig acceleration is deployed.

This report is a point-in-time operational observation. It does not authorize cleanup, network changes, dispatch, or deployment.
