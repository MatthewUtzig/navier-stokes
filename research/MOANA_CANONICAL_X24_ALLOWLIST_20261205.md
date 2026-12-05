# Canonical X24 identity roster and enrollment gate

**Date:** 2026-12-05  
**Status:** user-confirmed logical roster; physical endpoint mapping and worker enrollment remain unverified; dispatch disabled.

## Canonical logical compute roster

The current user-confirmed four-worker roster is:
- `x24-01` — compute candidate;
- `x24-02` — compute candidate;
- `x24-i8g` — compute candidate;
- `lanai2` — fourth compute candidate.

The original `sparking-x24-spares` registration is a separate control-plane/registration alias, not a compute worker. The stale `x24-coordinator-compute` and `x24-original` worker identities are not part of the current compute roster.

These are logical identities, not assertions that any currently reachable Desktop Commander device has been cryptographically matched to them. In particular, the currently reachable lanai2 endpoint reports x86_64; its runtime ABI and task compatibility must be independently attested before it can run any task.

## Observed state

The connected inventory exposes endpoints `ip-10-74-16-24`, `ip-10-74-16-123`, `ip-10-74-16-152`, and `lanai2`, but no authenticated mapping from those endpoint labels to the four canonical logical identities has been established.

- `ip-10-74-16-24`: low load, 96 logical CPUs, about 662 GiB free on `/srv/x24-3`; no Kūkülü worker config or signed enrollment.
- `ip-10-74-16-123`: low load, but no Kūkülü worker config or signed enrollment; persistent worker scratch not verified.
- `ip-10-74-16-152`: Kūkülü coordinator CA material only, no worker config/token; high load and almost-full scratch.
- `lanai2`: x86_64 endpoint with no worker config; architecture-specific ABI validation is required.
- `gary-i8g48`: canonical X48 coordinator; high I/O pressure and many D-state processes in the latest observation. No new large workload was started there.

The separate `ip-10-75-48-125` endpoint is not substituted for X48 or for a canonical X24 identity.

Hostnames, IP addresses, architecture, and local telemetry are not substitutes for pinned identities, signed heartbeats, private VPC routes, or transfer-cost attestation.

## Admission policy

`moana_admission.evaluate_worker` uses a role-aware `worker_pool.worker_roster` mapping. The mapping contains exactly the four logical compute identities above, each with role `compute`. Admission still requires exact worker ID and signed role, authenticated registration, identity attestation, signed heartbeat, private route, private application handshake, transfer-cost verification, fresh telemetry, persistent scratch, resource limits, compatible ABI, verified kernel digest, and operator approval.

The example policy retains:
- dispatch disabled and operator approval false;
- two-worker initial/active parallel cap;
- four-worker absolute cap;
- one job and one CPU slot per worker;
- CPU, I/O PSI, memory, D-state, scratch, heartbeat, and telemetry freshness gates;
- public worker-hub traffic disabled.

The logical roster does not enroll a worker, authenticate a physical endpoint, establish a VPC route, or enable dispatch.

## Next deployment steps

1. Match each physical endpoint to one canonical identity using the authenticated control plane.
2. Install the approved Kūkülü wrapper and signed worker configuration through the supported enrollment process.
3. Verify coordinator-pinned identity, signed heartbeat, private application handshake, and transfer-cost path.
4. Verify persistent scratch and fresh CPU/I/O PSI, load, memory, and D-state telemetry.
5. Validate the ARM64/x86_64 plugin ABI for each worker and task.
6. Run a single-worker smoke test only after all gates and operator approval pass.
7. Increase the active parallel cap only after independent admission receipts exist for each dispatched worker.

**Decision:** the four logical compute identities are configured, but no physical worker is admitted and remote dispatch remains disabled.


## Roster reconciliation blocker
This logical roster conflicts with the role map in research/moana-kernel-policy.example.json and older role-aware documentation, which assign x24-02 and x24-i8g observer roles and use x24-original as a control-plane witness. The canonical x24-coordinator board must resolve this discrepancy before any role is inferred or dispatch is enabled. See [MOANA_ROLE_ROSTER_CONFLICT_20261205.md](MOANA_ROLE_ROSTER_CONFLICT_20261205.md). Until then, this file is an inventory claim only, not a worker admission or dispatch authorization.


## Superseding instruction — four physical X24 workers (2026-12-05 19:03 UTC)

The latest user instruction for the Navier–Stokes research fleet explicitly requests four X24 instances. For this programme, the Moana policy now requires four logical slots x24-01 through x24-04, each with architecture aarch64 and an instance type ending in .24xlarge. This supersedes the earlier candidate interpretation that included x24-i8g and lanai2 as interchangeable compute candidates.

Do not silently map the earlier candidates into the new four-X24 roster. Read-only IMDSv2 observations at approximately 19:15 UTC positively identified only two connected physical .24xlarge hosts (both m8gd.24xlarge). The other connected candidates were r8gd.16xlarge, i4g.16xlarge, and m7i.4xlarge; none qualifies as an X24 under the new policy. The two m8gd.24xlarge endpoints are not yet bound to canonical worker IDs by signed enrollment.

The policy example remains dispatch-disabled and now pins required_worker_architecture=aarch64 and required_worker_instance_type_suffix=.24xlarge. See MOANA_X24_FOUR_WORKER_IDENTITY_REFRESH_20261205T1920Z.md for the complete identity, VPC, resource, and dispatch audit.
