# Moana X48/X24 fleet recheck — 2026-12-06 09:53 UTC

**Status: HOLD — no worker leases or research dispatch.** This is a read-only operational snapshot. Host labels are logical roles; private addresses and credentials are intentionally omitted.

## Observed resource state

| Logical host | Load average (1m) | CPU PSI some avg10 | I/O PSI some/full avg10 | Memory available | Root / home / scratch |
|---|---:|---:|---:|---:|---|
| X48 coordinator | 26.74 | 2.01% | 0 / 0% | 174 GiB | root 100%, home 100%, shm 100% |
| X24-152 candidate | 1.92 | 0.00% | 0 / 0% | 356 GiB | root 100%, home 89%, shm 1% |
| X24-123 candidate | 6.89 | 0.00% | 0 / 0% | 193 GiB | root 100%, home 100%, shm 100% |
| X24-24 candidate | 1.55 | 0.00% | 60.75 / 60.70% | 304 GiB | root 96%, home 96%, scratch 69%, shm 31% |

D-state process counts: X48 0, X24-152 0, X24-123 0, X24-24 1.

The X24-24 scratch filesystem has substantial free capacity, but its full-I/O pressure is approximately 60.7% avg10 and 45.9% avg300. Free bytes do not make it safe for more I/O-heavy work. X24-123 has effectively exhausted its root, home, and shared-memory filesystems. X24-152 has ample free home capacity but an exhausted root filesystem; it is not eligible under the configured root-space floor. X48 is not suitable for builds or artifact integration while root, home, and /dev/shm are full.

## Network and identity observations

- From X48, the operating system returned a private route to the observed X24-24 host.
- X24-152 and X24-123 also returned private routes to X24-24.
- A private route is not proof of same-VPC placement, authenticated peer identity, or zero AWS transfer charges. Cross-VPC peering and transit-gateway paths can be metered.
- The fourth X24 worker identity is not present in the currently verified device inventory.
- No active Moana/Kukulu systemd unit was found on X24-24; no authenticated worker-admission receipt was available in this recheck.
- The installed Zig compiler was not present on the available X24-24 PATH; no Zig build or Python-to-Zig port was attempted.

## Admission decision

The repository's workers.template.json remains a template, not a live registry. The preflight correctly reports all four workers unconfigured and refuses admission. The resource governor and preflight are advisory; they do not dispatch. No direct worker launch, scheduler bypass, or public-network fallback was used.

## Required next steps before dispatch

1. Restore safe root and shared-memory capacity on X48 and the candidate workers; do not delete research or active worktrees to make space.
2. Wait for X24-24 full-I/O PSI to return below the configured 5% avg10 ceiling and investigate its D-state process before assigning work.
3. Restore X24-123 storage; confirm X24-152 root capacity meets the configured 64 GiB free floor.
4. Identify and authenticate the fourth X24, then obtain signed worker identities and fresh heartbeats.
5. Verify same-VPC placement or an explicitly approved private route with a current transfer-cost attestation. Do not claim private routing means zero transfer charges.
6. Run preflight and resource-governor snapshots on all four workers and X48. Start with two bounded smoke-test jobs only after all admission gates pass.

## Research impact

The mathematical work completed in this session was performed on X24-24's dedicated scratch workspace using short, bounded checks. The high-I/O observation above is a stop condition for further heavy work there. The next mathematical slice should remain queued until a healthy, authenticated worker is available; the X48 coordinator should be limited to lightweight scheduling and Git metadata work until its storage is restored.

This snapshot is an observation at 09:53 UTC, not a durable statement about later host health.
