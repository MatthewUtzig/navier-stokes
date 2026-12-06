# Moana X48 / three-X24 live recheck — 2026-12-06 10:15 UTC

**Decision: HOLD — no leases, no worker dispatch, and no cross-host artifact transfer.** This is a read-only observation from the connected Desktop Commander endpoints. Device names and network routes are observations, not cryptographic identity attestations.

## Observed endpoint inventory

| Logical endpoint | Observed architecture | Logical CPUs | Load average at initial sample |
|---|---:|---:|---:|
| X48 coordinator candidate | aarch64 | 64 | 20.72 |
| X24 candidate A | aarch64 | 64 | 5.23 |
| X24 candidate B | aarch64 | 96 | 1.34 |
| X24 candidate C | aarch64 | 96 | 0.90 |

The values are point-in-time observations and not reserved CPU capacity. Later samples showed concurrent work changing load materially (including a high load on X24 candidate C), so these values must not be reused as current admission telemetry. No worker ID, signed heartbeat, authenticated role, or active-job lease was established by this inventory.

## Scratch and network findings

- The configured default scratch path `/mnt/voltmp` was absent on all four observed endpoints.
- The X48 endpoint had a separate `/srv/x24-4-scratch` directory. Its existence does not establish that it is a correctly mounted, persistent, worker-local scratch volume or that any X24 can use it.
- The three X24 endpoints did not have `/srv/x24-4-scratch`.
- Route lookups from X48 to each X24 and from each X24 to X48 selected a next-hop gateway. This does not establish same-VPC placement, VPC peering, transit-gateway attachment, private application handshake, no-public-fallback behavior, or AWS transfer billing class.
- No route or cost attestation was signed or independently verified in this readback.

## Moana implications

The X48 Moana `work doctor` check rejected the configured environment with `scratch_root must be an existing absolute non-root directory`. This is consistent with the missing default `/mnt/voltmp` path. The M1 worker probe remains observation-only and emits `unattested_local_observation` with `admission_decision=not_authorized`; it must not be promoted into an authenticated worker record.

The fleet admission contract already requires four authenticated X24 registrations, architecture and role checks, fresh signed heartbeats, verified private routes, transfer-cost attestations, and current resource/pressure telemetry. Those prerequisites were not established by this session. Consequently, the safe decision is to keep the Moana scheduler and worker-dispatch gates closed. Do not create placeholder directories to make the preflight pass, infer a VPC relationship from RFC1918 addresses, or bypass the scheduler with direct SSH/process launches.

## Required remediation before another preflight

1. Confirm the canonical worker roster and bind each connected endpoint to its signed worker identity and role.
2. Provision and independently verify the required persistent scratch mount on each candidate; do not substitute a directory on the root filesystem.
3. Obtain fresh authenticated heartbeats and active-job/resource reservations.
4. Verify VPC IDs, region, route type, private application handshake, no-public-fallback behavior, and a current transfer-cost attestation in both directions.
5. Re-run the coordinator and worker resource snapshots; apply the existing CPU/I/O PSI, D-state, memory, storage, and concurrency gates.
6. Only after every gate passes, begin with the existing two-worker, one-CPU-slot smoke-test policy.

## Work completed while dispatch remained closed

The X24-2 local Moana M1 regression suite passed 41 tests. The exact-rational heat Duhamel endpoint regression suite passed 6 tests and was merged separately as PR #992. These are local verification results, not evidence that any remote worker was admitted or that a Navier–Stokes blow-up theorem was proved.
