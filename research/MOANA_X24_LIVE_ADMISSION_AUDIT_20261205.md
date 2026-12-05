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
