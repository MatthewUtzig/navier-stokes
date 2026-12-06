# Exact rational hull for custom intervals with Arb-valued endpoints

**Date:** 2026-12-06
**Status:** exact-rational adapter with fake-Arb regression tests; real python-flint runtime compatibility remains pending.

## Purpose

The independent certificate verifier stores each custom interval endpoint as an Arb ball. This extension adds a conservative conversion of such uncertain endpoints into a single exact rational interval and computes the product hull with the repository's exact rational arithmetic.

For an interval whose lower endpoint is itself enclosed by Arb ball L and whose upper endpoint is enclosed by Arb ball H, the adapter uses `lower(L)` as the global lower bound and `upper(H)` as the global upper bound. It then multiplies the resulting rational intervals by taking the exact minimum and maximum of all four endpoint products.

This avoids applying Python's built-in min/max to overlapping Arb balls and ensures the product hull is computed from exact rational endpoint values.

## Verification

The 17-test suite includes two new tests: overlapping endpoint balls produce the full exact product hull, and any inexact endpoint conversion is rejected. All prior exact arithmetic, dyadic square-root, and adapter tests remain in place.

## Limitations

Fake Arb endpoints test the adapter contract, not a specific FLINT build. The target X24 lacks python-flint, so a real-library comparison remains outstanding. This adapter does not complete the certificate's analytic inequalities.