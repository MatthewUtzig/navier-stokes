# Moana fleet admission recheck — 2026-12-05 11:03 UTC

**Mode:** read-only observation. No enrollment, dispatch, lease acquisition, remote worker execution, or inter-host artifact transfer was performed.

## Fresh endpoint observations

| Endpoint | Load average (1m) | CPU PSI some avg10 | I/O PSI some avg10 | I/O PSI full avg10 | Available RAM | Scratch observation | D-state | worker.json |
|---|---:|---:|---:|---:|---:|---|---:|---|
| gary-i8g48 (X48 coordinator) | 87.59 | 0.00% | 5.84% | 5.42% | ~1.06 TB | Coordinator scratch not reassessed | 58 | absent |
| ip-10-74-16-24 | 1.56 | 0.00% | 0.11% | 0.11% | ~362 GB | /srv/x24-3: 662 GB free | 0 | absent |
| ip-10-74-16-123 | 1.22 | 0.00% | 0.00% | 0.00% | ~493 GB | /tmp on root: 24 GB free; persistent scratch not verified | 1 | absent |
| ip-10-74-16-152 | 21.21 | 0.00% | 0.00% | 0.00% | ~356 GB | /voltmp: 3.3 GB free | 2 | absent |
| ip-10-75-48-125 | 16.99 | 0.00% | 0.00% | 0.00% | ~511 GB | Persistent scratch not verified | 0 | absent |
| lanai2 | 1.28 | 0.00% | 0.79% | 0.73% | ~51 GB | Persistent scratch not verified | 0 | absent |

The observations are point-in-time /proc, df, and config-file checks. Load averages are not percentages. Memory units are approximate conversions from /proc/meminfo.

## Admission decision

**Dispatch remains disabled.** No candidate has an authenticated worker configuration at ~/.config/kukulu-fleet/worker.json. The canonical X24-01, X24-02, and X24-i8g registrations remain offline in the connected-device inventory; IP aliases are not accepted as canonical identities without the authoritative identity crosswalk.

- ip-10-74-16-24 is the best current low-footprint local research workspace: low load/pressure, zero D-state processes, and ample /srv/x24-3 space. It is not an enrolled worker.
- ip-10-74-16-123 has ample RAM and low current pressure, but only root-backed /tmp capacity was observed; no persistent scratch or worker identity.
- ip-10-74-16-152 remains paused: only 3.3 GB free on /voltmp, load average 21.21, and two D-state processes.
- ip-10-75-48-125 remains unassigned: its canonical role is unresolved and persistent scratch/worker identity are absent.
- lanai2 remains unassigned: no worker identity/config or verified persistent scratch.
- X48 remains coordinator-only. It has 58 D-state processes and I/O PSI full avg10 of 5.42%, above the 5% policy ceiling. Keep it to lightweight coordination; do not launch large simulations or builds there.

## Research work completed locally

On ip-10-74-16-24, the following checks completed without dispatch:
- 36 Moana admission/contract unit tests passed.
- Exact-rational sliding-window contamination checker passed.
- Exact-rational minimal-contamination checker passed.
- Exact-rational threshold-sharpness checker passed.

The research branch commit was pushed to the existing GitHub PR branch. GitHub PR #281 remains open and has no reported status checks; it was not merged.

## Required gates before multi-X24 work

1. Restore canonical x24-01, x24-02, and x24-i8g registrations and verify the fourth endpoint's role.
2. Enroll each worker through the approved Kūkülü control plane; verify signed identity, heartbeat, runtime ABI, and revocation.
3. Verify persistent scratch of at least 32 GiB and fresh CPU/I/O/memory/D-state telemetry.
4. Verify X24-to-X24 private paths and X48-to-X24 private inter-VPC path, including route tables, security groups, ACLs, DNS, public/NAT fallback exclusion, and actual transfer billing.
5. Keep GitHub limited to small source/manifest/receipt metadata; do not transfer numerical arrays or checkpoints over public GitHub.
6. Obtain explicit approval for a one-worker smoke test before enabling any dispatch.

**No Python-to-Zig conversion is justified by this research step:** the exact-rational checks completed in milliseconds and are not a CPU bottleneck. Keep Python as the reference implementation. The Moana Kernel remains a versioned user-space plugin runtime, not a live OS-kernel replacement or self-modifying code loader.
