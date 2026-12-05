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


## Fresh read-only observation — 2026-12-05 10:59 UTC

The new Moana M2 worker probe was run locally on ip-10-74-16-24; equivalent read-only shell telemetry was sampled on the other connected candidates and coordinator. These are raw observations, not authenticated worker receipts.

| Endpoint | vCPUs | Load 1m | Available RAM | Scratch / disk | CPU PSI some avg10 | I/O PSI some/full avg10 | D-state | Kūkülü config |
|---|---:|---:|---:|---|---:|---:|---:|---|
| ip-10-74-16-24 | 96 | 1.85 | 345 GiB | /srv/x24-3: 662 GiB free, ext4 | 0.00% | 0.00% / 0.00% | 0 | absent |
| ip-10-74-16-123 | 64 | 2.35 | 470 GiB | /home: 647 GiB free; no persistent worker scratch verified | 0.00% | 0.00% / 0.00% | 0 | absent |
| ip-10-74-16-152 | 96 | 22.27 | 338 GiB | /voltmp: 3.8 GiB free, 100% used | 0.00% | 0.00% / 0.00% | 0 | coordinator CA only |
| lanai2 | 16 | 1.33 | 48 GiB | root filesystem: 1.8 TiB free | 0.00% | 0.68% / 0.67% | 0 | absent |
| gary-i8g48 (X48) | 192 | 92.70 | 1.0 TiB | /srv/x48: 172 GiB free, 93% used | 0.00% | 11.66% / 9.23% | 56 | coordinator CA only |
| ip-10-75-48-125 | 64 | 33.82 | 487 GiB | /home: 0 GiB free, 100% used | 0.00% | 0.00% / 0.00% | 0 | absent |

The x24-24 probe JSON explicitly marked trust=unattested_local_observation and admission_decision=not_authorized. It omitted all trusted identity, route, heartbeat, transfer-cost, scheduler, ABI, and kernel-digest attestations.

**Scheduling decision:** keep x24-24 as the only practical local research workspace in this sample, but do not dispatch it as a Moana worker. x24-123 has good instantaneous CPU/I/O telemetry but still lacks worker identity and a verified persistent scratch mount. x24-152 remains blocked by high load and almost-full scratch. lanai2 is x86_64 and has no worker registration; do not mix it into the ARM64 pool without a separately validated ABI. X48 is coordinator-only and must not receive more heavy jobs: I/O PSI exceeds policy, 56 D-state processes are present, and its data volume is 93% full. ip-10-75-48-125 is not a canonical worker and its home filesystem is full.

No worker was enrolled, no job was dispatched, no private artifact was transferred, and no process was terminated.
