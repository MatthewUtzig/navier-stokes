# Moana preflight: non-finite telemetry hardening

**Date:** 2026-12-05  
**Classification:** verified software-validation improvement; not a mathematical blow-up result and not a live scheduler.

## Finding

Python's standard JSON decoder accepts the non-standard numeric tokens `NaN`, `Infinity`, and `-Infinity` by default. The previous preflight helper accepted every Python `int` or `float` except booleans. Consequently, NaN could pass presence checks and then evade threshold comparisons because comparisons such as `NaN > limit` and `NaN < required` are false. Infinite values could also be accepted as apparently sufficient memory, CPU count, heartbeat TTL, or policy thresholds.

Negative CPU/I/O pressure samples are physically invalid but were not rejected on all worker paths. The private-path allowlist check also accepted additional unknown values despite its documented exact allowlist.

## Change

- `_number` now accepts only finite JSON-compatible integers/floats (excluding booleans), and fails closed on overflow.
- `_nonnegative_number` is used for coordinator metrics and worker CPU/I/O PSI.
- The allowed network-path kinds must be exactly `same_vpc`, `vpc_peering`, and `transit_gateway`; duplicate, unknown, and public kinds are rejected.
- Regression tests cover NaN, positive/negative infinity, very large integers, negative pressure, and an injected public path kind.

## Validation

Run from `infra/moana-kernel`:

```sh
python3 -B -W error test_preflight.py
python3 -B -W error preflight.py --manifest workers.template.json
```

The unit suite passed **20 tests**. The unconfigured worker template returned the expected fail-closed exit code **2** and reported zero ready workers. `git diff --check` passed.

## Operational boundary

This preflight is an additional local guard; it does not replace the installed Moana/Kūkülü scheduler, authenticate worker identities, verify VPC routes, or dispatch work. No worker was enrolled, no remote task was launched, and no admission gate was bypassed. The four-x24 fleet remains observation-only until the signed identity, heartbeat, private-route, scratch, telemetry, and operator-approval gates pass.
