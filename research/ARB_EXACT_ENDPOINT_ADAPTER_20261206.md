# Exact conversion bridge from Arb balls to rational interval endpoints

**Date:** 2026-12-06
**Status:** adapter implementation with fake-API tests; actual python-flint runtime comparison remains pending because the dependency is unavailable on the inspected worker.

## Method

python-flint documents that `arb.lower()` and `arb.upper()` return exact floating-point Arb values rounded outward, and that `man_exp()` exposes an exact finite value as an integer mantissa times a power of two. The new `arb_ball_to_interval()` adapter therefore:

1. obtains the exact outward lower and upper Arb endpoints;
2. rejects endpoints that are not exact;
3. extracts `(mantissa, exponent)` from each endpoint;
4. converts each dyadic exactly to `Fraction`, without decimal formatting or Python float conversion;
5. returns the existing `RationalInterval` enclosure.

This makes the repository's exact-rational kernel a potential independent oracle for Arb enclosure arithmetic. It also avoids the binary64 precision loss identified in the external verifier audit.

## Verification

The 15-test suite includes fake Arb endpoint objects to verify exact positive and negative dyadic conversions, rejection of inexact endpoints, and all previous rational/square-root invariants.

## Limitation

The adapter has not yet been exercised against the installed python-flint package on a real worker. The target X24 lacks python-flint, so the fake-API tests verify the adapter contract but not binary compatibility with a particular FLINT build. The next validation step is to install the pinned dependency in an isolated scratch environment and compare enclosure containment on actual Arb balls.