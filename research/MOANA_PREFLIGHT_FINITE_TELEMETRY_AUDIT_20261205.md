# Moana preflight finite-telemetry hardening

**Date:** 2026-12-05
**Branch:** research/moana-preflight-finite-telemetry-20261205
**Scope:** four-X24 admission preflight prototype only; no worker dispatch.

## Finding

The existing preflight test suite passed 12 tests, but its numeric predicate accepted any Python int or float except bool. In IEEE-754 arithmetic, comparisons with NaN are false. As a result, invalid telemetry could evade upper-bound checks.

The defect was reproduced before the patch:
- worker heartbeat age = NaN: accepted;
- worker CPU PSI = NaN: accepted;
- worker I/O PSI = -1: accepted;
- coordinator CPU PSI = NaN: accepted;
- coordinator available memory = +infinity: accepted.

## Change

The preflight now:
1. accepts only finite, nonnegative numeric values and fails closed on overflow when converting extremely large integers for finite-number checks;
2. rejects NaN, positive/negative infinity, negative metrics, and booleans in numeric fields;
3. requires exact integer types for schema version, fixed policy counts, coordinator job/slot limits, and worker CPU-core counts;
4. requires the private-path allowlist to equal exactly same_vpc, vpc_peering, and transit_gateway;
5. rejects non-object manifest and coordinator-metrics inputs without raising an exception.

Regression tests cover the original reproductions, non-finite policy thresholds, boolean-as-integer cases, unlisted public path kinds, malformed top-level objects, and extremely large integer telemetry.

## Validation

- python3 infra/moana-kernel/test_preflight.py: 19 tests passed.
- The unconfigured workers.template.json still reports BLOCKED and exits 2, as required.
- git diff --check: passed.
- No worker process, job, private transfer, or public egress was started.

## Operational boundary

This is an additional local preflight, not the authenticated Moana/Kūkülü scheduler. The currently observed hosts still lack verified canonical worker enrollment, signed heartbeat, and a complete private-route/transfer-cost attestation. This patch does not enable dispatch and must not be used to bypass those requirements.
