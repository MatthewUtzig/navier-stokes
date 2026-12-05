# Moana common-refinement adapter for weighted physical BKM receipts

Date: 2026-12-05. Classification: conditional scalar theorem and pure
provenance-binding checker. Extends PR #546 and the existing constant
interval adapter moana_ns_bkm_receipts.py. No live admission or deployment.

## Mathematical claim: common refinement preserves weighted receipts

Let g(t)=||curl u(t)||_infinity on ONE actual classical trajectory in
physical time. For each receipt i, fix its own finite partition and
nonnegative piecewise constant coefficient a_i(t) on that partition,
extended by zero outside it. Assume a sound lower or upper bound on
the integral of a_i(t)g(t). In the lower case, the coefficient may
come from a certified upper envelope of a spacetime witness norm.
In the upper case the weighted integral itself must be independently
bounded above. No upper bound follows just from a test witness.

Let t_0<...<t_n be the sorted union of all partition endpoints.
Each refined cell lies wholly in one original cell of each receipt
or entirely outside its support, up to measure-zero endpoints.
Its coefficient is exactly the original coefficient there, or zero.
With x_j=integral of g over refined cell j, each original weighted
integral is exactly sum_j a_ij x_j, not an approximation.

Consequently the weighted primal/dual and Farkas certificates of
PR #546 apply across heterogeneous partitions. Further subdividing
a cell where all coefficients are constant cannot change the optimum
of the abstract scalar relaxation: aggregate the child masses to
obtain the old feasible vector, or split each parent mass arbitrarily
among its children to obtain a new feasible vector. Both preserve
objective and constraints. Every finite nonnegative refined vector
is realized by a piecewise constant scalar density. This is not a
claim that it is the vorticity of an actual PDE trajectory.

Example: two lower receipts of mass 1 have partitions (0,2,3) and
(0,1,3), with weights (1,1/4) and (1/4,1). The exact common partition
is (0,1,2,3), with rows (1,1,1/4) and (1/4,1,1).
Without an upper receipt, x=(0,1,0) attains the optimum 1; incorrectly
discarding the shared middle cell would overclaim 8/5. If an independently
verified upper receipt bounds the mass of (1,2) by zero, the sharp
optimum becomes 8/5: primal (4/5,0,4/5), lower multipliers (4/5,4/5),
upper multiplier 3/5. All arithmetic is exact.

## Receipt schema and trust boundary

The new schema uses the existing physical scope digest (equation,
domain, viscosity, initial data, trajectory, clock, origin and terminal).
Each weighted receipt contains:

- schema_version: moana-ns-weighted-bkm-receipt-v1
- scope_sha256 and a unique receipt_id
- kind: lower or upper
- endpoints and weights (exact rationals, one weight per cell)
- mass (nonnegative exact rational)
- task_manifest_sha256, result_manifest_sha256, certificate_sha256,
  verifier_sha256, mass_proof_sha256
- cell_proof_sha256s (one SHA-256 identifier per source cell)

Canonical rational normalization precedes hashing. The externally
trusted verifier must approve the digest of the entire normalized
receipt, including scope, proof identifiers and all numerical data.
The adapter does NOT authenticate a raw proof hash, verify the
mathematical envelope, prove that a trajectory exists, check signatures,
or establish that an approved digest collection is trustworthy.
Production callers must obtain the approved collection through the
separate authenticated control plane. Test fixtures use synthetic
approvals solely for regression testing.

The adapter rejects mixed scopes, missing approvals, duplicate IDs
or digests, malformed values, endpoint order errors, terminal-touching
intervals (consistent with existing physical receipt convention), and
common partitions outside the 64-cell/64-row checker limits. It never
extrapolates a receipt across gaps. Batch identity binds the scope and
ordered receipt hashes; verify_bound rebuilds the canonical refinement
and binds each dual multiplier by receipt digest, not arrival order.

## Validation and deployment

Run from research/:

    python3 -B -m unittest -v test_moana_ns_weighted_bkm_receipts

No worker has been enrolled, dispatched or authorized by this code.
No private routing, lease, runtime plugin or signature is asserted.
The adapter is domain-specific pure Python; port to Zig only after
profiling a real admitted workload. The outstanding completion
obligation remains constructing or validating infinitely many sound
receipts on one actual smooth-data unforced trajectory.
