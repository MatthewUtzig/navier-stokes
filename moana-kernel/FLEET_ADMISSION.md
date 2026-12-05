# Moana X48/X24 fleet admission

This is a fail-closed preflight gate for the requested topology:

- one X48 control-plane hub;
- exactly four X24 compute workers;
- private IPv4 transport within one VPC and one availability zone;
- no public bulk-data egress;
- one CPU thread and one concurrent job per worker.

The module is deliberately a **validator, not a dispatcher**. It does not SSH,
copy files, launch processes, or make network requests. A dispatcher must call
`validate_fleet(roster, probe)` and refuse to start unless
`dispatch_ready == true`.

## Admission policy

The roster must contain the exact five-node topology and be manually approved
as the canonical device/IP roster. The network declaration must affirm that
the private route has been verified, all nodes share a VPC and AZ, and bulk
sync does not use public egress.

A fresh probe must exist for every rostered node. Default hard limits:

| Signal | Admission limit |
|---|---:|
| CPU PSI avg10 | <= 5% |
| Memory PSI avg10 | <= 5% |
| I/O PSI avg10 | <= 5% |
| 1-minute load / vCPU | <= 0.75 |
| D-state processes | 0 |
| Available memory | >= 1024 MiB |
| Scratch free | >= 2048 MiB |
| Probe age | <= 300 seconds |
| Worker CPU threads | 1 |
| Worker concurrency | 1 |

The roster may choose stricter limits, but cannot weaken these ceilings.

## Run

From the repository root:

```bash
python3 -B moana-kernel/fleet_admission.py \
  moana-kernel/fleet.example.json \
  moana-kernel/probe.example.json
```

The example roster intentionally has `canonical_roster_approved=false` and
`private_route_verified=false`; it must be rejected. It contains placeholders,
not actual device IDs, addresses, VPC identifiers or availability zones.

To enable the real fleet, an operator must replace all placeholders with the
canonical X48/X24 device IDs and private network data, verify the private route
and same-AZ placement, approve the canonical roster, and generate a fresh probe
for all five devices. The validator does not infer or invent those details.

## AWS traffic note

Private-IP-only traffic in a VPC avoids routing bulk synchronization over the
public internet. Same-AZ placement is also required by this gate to avoid
common cross-AZ transfer charges. Actual billing depends on the precise AWS
service, route, endpoint and traffic path; verify the account's topology and
pricing before large transfers.

## Safety properties

- Any missing, extra, offline, duplicated or unhealthy node rejects the whole
  fleet; there is no partial dispatch.
- A stale probe rejects the fleet.
- Public bulk egress, unverified private routes, VPC/AZ mismatches and
  unapproved rosters reject the fleet.
- The result always reports `dispatch_started=false`.
- No subagent or remote worker is launched by this module.

The current Moana deployment remains observation-only until the real canonical
roster and live probes pass this gate.

### All-or-nothing eligibility invariant

The result's `eligible_worker_ids` is empty whenever fleet admission is
rejected, even if some individual nodes pass their local checks. Inspect
`node_reports` for diagnostics, not a partial dispatch set. A successful
preflight still does not replace authenticated admission or a fenced lease.
