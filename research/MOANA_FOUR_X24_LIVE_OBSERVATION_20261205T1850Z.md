# Moana four-x24 live observation — 2026-12-05 18:50 UTC

## Scope
Read-only fleet preflight from the four currently online x24 candidate hosts and the x48 coordinator. This is an observation snapshot, not worker enrollment, authorization, or dispatch. No credentials or private keys are recorded.

## Observed fleet

| Role candidate | Host | vCPU | Load average (1/5/15m) | /home usage | Kukulu worker config | Moana config |
|---|---|---:|---:|---:|---|---|
| x24-1 | 10.74.16.123 | 64 | 9.97 / 7.72 / 6.35 | 63%, 359 GiB free | Missing | Missing |
| x24-3 | 10.74.16.24 | 96 | 16.93 / 13.11 / 10.25 | 87%, 130 GiB free | Missing | Missing |
| x24-2 | 10.74.16.152 | 96 | 4.70 / 6.71 / 7.60 | 100%, 2.2 GiB free | Present | Missing |
| x24-4 | 10.75.48.125 | 64 | 51.34 / 61.61 / 68.36 | 100%, 0 free; root 99% | Missing | Missing |

x48 coordinator:
- Host: gary-i8g48
- 192 vCPU; load average 117.00 / 117.68 / 118.93
- /srv/x48: 75% used, 1.1 TiB free
- Only coordinator CA certificate observed in ~/.config/kukulu-fleet; no authenticated four-worker roster or worker identity configuration was verified.

## Admission decision: BLOCKED

Do not dispatch new work to the x24 fleet. Reasons:
1. Three of four x24 hosts have no observed Kukulu worker configuration.
2. No x24 host has a Moana configuration at the expected user path.
3. x24-2 has only 2.2 GiB free on /home.
4. x24-4 has full /home and 99% root-disk utilization, plus sustained load above 50 on 64 vCPUs.
5. x24-3 has 87% /home utilization and visible active build/research processes.
6. No authenticated worker roster, fresh signed heartbeat, or per-host private-route attestation was verified in this observation.

The fact that a Kukulu config directory exists on x24-2 does not establish worker admission. A coordinator CA certificate on x48 does not establish the four worker identities.

## Network and egress
The x24-1, x24-2, and x24-3 observations showed private routing to 10.74.16.123; this is not sufficient to prove the required same-VPC or private-peering route for every pair. x24-4 has a different private address range. No data-plane job was sent, no public egress was used, and no VPC route was changed.

## Next safe actions
1. Recover space on x24-2 and x24-4 using the normal owner-approved cleanup process; do not delete research artifacts blindly.
2. Enroll each x24 through the supported Kukulu worker registration procedure, then verify signed identity, heartbeat freshness, and worker ID uniqueness.
3. Configure Moana only after the exact installed worker schema is known.
4. Prove the x48↔x24 and x24↔x24 private route paths before artifact dispatch; keep public egress disabled for worker transfers.
5. Re-run the admission preflight and start with at most two low-cost smoke tasks, one CPU slot each, after every gate passes.

## Resource policy
The existing advisory governor's two-worker concurrency cap remains appropriate until fresh telemetry is clean. The current snapshot does not justify increasing concurrency or starting additional compilation. Do not kill existing processes; this note only blocks new admissions.

## Research scheduling
Continue with low-resource analytical review and exact-rational regression on an already active, available host. Keep x48 as control/integration only and coordinate any future compilation through Kukulu after admission.

## Provenance
Observation commands: hostname, nproc, /proc/loadavg, df -h /home /srv, and presence checks for ~/.config/kukulu-fleet and ~/.config/moana. Values are point-in-time observations at approximately 18:50 UTC; recheck before any future dispatch.
