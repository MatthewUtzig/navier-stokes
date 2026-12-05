# Replayable B.41 Bernstein index cover receipts

Conditional numerical-reference infrastructure, following PR #603.
No authentic Appendix B mapping, Lean build, or PDE blow-up established.

## Exact cover theorem

A dyadic four-way subdivision path in {0,1,2,3}* identifies a closed
parameter square of area 4^(-length). Two such squares have disjoint
interiors unless one path prefixes the other (including equality).
For a finite prefix-free set L, the corresponding squares cover [0,1]^2
if and only if sum_(p in L) 4^(-|p|)=1. Necessity follows from area
additivity since boundaries are null. For sufficiency, the finite union
is closed in the square; any missing point has a relative open
neighborhood of positive area, a contradiction.

The exact Kraft equality can be checked in integers at the deepest
leaf depth d: sum_(p in L) 4^(d-|p|)=4^d. In the finite complete
four-ary tree, I internal nodes and L leaves satisfy
4I=I+L-1, so the total node count is (4L-1)/3. This gives a work cap
before replay. No floating area, sampled grid, or trust in the search
process is used.

## Receipt contract

A successful search emits the schema
navier_stokes.bernstein_positive_index_cover.v1 with input_sha256
and leaf_paths. The digest is SHA-256 of canonical ASCII JSON
(sort keys, compact separators, preserve list order) of the validated
input object, not raw file bytes and not a signature. A failed or
partial search emits no receipt. Paths encode the existing child
order (lower-x/lower-y, lower-x/upper-y, upper-x/lower-y,
upper-x/upper-y). The empty path represents the root.

Replay rejects malformed schemas, wrong hashes, duplicate, prefix
overlapping or missing leaves and exceeded depth or node budgets.
It reconstructs the characteristic coefficient polynomials from the
original validated input, restricts each grid by exact de Casteljau
steps and independently checks the nonpositive-index bound at every
leaf. It does not rerun the adaptive search or trust claimed spectral
margins. A structurally valid cover with a failed numerical leaf is
INCONCLUSIVE, never accepted. The exact numerical primitives are shared
with the search; this is independent traversal, not an independent
implementation of all arithmetic.

The result can be a future Moana Kernel offline verifier receipt. It
always records dispatch_authorized=false, upstream_mapping_verified=false
and full_certificate_verified=false. A digest cannot authenticate a
worker, validate VPC routing, establish coefficient provenance, or
authorize compute. No runtime deployment, fleet role change or native
build is introduced.

## Reproduce

    python3 -B research/test_b41_bernstein_positive_index.py
    python3 -B research/test_b41_bernstein_index_replay.py
    python3 -B research/b41_bernstein_index_replay.py INPUT.json COVER.json

The checker inherits dimension, degree, input and subdivision caps
from PR #603. Inputs to the CLI use the existing duplicate-key rejecting
bounded JSON loader. Tests include tampered paths, forged digest,
mathematically false covers, threshold equality, mixed depth and
exhausted budgets.
