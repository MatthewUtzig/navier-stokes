# B.41 adaptive index cover shard protocol (Moana M1)

Experimental, unsigned, preflight-only pack. It never admits or dispatches
a worker, imports a native module, opens a network connection, or performs
a build. All `dispatch_authorized` results are false. The M1 registry and
operator-supplied trust/admission checks remain separate.

The mathematical reference is PR #585, commit
8058afccc2ca27cd3bccb4c28b0edd07e40da8fe. Its exact-rational checker is
included byte-for-byte as a manifest-bound supporting artifact. This pack
does not obtain actual B.39/B.40 data or certify the PDE blow-up claim.

## Sharding and proof composition

A job specifies positive diagonal D, rational interval matrix Y, threshold
tau, index budget b, and a requested shard depth 0..4. Every rational is
an exact JSON integer pair [numerator, positive_denominator]. The job is
normalized to reduced fractions before hashing. A deterministic longest-side
binary partition provides disjoint interiors and exhaustive boundary
coverage, stopping on degenerate boxes. A shard identifier binds the
protocol version, normalized job digest, absolute prefix, one CPU thread,
and allocated node budget. These hashes are identities, not signatures.

For P planner internal nodes and s shards, allocate the remaining
511-P nodes by quotient/remainder across the s tasks. Thus the sum of all
per-shard node budgets plus P is exactly 511; each solver is bounded
independently, and path depth never exceeds 24. The manifest is an
experimental single-thread reference; no actual CPU, RAM or time
enforcement is provided by this pure Python module. The admitted runtime
must enforce resource accounting and timeouts outside the pack.

A shard returns an absolute leaf prefix list or INCONCLUSIVE. X48
recomputes the job and task identities, requires each expected shard
exactly once, checks prefix containment and local node count, and replays
the COMPLETE binary cover with the original exact-rational verifier.
Consequently CERTIFIED implies the conditional B.41 positive-index
inequality on the original entire box regardless of the source of the
receipts. A forged, incomplete, duplicate, cross-job, non-covering or
out-of-budget result cannot prove the claim. The receipts do not attest
who ran the computation or authorize network or worker actions.

## Local use

    python3 -B verify.py example.json
    python3 -B test_verify.py

Use op=plan with a job, op=solve with the same job and task_id from the
plan, or op=aggregate with the same job and all receipts. The request
size is capped at 65536 bytes; integer bit, matrix dimension, depth and
node caps are also enforced. JSON Schema documents structure; the Python
checker performs the proof-critical checks. No floating point JSON,
duplicate keys or nonfinite constants are accepted.

Tests: four shards reproduce the six leaves of the rotating-positive-line
example; eight model-side unit tests cover missing, duplicate and forged
receipts, cross-job replay, rational normalization, bounded plans,
degenerate boxes, threshold equality and strict JSON. No actual fleet
dispatch, same-VPC attestation, lease, or signed generation is claimed.
