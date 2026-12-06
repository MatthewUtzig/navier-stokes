# Moana admission v7: shared-memory mount is a required resource

Date: 2026-12-06 UTC

## Change

The worker and coordinator admission checks now require the exact integer
metric `shm_free_bytes`. Both default policy floors are 2 GiB. Missing,
malformed, fractional, or negative values fail closed; a value below the floor
rejects the worker or the entire dispatch plan. The example policy schema is
bumped to `moana-admission-policy-v7`.

The check uses integer arithmetic rather than coercing byte counts through
floating point.

## Why

The live fleet audit found `/dev/shm` exhausted on the X48 hub even though
the host-level memory counters were not equivalent to shared-memory
availability. A scheduler that checks RAM, scratch, root, and home but omits
the shared-memory mount can admit work that cannot create its IPC or
temporary shared-memory objects.

The local resource governor separately uses `shm_free_gib` for soft
throttling and hard pause. This admission gate is the hard floor on the
dispatch path.

## Telemetry contract

The caller must report free bytes on the actual `/dev/shm` mount, for example
`f_bavail * f_frsize` from `statvfs("/dev/shm")`. Do not substitute
`MemAvailable`, a different tmpfs, or a stale cached value. Bind the sample
to the worker/coordinator identity and timestamp in the trusted telemetry
receipt; the pure admission evaluator does not authenticate that receipt.

## Validation

- 67 `test_moana_admission.py` tests pass.
- Regression cases cover worker low/missing/fractional metrics and
  coordinator low/missing metrics.
- The example policy remains disabled and operator approval remains false.
- This patch does not enable dispatch or alter VPC routing.

## Limitation

The production telemetry collector must populate the new field before any
worker can be admitted. Until then, the correct behavior is fail-closed.
