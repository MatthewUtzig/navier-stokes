# Moana pinned X24 role policy correction

**Status:** policy correction; observation only; no worker dispatch authorized by this note.

This note supersedes earlier Moana examples that classified all reachable ARM64 hosts, or lanai2, as interchangeable compute workers. Host reachability, hostname, private IP, architecture, and scratch-directory names do not establish a canonical worker identity.

## Canonical four-X24 roster

| Canonical identity | Pinned role | Permitted activity |
|---|---|---|
| x24-01 | conditional-compute | Bounded compute only after full Moana/Kukulu admission |
| x24-02 | observer-only | Read-only telemetry and process observation |
| x24-i8g | repository-observation | Read-only repository inspection; no commits or pushes |
| x24-original | control-plane-witness | Read-only queue, admission, and control-plane observation |

`sparking-x24-spares` is a control-plane alias for `x24-original`; it is not a fifth worker or a compute identity.

`lanai2` is an auxiliary coordinator-compute node outside the pinned X24 roster. It must never count as, replace, or be dispatched as the fourth X24.

## Admission and scheduling invariants

- Only `x24-01` has the `conditional-compute` role.
- The initial, active, and absolute parallel-compute caps are all one; each compute worker is limited to one job and one CPU slot.
- The example policy remains `dispatch_enabled=false` and `operator_approval=false`.
- A role label is not admission. Require authenticated registration, pinned identity attestation, signed fresh heartbeat, verified private route and application handshake, verified transfer-cost path, same-AZ policy compliance, persistent scratch verification, and fresh CPU/memory/I/O pressure telemetry.
- Never infer canonical identity from a hostname or IP address. The currently reachable Desktop Commander endpoints are not automatically authenticated Moana worker registrations.
- Keep repository mirrors on X24 read-only. X48 remains authoritative for task state, canonical repository integration, commits, merges, and pushes.
- Use Kūkülü admission and the shared serial MauiMake coordinator for any compilation. Do not bypass either queue.
- Keep worker traffic on verified private VPC paths. Do not start bulk synchronization until the route and transfer-cost attestations are valid.

## Delegation boundary

The current connected tool set exposes remote host execution and the Moana admission planner, but no independent subagent-spawn endpoint. Do not claim subagent delegation or launch work on observer roles. The Moana planner is a dry-run/admission component; a future dispatch adapter must preserve these role checks and remain disabled until explicitly approved.

## Why this correction is necessary

The previous policy example incorrectly treated `x24-02`, `x24-i8g`, and `lanai2` as compute workers and excluded `x24-original`. That contradicted the pinned fleet roles and could have caused observer or auxiliary hosts to receive compute assignments. The corrected policy is deliberately fail-closed and caps compute parallelism at one.
