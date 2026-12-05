# Moana Kernel: pinned B.41 parametric-index reference pack

Status: unsigned experimental, offline, preflight-only. Packages the three
conditional research checkers from PRs #599, #610 and #627 with a strict
bounded JSON adapter. It does not authorize runtime execution, deployment,
fleet admission, remote dispatch, network traffic or native builds.

From a checkout containing the exact approved source bytes:

    python3 -B moana-kernel/build_b41_parametric_index_pack.py /approved/scratch/new-pack
    python3 -B moana-kernel/registry.py /approved/scratch/new-pack

Only with separate authorization for a bounded local reference calculation:

    python3 -B /approved/scratch/new-pack/verify.py < /approved/scratch/new-pack/example.json
    python3 -B /approved/scratch/new-pack/verify.py < /approved/scratch/new-pack/irrational_failure_example.json

The assembler pins the SHA-256 of the adapter and all three research
dependencies, refuses altered or symlink sources and preexisting output
directories, generates deterministic bytes and validates the resulting
artifact hashes. The registry must report manifest/artifact validity but
trusted, execution_allowed and dispatch_authorized false.

## Input and result contract

Input schema moana.kernel.b41.parametric-index.v1 supports:

- affine-row-box: A is constant except row + sum x_h slopes[h],
  with up to four correlated parameters, 1..12 rows and 1..12 columns.
  Bounds are exact rational pairs. The stationary-face verifier decides
  the strict positive index including null-coupling constraints.
- affine-matrix-line: Y=A+tB, 1..5 rows and 1..8 columns, on a closed
  rational interval. The rank-event verifier checks every real parameter,
  including algebraic rank losses.

Both modes require a positive diagonal metric d, threshold 0<tau<=1,
integer budget 0<=b<n, and example_only boolean. All rationals are
canonical reduced strings with numerator and denominator bounded to
128 bits. The 32 KiB JSON cap, closed field sets, cross-field dimensions,
duplicate-key and nonfinite-constant rejection are enforced by the adapter,
not merely the descriptive JSON schemas.

Outputs distinguish example-only-positive-index-certified,
conditional-positive-index-certified, lower-form-index-failure, and
inconclusive-budget. A mathematical failure supplies exact rational
parameters or an algebraic event polynomial, rational isolating interval,
coefficient signs and positive index. A box witness may omit the actual
index (null), which is not an additional calculation performed by that
checker. Budget exhaustion is inconclusive, not mathematical failure or
success. Invalid input is rejected with nonzero exit. Each result includes
SHA-256 of the exact input bytes for provenance; this is not a signed
or authenticated receipt.

Every result keeps input_bounds_independently_validated,
upstream_certificate_verified, and dispatch_authorized false. The
normalized B.41 lower form, B.39/B.40 inputs, actual certificate,
formal correspondence and PDE trajectory remain external obligations.

## Validation and resource policy

    python3 -B moana-kernel/tests/test_b41_parametric_index_pack.py -v

Nine focused tests passed on X48 scratch: deterministic assembly and
fail-closed registry, box and rational witnesses, irrational equality and
repaired margin, rational line failure, malformed input, simulated budget
exhaustion, source and artifact tampering, symlink rejection. The declared
resource profile is one thread, 128 MiB, 30 seconds, low priority. It is
metadata, not a sandbox. The reference tests are tiny and no measured
bottleneck justified a Zig port. Zig and ARM64 are disabled pending
profiling, exact differential equivalence and verified admission.

This pack does not change live scheduler policy, trust keys, roles,
leases, network routes, or any worker state. No X24 dispatch was attempted.
