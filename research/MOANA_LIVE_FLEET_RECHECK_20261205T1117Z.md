# Moana live fleet recheck — 2026-12-05 11:17 UTC

**Purpose:** refresh the operational admission record before any distributed Navier–Stokes work.  
**Decision:** dispatch remains disabled. No host was enrolled, no job was launched, and no bulk artifact was transferred.

## 1. Connected device inventory

The Desktop Commander device inventory showed these relevant hosts online:

| Connected alias / OS hostname | Architecture | Observed load average | Memory | /home filesystem | Decision |
|---|---:|---:|---:|---:|---|
| ip-10-75-48-125 (X48 candidate) | aarch64 | 18.06 / 19.10 / 28.16 | 497 GiB total, 486 GiB available | 100%, 0 bytes available in df | coordinator diagnostics only; no writes/builds |
| ip-10-74-16-24 | aarch64 | 1.98 / 2.67 / 2.94 | 370 GiB total, 345 GiB available | 32%, 659 GiB available | read-only/bounded checks only until identity/admission verified |
| ip-10-74-16-123 | aarch64 | 1.81 / 1.48 / 1.27 | 494 GiB total, 470 GiB available | 33%, 647 GiB available | do not modify existing checkout; large staged deletion state |
| ip-10-74-16-152 | aarch64 | 3.83 / 6.25 / 13.08 | 370 GiB total, 347 GiB available | 100%, 174 MiB available | no writes/builds |
| lanai2 | x86_64 | 0.94 / 1.07 / 1.15 | 61 GiB total, 48 GiB available | root filesystem 8% used | no dispatch; architecture and identity unresolved |

Load values are instantaneous snapshots, not scheduler admission receipts. CPU/I/O PSI was not freshly sampled on every host in this recheck; missing telemetry must fail closed.

## 2. Canonical identity and enrollment

The canonical logical spare registrations for x24-01, x24-02, and x24-i8g were offline in the connected-device inventory. The four reachable hosts above must not be silently relabeled as those workers.

Observed configuration checks:
- ip-10-74-16-24: no moana or kukulu executable on PATH; no ~/.config/kukulu-fleet/worker.json was observed.
- ip-10-74-16-123: no moana or kukulu executable on PATH; no signed worker configuration was observed in the checked location. Its checkout has extensive staged deletions and must remain untouched.
- ip-10-74-16-152: only the coordinator CA file was observed under ~/.config/kukulu-fleet; no worker identity/config was observed.
- lanai2: no moana or kukulu executable on PATH and no worker identity/config was observed.
- X48 ip-10-75-48-125: /home is full. It is not verified as a Kūkülü worker and remains coordinator-only.

A coordinator CA file is not a worker enrollment. A reachable endpoint is not an authenticated worker. A host alias is not a canonical fleet identity.

## 3. Repository safety

- ip-10-74-16-24 has an isolated review checkout with 659 GiB free. It was used for bounded Python tests and small research notes only.
- ip-10-74-16-123 has an existing research checkout with a large staged deletion state. Do not reset, clean, checkout, or write there.
- ip-10-74-16-152 has only 174 MiB free. Do not write or build there.
- X48 ip-10-75-48-125 has /home at 100%. Do not clone, compile, or transfer artifacts there.

## 4. Network and delegation gates

No live evidence in this recheck establishes:
- canonical instance-ID-to-logical-worker mapping;
- signed worker enrollment and fresh heartbeat;
- authenticated private application handshake;
- same-VPC X24-to-X24 path;
- X48-to-X24 private inter-VPC path;
- route-table, security-group, NACL, DNS, and flow-log evidence;
- transfer-cost approval and absence of public/NAT fallback;
- persistent scratch of at least the configured minimum;
- fenced lease and worker-side resource admission.

No subagent-spawn endpoint is exposed by the current tool surface. Do not claim delegation. Do not replace the missing Moana/Kūkülü scheduler with direct SSH, arbitrary remote compiler commands, or a generic wrapper.

## 5. Decision and next steps

**Dispatch remains disabled.** Keep X48 as intended coordination hub and X24 as intended compute pool, but do not dispatch until all gates pass individually.

1. Restore X48 disk headroom without deleting retained research evidence.
2. Reconcile every online host with the authoritative canonical fleet roster.
3. Restore the approved Moana/Kūkülü runtime and signed worker enrollment.
4. Verify each worker's persistent scratch, current CPU/I/O PSI, load, memory, and active jobs.
5. Verify same-VPC X24 traffic and the actual private X48↔X24 route, including transfer-cost implications.
6. Obtain explicit operator approval for one bounded smoke test after receipts pass.
7. Scale to at most two workers initially; expand only after fresh independent admission receipts.

## 6. Research continuity

The mathematical research continues on ip-10-74-16-24 with low-resource exact-rational and analytic checks. No Python-to-Zig conversion is justified by the measured workloads. Preserve Python as the reference implementation; profile before porting any hot loop.

This snapshot is an operational status note, not an authorization to dispatch and not a claim that the requested four-worker fleet is operational.
