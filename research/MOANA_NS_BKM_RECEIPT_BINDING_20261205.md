# Moana NS physical BKM receipt binding v1

Date: 2026-12-05. Status: pure domain adapter, not deployed.
Dependencies: PRs #485, #498 and #512. This adapter addresses the
cross-trajectory mixing hazard identified in those conditional theorems.

## Contract

Before aggregating interval mass receipts, the trusted coordinator
pins a single immutable physical trajectory scope. It binds:

- classical 3D unforced Navier–Stokes equation and R3 or T3 domain;
- domain-parameter, initial-data, trajectory and physical-clock SHA-256
  identifiers (the semantics of these identifiers are externally checked);
- exact positive viscosity, physical time origin, and terminal time.

Each receipt binds the scope digest, a unique receipt ID, lower/upper
kind, physical-time interval and nonnegative exact mass, plus SHA-256
identifiers for its task manifest, result manifest, proof artifact and
verifier. Time intervals must lie within the scope, strictly before its
terminal time. Arbitrary similarity-time endpoints must first be
converted with a separately sound physical-clock certificate.

The caller supplies a separate collection of verified receipt digests.
A worker cannot obtain approval merely by placing a status or its own
digest inside the receipt. The adapter rejects any receipt whose
canonical digest is absent from that externally supplied collection.
It rejects scope mismatch, duplicate receipt IDs/digests, malformed
records, floats, booleans and out-of-scope time intervals.

Canonical digests are SHA-256 of ASCII JSON with sorted keys and no
whitespace, after rational normalization to integer or numerator/
denominator strings. The transport accepts integers or strict rational
strings (no decimal or exponent syntax). Rationals have a bounded
input length, and the caller sets a receipt-count ceiling. This is a
portable schema for future Zig/Python interoperability, not a claim
of a native ABI or cross-language compatibility test.

Approved records are sorted by digest, preserving reproducible graph
edge ordering regardless of worker arrival order. The output contains
scope SHA-256, ordered receipt digests, deterministic batch SHA-256,
and lower/upper interval arrays in the format of PR #498. Consumers
must keep the batch and scope digest with any graph/peak certificate;
a result computed for a different batch cannot be reused by name.

## Trust boundary

This pure function checks structural integrity and binding only.
The external coordinator/verifier must authenticate task/result
manifests, artifact bytes, actual lease, worker identity, trusted
signatures, equation/trajectory semantics, and the mathematical
enclosures before placing a receipt digest in the approved collection.
The adapter does not prove those premises, verify signatures, perform
filesystem/network I/O, enroll workers, authorize dispatch or override
Moana resource admission. It never promotes evidence to an
unconditional blow-up theorem.

No cross-host artifact transport or live policy update is introduced.
The X48 coordinator remains the integration hub, and the existing
four-worker private-network and fail-closed admission policy remains
mandatory. The configured count and rational-size ceilings are
local input limits, not a fleet CPU budget.

## Reproduction

Run from research:
python3 -B -m unittest -q test_moana_ns_bkm_receipts

Tests include independent externally approved digests, reordered
arrivals, altered bounds, cross-trajectory and clock mismatch, duplicate
IDs, scope enforcement, invalid rational input, and integration with
the exact minimum physical vorticity peak checker.
