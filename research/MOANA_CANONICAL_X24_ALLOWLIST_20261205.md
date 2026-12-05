# Canonical X24 identity allowlist and enrollment gate

**Date:** 2026-12-05  
**Status:** policy hardening and deployment inventory; dispatch remains disabled.

## Purpose

Bind Moana admission to the four canonical logical worker identities rather than accepting any reachable host label or private IP as a worker identity.

The coordinator's pinned roster is role-aware:
- `x24-01`: conditional compute, only after admission;
- `x24-02`: observer-only;
- `x24-i8g`: repository observer;
- `x24-original`: control-plane witness, not a compute worker.

Only `x24-01` is eligible for compute dispatch. These are logical enrollment identities, not assertions that a currently reachable Desktop Commander device has been cryptographically matched to one of them.

## Observed state

The current device inventory exposes reachable endpoints `ip-10-74-16-24`, `ip-10-74-16-123`, and `ip-10-74-16-152`. The available observations do not authenticate those endpoints as any particular canonical worker. The original x24 registration is the control-plane witness; it is not an additional compute identity. The MainPC intake path is distinct from ordinary shell access.

At inspection:
- `ip-10-74-16-24` had low load and a large persistent scratch filesystem, but no Kūkülü wrapper or signed worker config was present.
- `ip-10-74-16-123` had low load, but no Kūkülü wrapper or signed worker config was present.
- `ip-10-74-16-152` had a Kūkülü wrapper, but its worker configuration was missing. Its current load was elevated and its `health` / `workers` commands failed closed because `~/.config/kukulu-fleet/worker.json` was absent.
- `gary-i8g48` is the canonical X48 hub. Its observed load was high and it had extensive existing Git activity; no new large workload was started there. The separate `ip-10-75-48-125` endpoint is not treated as X48 or as an enrolled X24 identity.

The device labels and private IP addresses are not substitutes for pinned worker identities, signed heartbeats, or VPC/transfer-cost attestation.

## Admission change

`moana_admission.evaluate_worker` now requires `worker_pool.worker_roster` to be a nonempty role mapping and rejects any worker whose logical ID or signed role does not exactly match it. Only the `compute` role is admitted for compute tasks. The current pinned roster is `x24-01` (conditional compute), `x24-02` (observer), `x24-i8g` (repository observer), and `x24-original` (control-plane witness). This corrects the over-broad compute allowlist merged in PR #283.

The example policy retains:
- dispatch disabled;
- operator approval false;
- two-worker initial/active parallel cap;
- four-worker absolute cap;
- identity, signed heartbeat, private-route, handshake, transfer-cost, telemetry, scratch, and resource checks.

The allowlist does not enroll a worker, attest a host, create a VPC route, or enable dispatch.

## Next deployment steps

1. Match each physical endpoint to one canonical identity using the authenticated control plane.
2. Install the approved Kūkülü wrapper and signed worker configuration through the supported enrollment process.
3. Verify coordinator-pinned identity, signed heartbeat, private application handshake, and transfer-cost path.
4. Verify persistent scratch and fresh CPU/I/O PSI, load, memory, and D-state telemetry.
5. Run a single-worker smoke test only after all gates and operator approval pass.
6. Increase the active parallel cap only after all four workers have independent admission receipts.

**Decision:** this change makes identity matching stricter and the four-worker roster explicit. It intentionally does not activate remote dispatch.