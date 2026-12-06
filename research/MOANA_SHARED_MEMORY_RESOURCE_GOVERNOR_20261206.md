# Moana local governor: shared-memory admission gate

Date: 2026-12-06

## Change

The per-worker `recommend_budget` helper now requires a fresh `shm_free_gib`
metric and has independent soft/hard free-space floors for the shared-memory
filesystem. The defaults are 8 GiB (throttle new work) and 2 GiB (pause new
work). Missing, malformed, non-finite, or negative shared-memory telemetry
fails closed. An inconsistent hard/soft policy also pauses admission.

This closes a specific gap exposed by the live X48 audit: RAM availability
does not imply that `/dev/shm` has capacity. A tmpfs can be exhausted while
the host still reports substantial available memory.

## Telemetry contract

The caller must measure the actual `/dev/shm` mount, not infer it from
`MemAvailable` or a generic scratch directory. Normalize
`f_bavail * f_frsize / 2^30` (or an equivalently documented available-byte
counter) to `shm_free_gib`. Bind the sample to the worker identity and
sample timestamp in the upstream signed telemetry envelope. Do not round a
missing measurement to zero or reuse a stale sample.

The existing Moana VPC handoff gate separately validates `shm_free_bytes`.
This patch extends the local task-budget helper; it does not replace worker
identity, route, lease, signature, mount-identity, or task-manifest admission.

## Validation

- `python3 -B -m unittest -v test_moana_resource_governor.py`: 17 tests pass.
- Added coverage for soft throttling, hard pause, missing telemetry, and
  inconsistent thresholds.
- The governor remains a pure recommendation function: it does not start,
  stop, or dispatch jobs.

## Limitations

No live telemetry collector or production dispatcher was changed here.
Deployment must ensure the caller supplies the normalized metric. This
commit does not authorize fleet dispatch and does not establish that the
current X24/X48 fleet is resource-admissible.
