# Moana live fleet recheck — 2026-12-05 12:55 UTC

## Scope and safety

Read-only device inventory, host telemetry, and the Moana M2 local observation probe.
No worker was enrolled, no job was dispatched, no subagent was spawned, and no
inter-host artifact was transferred. The current tool surface exposes no
subagent-spawn endpoint. The authenticated Moana/Kūkülü scheduler and canonical
physical worker mapping remain unavailable.

## Observed endpoints

| Endpoint | CPUs | Load 1m | Available RAM | I/O PSI some/full avg10 | D-state | Scratch / disk | Decision |
|---|---:|---:|---:|---:|---:|---|---|
| ip-10-74-16-24 (X24 candidate) | 96 | 9.25 | 339 GiB | 35.75% / 35.31% at 12:49; 30.35% / 30.33% at probe | manual count 4 at 12:46; probe count null | /srv/x24-3 ext4, 453.44 GiB free | Blocked: I/O pressure exceeds 5% cap; D-state observation incomplete |
| ip-10-74-16-123 (X24 candidate) | 64 | 30.24 | 456 GiB | 7.18% / 6.35% at 12:46 | 19 | /home 486 GiB free | Blocked: I/O pressure exceeds 5% cap and D-state count exceeds 2 |
| ip-10-74-16-152 (X24 candidate) | 96 | 4.90 | 349 GiB | 0.65% / 0.65% at 12:46 | 0 | /home 11 GiB free, 99% used; persistent scratch not verified | Blocked: scratch/disk admission fails |
| gary-i8g48 (X48 coordinator) | 192 logical CPUs in prior config | Not refreshed | Not refreshed | Not refreshed | Not refreshed | Last documented /home full | Coordinator telemetry/config calls timed out; treat as unavailable for new work |

X24-A Moana worker probe output:
- trust: `unattested_local_observation`
- admission_decision: `not_authorized`
- architecture: `aarch64`
- load1/vCPU: approximately 0.0803
- available memory: 339.64 GiB
- CPU PSI some avg10: 0%
- I/O PSI some/full avg10: 30.35% / 30.33%
- scratch: `/srv/x24-3`, ext4, 453.44 GiB free
- D-state count: null because the probe could not produce a complete process-table observation

The probe intentionally emits no worker ID, registration, signed heartbeat,
private-route, application-handshake, transfer-cost, scheduler lease, ABI, or
kernel-digest attestation. It cannot authorize dispatch.

## Admission decision

**Dispatch remains disabled.** No current endpoint passes all gates. The three
IP aliases are not cryptographically mapped to the canonical logical roster.
The last recorded logical roster (x24-01, x24-02, x24-i8g, lanai2) conflicts
with older role policy, and the canonical x24-coordinator board remains
unavailable. Do not infer worker identity from IP, hostname, architecture, or
the user's request.

X48 remains the intended coordination hub, but the current remote calls to
gary-i8g48 timed out. Do not route around that failure with direct SSH, NAT,
public endpoints, or unapproved cross-VPC transfers. Keep bulk X48↔X24
transfer disabled until the actual private path and its cost are verified.

## Next safe steps

1. Restore X48 control-plane responsiveness and disk headroom without deleting retained evidence.
2. Resolve the canonical roster and signed physical identity mapping.
3. Restore approved Moana/Kūkülü enrollment, signed heartbeat, and fenced lease service.
4. Refresh all worker telemetry, including a complete D-state observation.
5. Verify private VPC routes, no NAT/IGW fallback, AZ/region, and transfer cost.
6. Obtain operator approval for one bounded smoke test before any dispatch.
7. Keep research local and low-footprint until every gate passes.

