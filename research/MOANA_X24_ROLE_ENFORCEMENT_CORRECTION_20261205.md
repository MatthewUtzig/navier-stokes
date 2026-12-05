# Moana X24 role-enforcement correction — current roster

**Date:** 2026-12-05
**Status:** supersedes the earlier inferred observer/witness mapping; dispatch remains disabled.

## Authoritative logical roster

The current user-confirmed four compute candidates are `x24-01`, `x24-02`, `x24-i8g`, and `lanai2`. The prior mapping that classified x24-02 as observer-only, x24-i8g as repository-observer, x24-original as control-plane-witness, and lanai2 as auxiliary was not a user-confirmed worker roster and must not override the current instruction.

The original `sparking-x24-spares` registration remains a separate control-plane/registration alias and is not a compute worker. `x24-coordinator-compute` and `x24-original` are not canonical compute IDs.

## Enforcement

The role-aware `worker_roster` remains fail-closed and now maps exactly the four canonical compute identities to role `compute`. A non-compute signed role, unknown identity, or stale host alias is rejected. This policy change does not imply that a physical endpoint has been mapped to a logical identity.

The currently reachable lanai2 endpoint reports x86_64, so its runtime ABI and per-task compatibility must be independently verified. All four candidates still require authenticated enrollment, signed heartbeat, private VPC route and application handshake, transfer-cost verification, fresh resource telemetry, persistent scratch, kernel ABI/digest verification, and operator approval.

## Deployment boundary

Dispatch remains disabled. No worker is enrolled or substituted by hostname/IP inference. The four-worker roster is configured as policy; physical identity and capacity admission remain pending.
