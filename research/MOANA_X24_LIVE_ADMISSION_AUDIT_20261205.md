# Moana fleet live admission audit — 2026-12-05 09:35 UTC

**Coordinator:** `gary-i8g48` (X48), ARM64, 192 logical CPUs.

This is a read-only observation snapshot from Remote Desktop Commander. No worker was enrolled, no task was dispatched, and no bulk artifact was transferred.

## Coordinator telemetry

- CPU PSI some avg10: 0.00% at the later sample; earlier sample 1.97%.
- I/O PSI some avg10: 3.65% at the later sample (below the configured 10% threshold).
- Load average: 74.55 on 192 reported logical CPUs (approximately 0.39 per CPU at the earlier sample).
- Memory available: approximately 955 GiB.
- X48 scratch filesystem: approximately 38 TiB free.
- `~/.config/kukulu-fleet/worker.json` is absent. X48 therefore is not verified as a Kūkülü worker; it remains coordinator-only.

## Candidate observations

| Candidate endpoint | Architecture / CPUs | Admission blockers observed |
|---|---:|---|
| `ip-10-74-16-24` | ARM64 / 96 | No `~/.config/kukulu-fleet/worker.json`; no Kūkülü worker config; /tmp filesystem has about 24 GiB free, below the 32 GiB scratch minimum; persistent scratch mount not verified |
| `ip-10-74-16-123` | ARM64 / 64 | No worker config; I/O PSI some avg10 approximately 37.51%, above the 10% threshold; scratch mount not verified |
| `ip-10-74-16-152` | ARM64 / 96 | Only coordinator CA file observed under Kūkülü config; no worker identity/config; CPU PSI some avg10 approximately 61.08%, above threshold; scratch mount not verified |
| `lanai2` | x86_64 / 16 | No worker identity/config; architecture differs from ARM64 candidate pool; persistent scratch mount not verified |

The three IP endpoints are reachable devices, not authenticated canonical worker identities. Do not infer x24-01, x24-02, or x24-i8g identity from IP address alone. The canonical spare registrations for x24-01, x24-02, and x24-i8g were offline in the device inventory at the time of this audit.

## Decision

**Dispatch remains disabled.** None of the candidates currently satisfies authenticated worker registration, private application handshake, verified transfer-cost path, persistent scratch, and resource admission. In particular, the high I/O pressure on `ip-10-74-16-123` and high CPU pressure on `ip-10-74-16-152` prohibit scheduling there even if enrollment is later restored.

Next steps:
1. Reconcile each reachable endpoint with its canonical instance identity.
2. Complete coordinator-authenticated worker enrollment and signed heartbeat.
3. Verify same-VPC/AZ private routing and application handshake; independently verify the transfer-cost path.
4. Provision and verify persistent scratch of at least 32 GiB on each candidate.
5. Re-sample CPU/I/O PSI, load, memory, and active-job counts.
6. Obtain explicit operator approval before a one-worker smoke test.
7. Expand to four workers only after each individual receipt passes.

A private route is not a guarantee of zero AWS transfer charges. Cross-VPC traffic remains prohibited by the active policy.


## Fresh endpoint observation — 2026-12-05 10:02 UTC

A second read-only sample was taken across the four reachable ARM64-looking candidate endpoints and the X48 coordinator. It does not replace the canonical fleet roster and does not authorize dispatch.

| Endpoint | vCPUs | Load average | Available RAM | Scratch observed | I/O PSI some avg10 | D-state | Decision |
|---|---:|---:|---:|---|---:|---:|---|
| ip-10-74-16-123 | 64 | 2.26 | 470 GiB | No persistent scratch mount shown | 0.00% | 0 | Resource candidate only; identity/scratch gates fail |
| ip-10-74-16-152 | 96 | 21.55 | 345 GiB | /voltmp: 9 GiB free | 0.00% | 0 | Pause: scratch below 32 GiB; load high |
| ip-10-74-16-24 | 96 | 4.81 | 344 GiB | /srv/x24-3: 670 GiB free | 0.00% | 0 | Best local research workspace; not enrolled |
| ip-10-75-48-125 | 64 | 44.60 | 481 GiB | No persistent scratch mount shown | 0.00% | 0 | Not a canonical X24 identity; pause |
| gary-i8g48 (X48) | 192 | 68.77 | 949 GiB | X48 scratch not queried in this sample | 4.87% | 34 | Coordination only |

The 10:02 sample also showed x24-152 and x24-48 with numerous long-lived Git sessions; x24-24 had active Git operations. Do not kill or overwrite those sessions. X48 had 34 D-state processes and dozens of long-running sessions. CPU PSI was low at the sample time, but load, I/O pressure, and D-state counts still argue against launching large jobs there.

The device registry showed three canonical X24 candidate identities in the prior fleet audit, plus the additional ip-10-75-48-125 endpoint whose canonical role remains unverified. Do not treat four reachable device records as four enrolled X24 workers.

The updated policy now requires:
- canonical identity attestation and a verified signed heartbeat;
- private route, private application handshake, and verified transfer-cost path;
- telemetry and heartbeat age at most 30 seconds;
- load per vCPU at most 0.75, memory at least 16 GiB;
- CPU and I/O PSI some avg10 at most 10%, full I/O PSI avg10 at most 5%, and at most two D-state processes;
- a verified persistent scratch mount with at least 32 GiB free;
- unique worker IDs, nonnegative counters, finite telemetry, and exact Boolean policy flags.

**Decision remains: dispatch disabled.** The current X24-D host is usable for local, low-footprint research in its existing checkout, but it is not an authenticated Moana worker. No inter-host artifact transfer or remote job dispatch was performed.

## Fresh connected-device and worker-config probe — 2026-12-05 14:05 UTC

This follow-up checked the current Desktop Commander device registry and bounded host configuration probes. It is intentionally conservative: a connected remote desktop is not an authenticated Kūkülü worker.

- X48 `gary-i8g48` is online, ARM64, 192 CPUs. `~/.config/kukulu-fleet` contains only `coordinator-ca.crt`; `/mnt/voltmp` is mounted from `x48scratch[/megamauix-kukulu-worker]`. No signed worker config or approved `kukulu-fleet` wrapper was found in the bounded probe. Coordinator-only.
- `ip-10-74-16-152` is online, ARM64, 96 CPUs. Its Kūkülü config directory likewise contains only `coordinator-ca.crt`; `/voltmp` is mounted from `/dev/nvme1n1[/megamauix-kukulu-worker]`. No worker identity/config was found. The mount alone is not enrollment or a lease.
- `ip-10-74-16-123`, `ip-10-74-16-24`, and `ip-10-75-48-125` are online, ARM64; no Kūkülü worker config or Moana/Kūkülü mount was found in the bounded probes.
- `lanai2` is online, x86_64, 16 CPUs; no Kūkülü worker config or Moana/Kūkülü mount was found. Do not assume its endpoint identity is interchangeable with a canonical X24 spare.
- The canonical registrations `sparking-dev-spare-secondary-x24-01`, `sparking-dev-spare-secondary-x24-02`, and `sparking-x24-spares-i8g` were offline in the device registry. The fourth worker identity is not authenticated by the connected aliases.

**Decision:** no X24 worker is currently admitted. No job was dispatched, no subagent delegation was performed, and no X48↔X24 bulk data was transferred. Do not infer same-VPC/private routing or zero AWS transfer cost from hostnames, RFC1918 addresses, or scratch mount labels. Continue only with low-priority coordinator-side review and local proof checks until canonical identity, signed enrollment, fresh health/lease, persistent scratch, and route/cost verification all pass.
