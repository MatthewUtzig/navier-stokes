# Moana worker enrollment v0.93

**Status:** staged contract; not deployed. Worker dispatch remains disabled until the matching Moana runtime, signed roster, real provider identities, private routes, and leases are verified.

## Roles and authority

- `x48-coordinator`: control-plane only. It is never a compute worker.
- `x24-compute`: may receive a bounded job only after every admission check passes.
- `x24-observer`: may report telemetry and inspect artifacts; never dispatchable.
- `control-plane`: witness/coordination role; never dispatchable.

The validator returns `dispatchable=true` only when the receipt is admitted and the pinned role is exactly `x24-compute`. A hostname, private IP, directory name, or caller-supplied boolean never establishes a role.

## Required enrollment chain

1. Match the worker ID, role, architecture, AWS instance ID, region, AZ, VPC, and subnet against a pinned roster whose SHA-256 is independently verified.
2. Verify the role certificate, validity window, and roster binding.
3. Verify the AWS provider identity document using a trusted verifier callback.
4. Verify a private route receipt and TLS reachability from the coordinator. Same-AZ is the default. Cross-AZ data transfer requires explicit policy and receipt approval.
5. Validate fresh, signed health telemetry against the admission policy.
6. Verify an allowlisted tracker endpoint and a signed, unexpired, worker-bound lease.
7. Verify the Ed25519 receipt signature over the canonical signed payload. Hash fields and booleans are inputs to trusted verifiers, not proof by themselves.

All four verifier callbacks (receipt signature, provider identity, private route, lease) are mandatory. Missing callbacks, exceptions, false results, unknown fields, invalid types, or stale telemetry fail closed. The module performs no network calls and launches no processes.

## Health telemetry in v0.93

The receipt must include:
- free worker scratch bytes;
- total and available memory bytes (available must not exceed total);
- root filesystem used percentage;
- CPU PSI `some avg10`;
- I/O PSI `some avg10` and `full avg10`;
- CPU busy percentage over five minutes;
- D-state process count;
- one-minute load and CPU count;
- timezone-aware `telemetry_captured_at`.

The validator rejects booleans masquerading as numbers, NaN, infinity, negative/out-of-range percentages, naive timestamps, timestamps in the future, and telemetry older than the policy's freshness limit. The timestamp is part of the signed receipt payload.

## X48 / four-X24 conservative profile

`AdmissionPolicy.x48_four_x24(...)` encodes:
- at least 128 GiB free worker scratch;
- at least 32 GiB available memory;
- root usage at most 85%;
- CPU PSI and I/O PSI at most 5%;
- load at most 0.5 per logical CPU;
- CPU busy at most 85% over five minutes as a secondary cap;
- zero D-state processes;
- telemetry no older than 15 seconds;
- same AZ required; cross-AZ transfer disabled;
- one CPU slot and four GiB per job, at most two global jobs and one per worker in the coordinator policy.

The four X24 entries in the policy template are placeholders and all start disabled. They are not identities or enrollment receipts. A fourth real worker is not assumed to exist until a signed roster and provider identity prove it.

## Test boundary

The Python tests exercise policy logic with deterministic fake verifier callbacks. They do **not** cryptographically verify AWS identity, TLS/private routing, Ed25519 signatures, or leases; those require trusted production callbacks and integration tests against the pinned Moana release. The standalone template tests validate only the staged JSON policy. No test in this repository enables live dispatch.
