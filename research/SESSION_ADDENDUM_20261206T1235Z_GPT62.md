# Navier–Stokes research session addendum — 2026-12-06 12:35 UTC

This addendum supersedes the earlier session checkpoint's certificate-verification and exact-interval status.

## Additional merged work

| PR | Change | Verification |
|---|---|---|
| #1017 | Static audit of the independent Alpöge–Buckmaster verifier; identified interval multiplication/equality and proof-completeness blockers | 3/3 dependency-free semantic probes |
| #1019 | Outward dyadic square-root bounds in the exact-rational interval kernel | 12/12 tests at merge |
| #1020 | Exact conversion of Arb lower/upper dyadic endpoints into rational intervals | 15/15 tests at merge |
| #1021 | Exact rational hull for custom intervals with Arb-valued endpoints | 17/17 tests at merge |
| #1022 | Small-matrix interval determinant enclosure and fail-closed invertibility predicate | 23/23 tests at merge |
| #1023 | Randomized determinant-containment properties | 25/25 tests at merge; 400 determinant sample checks |

The exact interval suite now has 25 tests. It also contains 250 deterministic random product-box samples. The separate research suites from PRs #1010, #1012, #1013, #1014, #1015 and #1017 have 31 tests. Current distinct test count across those suites is 56.

## Independent verifier audit

Static inspection of `JCMax1A1/ns-cert-verifier` found:
- Python built-in min/max used on partially ordered Arb balls inside custom interval multiplication.
- Binary64 conversion used for interval equality.
- Several named Appendix B checks only verify field presence or caller-supplied assertions rather than recomputing the mathematical obligations.
- The JSON schema is not invoked by the structural verifier path.

These are defects or incompletenesses in the independent verifier implementation, not a refutation of the paper. The actual certificate is unavailable, and the real python-flint package is not installed on the inspected X24 worker. No full verifier run was possible.

## Exact rational reference kernel

The existing repository interval kernel now supports outward dyadic square roots, exact Arb endpoint conversion via lower()/upper()/man_exp(), exact product hulls for Arb-valued endpoint balls, and exact interval matrix determinants using subset dynamic programming. Invertibility is certified only when the determinant enclosure excludes zero. The helper is designed for small matrices; interval dependency can make it inconclusive.

Fake-Arb adapters validate the API contract but do not substitute for a real python-flint cross-library test. The next verifier task is to install the pinned dependency in an isolated scratch environment and compare actual Arb operations against the exact-rational reference.

## Moana status remains unchanged

PR #1014 added host-side input/output buffer limits (64 MiB default, 256 MiB hard maximum). These caps are not a native execution sandbox. The Moana four-worker admission gate remains closed: only two X24-class hosts are online, the true X48 coordinator is not inspectable at present, and the remaining registered spares are offline. No cross-host dispatch or subagent job was started.

## Next highest-value tasks

1. Obtain the actual Alpöge–Buckmaster certificate and pinned verifier dependencies.
2. Run the exact Arb endpoint adapter against the real python-flint build.
3. Replace custom interval multiplication/equality with proven outward endpoint operations.
4. Recompute every certificate condition rather than accepting declarative Boolean flags or supplied cell values.
5. Apply the exact determinant enclosure to the actual certificate matrix once published.
6. Restore X48 and the four-worker Moana admission prerequisites before distributed numerical work.

All mathematical profile and physical-time conclusions remain conditional on their stated profile, recurrence, and tracking hypotheses. No unforced blow-up theorem is claimed.