# Moana X48 / four-X24 admission recheck — 2026-12-06 10:20 UTC

**Decision: HOLD. No leases, no worker dispatch, and no cross-host artifact transfer.** This report records point-in-time read-only observations from the connected endpoints. Desktop Commander device registrations do not substitute for Moana worker authentication, signed heartbeats, or VPC route attestations.

## Observed compute and storage

| Candidate | Host | Logical CPUs | Load average (1m) | CPU PSI some avg10 | I/O PSI some avg10 | D-state | /home free |
|---|---|---:|---:|---:|---:|---:|---:|
| X24-1 | ip-10-74-16-24 | 96 | 4.44 | 0.00% | 64.02% | 3 | 42 GiB |
| X24-2 | ip-10-74-16-152 | 96 | 128.54 | 62.28% | 0.26% | 0 | 239 GiB |
| X24-3 | ip-10-74-16-123 | 64 | 5.70 | 0.00% | 0.00% | 0 | 259 MiB |
| X24-4 | ip-10-75-48-125 | 64 | 20.82 | 2.29% | 0.00% | 0 | 0 bytes |

The X48 coordinator candidate (gary-i8g48) reported 192 logical CPUs, load averages 102.56 / 101.47 / 98.59, and approximately 1.0 TiB available memory at the initial sample. Load averages are not CPU utilization; this is not a complete admission snapshot.

## Gate failures

- **X24-1:** full-I/O pressure is far above the 5% policy ceiling; three D-state processes exceed the maximum of two; root free space is below the 64 GiB floor.
- **X24-2:** CPU PSI some avg10 is above the 20% ceiling and 1-minute load exceeds the 0.75-per-core policy ceiling.
- **X24-3:** root free space is far below the 64 GiB floor.
- **X24-4:** root filesystem has no free space.
- **Fleet-wide:** no authenticated Moana worker IDs, signed heartbeats, verified same-VPC/private-peering/transit routes, private application handshakes, or current transfer-cost attestations were established in this recheck.

## Operational decision

Keep Moana admission and dispatch closed. Do not launch jobs directly on these hosts as a workaround. Do not move artifacts between X24 and X48 until a private route and its billing class are verified. Do not write scratch data to the full filesystems.

The research commits in this branch were produced on X24-2 as small bounded local checks; the regression suite completed in 0.015 seconds. This is not evidence that X24-2 is suitable for sustained numerical jobs.

## Remediation order

1. Restore storage headroom on X24-3 and X24-4 and confirm dedicated scratch mounts.
2. Reduce I/O contention and D-state processes on X24-1.
3. Reduce CPU pressure on X24-2; repeat load and PSI samples.
4. Obtain authenticated Moana worker identities, signed fresh heartbeats, and canonical role bindings for all four candidates.
5. Verify VPC IDs, private route type, both-direction application handshake, no-public-fallback, same-region status, and transfer-cost attestation.
6. Capture fresh coordinator/worker resource snapshots and run the existing fail-closed preflight and resource governor.
7. Only after every gate passes, start with the existing two-worker, one-CPU-slot smoke-test policy.

No credentials, IP-to-worker identity assertions, or VPC IDs are inferred or stored in this report.
