# B.41 lifted-index cover shard protocol (Moana M1, v2)

This is a separate experimental, unsigned, preflight-only pack. It preserves
the v1 adaptive-index pack and does not admit or dispatch workers. No live
role, scheduler, trust key, network or runtime execution policy is changed.

The mathematical reference is PR #585 plus PR #595 (centered-column
lifted bound) and PR #606 (exact signed/singular diagonal low-rank
inertia). The three reference source files are copied byte-for-byte
from the approved research checkout and bound by SHA-256 in the manifest.

The v2 protocol uses the same deterministic longest-side shard partition
and total node-budget accounting as v1: planning nodes plus all per-shard
budgets equal 511. The depth and one-thread declarations are unchanged.
Each leaf accepts either the interval Gram or lifted lower bound, using
the exact low-rank inertia route where appropriate. The coordinator
must replay the COMPLETE cover, not trust worker assertions.

The job digest binds the canonical rational job, new protocol version,
and a fingerprint of the three pinned verifier sources. Each task ID
binds its job digest and assigned prefix and resource share. A v1
receipt cannot be reused as a v2 receipt. This separation prevents
accidental mixing after an implementation upgrade. These identifiers
and manifest hashes are not signatures, trust or admission receipts.

Synthetic example: the new centered-lift theorem certifies a full-rank
2-by-2 interval box at the root where the previous Gram-only root test
is inconclusive. Four-shard rotating-line, missing/forged/duplicate
receipts, cross-job and cross-version rejection, strict equality,
bounded resource planning, JSON and byte fingerprint tests are retained.

Local reference tests (only where authorized):

    python3 -B verify.py example.json
    python3 -B test_verify.py

Registry validation is preflight only; no runtime execution or dispatch
authorization follows. The one-thread, 128 MiB and 30 second declarations
are not operating-system resource enforcement. No actual B.39/B.40
input data, Lean proof replay or Navier-Stokes blow-up is certified.
Zig and ARM64 backends remain disabled pending a measured bottleneck
and independently validated exact equivalence.

Pinned reference source fingerprint: `6d346e73ee6629f8b10a6eb624698a0cf901bbb53f0305296c1968bbcb139c05`.

Source SHA-256:

- `b41_adaptive_index_cover.py`: `80c2d552b67045fe7e571fce836edc600faf1e691d876d1c908ce6e202582f01`
- `b41_lifted_index_bound.py`: `3df1d45bb5c73497f17ed89f04cde9a624a13e903345e80134c1621b3e6238cf`
- `b41_signed_diagonal_lowrank_inertia.py`: `5c0319d54cafeb3a79e8f105d46cc26a9940f8ce8f067f20b2502a4d714b5983`

X48 validation (2026-12-05): eight unchanged v1 tests and ten v2
tests passed; all three pinned reference sources compared byte-for-byte.
The registry confirmed manifest and artifact integrity while explicitly
denying trust, runtime execution and remote dispatch.
