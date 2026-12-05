# Moana live fleet admission snapshot — 2026-12-05 21:11 UTC

**Trust level:** direct read-only host observations through Desktop Commander; not signed Kūkülü attestations.  
**Dispatch decision:** DISABLED. No worker was admitted, no task was dispatched, and no inter-host artifact was copied.

## Coordinator

- Device: `gary-i8g48`, ARM64, 192 logical CPUs, address observed as `10.75.48.74`.
- Role: coordinator candidate only. The x48 filesystem is isolated under `/srv/x48`; the prior worker-config check found no `~/.config/kukulu-fleet/worker.json`.
- Earlier live load sample: 105.66 / 110.07 / 110.00. A later coordinator shell and repository inspection remained slow. Avoid heavy builds or broad filesystem scans until a fresh low-impact telemetry sample confirms headroom.
- Canonical repository/queue integration path is not yet reconciled with this session's x48 namespace.

## Candidate endpoints

| Endpoint | Arch / CPUs | Load (1m) | CPU PSI some avg10 | I/O PSI some/full avg10 | D-state | Scratch observed | Worker identity |
|---|---:|---:|---:|---:|---:|---|---|
| ip-10-74-16-123 | ARM64 / 64 | 6.79 | 0.00% | 0.00% / 0.00% | 0 | /srv/x24-1, 335 GiB free | No worker.json |
| ip-10-74-16-24 | ARM64 / 96 | 10.43 | 0.00% | 7.58% / 7.41% | 2 | /srv/x24-3, 517 GiB free | No worker.json |
| ip-10-74-16-152 | ARM64 / 96 | 5.50 | 0.00% | 0.00% / 0.00% | 2 | /srv/x24-2, 481 GiB free | CA certificate only |
| lanai2 | x86_64 / 16 | 1.10 | 0.00% | 0.00% / 0.00% | 0 | ZFS /srv/lanai2, 840 GiB free | No worker.json |

These are candidate endpoints only. Their canonical identities are not proven to be x24-01, x24-02, x24-i8g, and lanai2. The extra online endpoint `ip-10-75-48-125` remains unassigned and must not be treated as a worker.

## Admission result

No candidate currently passes all Moana gates:

- .123 has healthy sampled CPU/I/O pressure and persistent scratch, but lacks authenticated worker identity, signed heartbeat, private application handshake, and transfer-cost attestation.
- .24 has a useful local research checkout and scratch, but I/O PSI full avg10 is 7.41%, above the policy ceiling of 5%, and D-state count is at the limit. It is not dispatchable.
- .152 has scratch and low sampled pressure, but only a coordinator CA certificate; no worker identity or signed heartbeat.
- lanai2 is x86_64, not part of the ARM64 pool, and has no worker registration. Any future inclusion requires a separately validated ABI and role attestation.

A private IP or shared VPC-looking subnet is not sufficient proof of private route, zero-cost transfer path, or application authentication. Do not copy large artifacts between hosts until the control plane verifies the path and transfer-cost policy.

## Next safe steps

1. Reconcile exact EC2 instance IDs and canonical worker roles through the authenticated Kūkülü control plane.
2. Restore per-worker signed configuration and heartbeat; do not synthesize credentials or copy coordinator certificates as worker identity.
3. Verify private route, private application handshake, transfer-cost path, persistent scratch, and runtime ABI independently.
4. Refresh telemetry immediately before a dry-run admission receipt.
5. Keep dispatch disabled until all four pinned workers pass and operator approval is present.
6. Keep x48 as coordinator only; use short local analysis on x24-24 while its I/O pressure remains below the hard ceiling only if a new sample confirms it.

## Work performed in this session

- Reproduced the exact octahedral character projector and first invariant harmonic result in a standard-library Python checker.
- The research branch was pushed successfully; the separate PR/merge path is blocked because the configured GitHub CLI token is invalid and the branch is substantially behind current main.
- Moana admission, strict-numeric, and contract suites passed locally (29 + 5 + 10 tests). No dispatch was attempted.
