# Navier–Stokes session addendum — 2026-12-06 12:55 UTC

## Moana native ABI integration

PR #1026 adds an optional Linux C shared-library fixture implementing Moana ABI v1. It exercises real ctypes loading, ABI structure layout, self-test, byte round-trip, zero-length payload, native capacity errors, and host-side buffer caps. The test was executed on X24-24 with the system C compiler.

The fixture uses a permissive manifest callback only in the test. Production code continues to require signed-manifest verification. This validates the ctypes ABI path; it does not validate Zig code generation, native sandboxing, or Graviton assembly.

## Current merged Moana changes

- #1014: host-side input/output buffer caps (64 MiB default, 256 MiB hard maximum).
- #1024: strict integer-only output capacity validation.
- #1026: native C ABI smoke test.

## Current exact-arithmetic and certificate-verification changes

- #1017: static audit of the independent certificate verifier.
- #1019: outward dyadic square-root bounds.
- #1020: exact Arb endpoint-to-rational adapter.
- #1021: exact rational hull for Arb-valued interval endpoints.
- #1022: interval matrix determinant enclosure and fail-closed invertibility predicate.
- #1023: randomized determinant containment tests.
- #1025: optional real python-flint integration test (skipped locally because python-flint is unavailable).

All mathematical findings remain conditional on their stated hypotheses. The certificate remains unavailable; no full independent verifier run or blow-up theorem is claimed. Moana four-worker dispatch remains disabled pending exact worker identities, healthy disks, true X48 availability, and attested private VPC routing.