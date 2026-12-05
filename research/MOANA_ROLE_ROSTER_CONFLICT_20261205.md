# Moana X24 roster conflict — dispatch blocker

**Date:** 2026-12-05  
**Status:** unresolved; canonical x24-coordinator board not accessible during this review. Dispatch must remain disabled.

## Conflicting repository snapshots

1. research/MOANA_CANONICAL_X24_ALLOWLIST_20261205.md calls the current user-confirmed logical roster:
   - x24-01 — compute candidate
   - x24-02 — compute candidate
   - x24-i8g — compute candidate
   - lanai2 — fourth compute candidate

   It says the original sparking-x24-spares registration is a separate control-plane/registration alias and explicitly excludes x24-coordinator-compute and x24-original.

2. research/moana-kernel-policy.example.json and older role-aware documentation use a different roster:
   - x24-01 — compute
   - x24-02 — observer
   - x24-i8g — repository observer
   - x24-original — control-plane witness

3. The machine inventory exposes three ARM64-looking X24 endpoints (ip-10-74-16-24, ip-10-74-16-123, ip-10-74-16-152) plus lanai2 (x86_64). None is cryptographically mapped to the canonical logical identity. lanai2 is not a fourth ARM64 X24 spare.

## Why this blocks dispatch

- The project workflow identifies the canonical x24-coordinator board as authority for task selection, ownership, and status. That board was not reachable through the connected tool surface.
- The conflicting role maps affect which hosts may execute compute, not merely display labels.
- All observed endpoints lacked the required complete signed worker enrollment and verified Kūkülü configuration.
- The policy example keeps dispatch disabled and operator approval false.
- The M1 Moana Kernel is preflight-only; it cannot execute packs or dispatch remote work.

## Required resolution

1. Read the canonical x24-coordinator board and confirm the current logical roster and each role.
2. Update the policy example, allowlist note, README, and admission tests together from that authoritative roster.
3. Match each physical endpoint to its canonical identity with signed enrollment and heartbeat.
4. Validate private route, application handshake, transfer-cost path, persistent scratch, fresh telemetry, ABI and kernel digest.
5. Obtain explicit operator approval and perform a one-worker smoke test before raising any parallel cap.

**Decision:** no worker role is inferred from IP, hostname, architecture, or a stale local policy snapshot. No ownership claim, board update, worker dispatch, cross-VPC transfer, or compile was performed.
