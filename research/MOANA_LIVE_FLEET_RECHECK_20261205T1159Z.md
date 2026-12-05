# Moana live fleet recheck — 2026-12-05 11:59 UTC

**Purpose:** refresh the Moana admission picture before any compute dispatch.
**Disposition:** fail closed; no jobs dispatched and no worker enrollment or network configuration changed.

## Coordinator

gary-i8g48 is the connected X48 coordinator (ARM64). Its Remote Desktop Commander configuration is reachable, but the historical canonical MauiMake checkout /home/ubuntu/MegaMauiX-fleet-20261130 was not present at that path, and /home/ubuntu was permission-denied to the connected process. The X48 coordinator remains control-plane only. Do not infer a writable canonical queue from a missing checkout.

## Live endpoint observations

The four currently reachable ARM64-looking IP endpoints are not equivalent to four canonical X24 worker identities. The observations below were collected from the endpoints directly.

| Endpoint | vCPU | Load average (1m) | Load/vCPU | CPU PSI some avg10 | I/O PSI some avg10 | Kūkülü evidence | Scratch evidence | Decision |
|---|---:|---:|---:|---:|---:|---|---|---|
| ip-10-74-16-24 | 96 | 8.44 | 0.088 | 0.00% | 0.07% | No ~/.config/kukulu-fleet worker config | /srv/x24-3 has 578 GiB free | Local low-footprint research only; not admitted |
| ip-10-74-16-123 | 64 | 14.36 | 0.224 | 0.00% | 11.92% | No worker config | No persistent worker scratch mount shown | Pause: I/O pressure exceeds policy |
| ip-10-74-16-152 | 96 | 5.63 | 0.059 | 0.00% | 0.51% | Only coordinator-ca.crt; no worker identity/config/token | /voltmp exists, but earlier live sample showed only about 9 GiB free | Not admitted: identity and scratch gates fail |
| ip-10-75-48-125 | 64 | 43.44 | 0.679 | 0.01% | 0.00% | No authenticated canonical X24 identity established | Not accepted as X24 scratch | Not an X24 worker; separate VPC |

The fourth connected ARM64-looking endpoint ip-10-75-48-125 is not a substitute for a canonical X24 worker. It is in a different VPC from the 10.74.16.* candidate endpoints. lanai2 is x86_64 and has no worker configuration; it is not admitted to the ARM64 X24 pool.

## Canonical identity and dispatch gates

- The canonical spare registrations for x24-01, x24-02, and x24-i8g were offline in the connected-device inventory at the start of this session.
- No authenticated mapping from the currently reachable 10.74.16.* IP aliases to those canonical worker IDs was established.
- No signed worker manifest, enrollment token, fresh signed heartbeat, private application handshake, fenced lease, or complete route-cost receipt was verified.
- X48 and the X24 candidate pool are in separate VPCs. No approved private inter-VPC route and transfer-cost attestation was verified. Do not transfer bulk artifacts or dispatch cross-VPC jobs.
- No subagent-spawn endpoint is exposed by the available remote tool surface. Do not claim delegation.

**Decision:** dispatch remains disabled. Use ip-10-74-16-24 only for bounded, local, low-footprint work in its existing checkout. Keep ip-10-74-16-123 paused due I/O PSI. Do not schedule work on ip-10-74-16-152 until authenticated enrollment and at least 32 GiB persistent scratch are verified. Do not treat ip-10-75-48-125 or lanai2 as X24 workers.

## Moana Kernel implementation status

The existing MOANA_KERNEL_DESIGN.md remains a design specification and fail-closed admission plan, not a deployed kernel or active scheduler. Preserve its Python reference backend and add Zig only after profiling identifies a sustained CPU-bound hot loop. No OS-kernel replacement, live code swapping, or arbitrary compiler launch is justified.

## Follow-up

1. Restore canonical X24 registrations and reconcile each one to an attested instance identity.
2. Complete worker enrollment through the approved Kūkülü control plane; never synthesize credentials.
3. Verify same-VPC worker transport and the X48↔X24 private route, including AZ and transfer-cost evidence.
4. Obtain fresh telemetry and verify the complete admission schema before a one-worker smoke test.
5. Enable the four-worker pool only after all four canonical identities pass admission.
6. Keep the Navier–Stokes research branch isolated from unrelated worker checkouts; merge only reviewed, tested commits.
