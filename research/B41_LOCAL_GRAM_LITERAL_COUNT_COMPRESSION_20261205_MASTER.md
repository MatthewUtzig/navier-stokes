# Recover literal B.41 count by exact node-local Gram compression

2026-12-05. Conditional normalized algebraic reparameterization,
distinct from the rank-bound generalization and the spectral
replacement of the original Lean column-count condition.

## Point real-node compression

Let a real node's negative column matrix be Y with exact rational
point columns. Its source real B.40 residual depends on Y only through
YY^T. The PSD rational Gram G=YY^T admits the following exact
factorization. With residual R initially G, choose a positive
diagonal pivot d=R_pp and put v=R_:p/d. Subtract d vv^T.
The remainder is PSD by Schur complement (after a permutation of p)
and the pivot row/column becomes identically zero. If no positive
diagonal exists, PSD forces the entire residual to vanish. Each
positive pivot removes precisely one rank. Induction gives
  YY^T = sum_i d_i v_i v_i^T
with d_i>0 rational, v_i rational, and number of factors rank(Y).
The checker recomputes the full rational Gram identity and uses
bounded arithmetic; no numerical rank or eigensolver is involved.

Define actual new real columns c_i=sqrt(d_i) v_i. These may be
irrational; the algebraic definition is exact and leaves the local
B.40 residual unchanged, even with zero row-budget slack. Hence
all checked real B.39/B.40 conditions, pivots and slacks remain
valid without enlarging residual radii. Merely replacing these
algebraic values by independently varying rational interval boxes
would NOT generally preserve the zero residual; this is an
algebraic reparameterization, not such an interval replay.

Apply compression separately at each real node. Compressing across
nodes using a global rank bound can change individual local residuals
and is not permitted. For any real node with uncertain column
entries, preserve every occurrence unchanged. Rank inferred from
interval centers is not sound.

## Complex-node extra columns

The Lean PassesComplexNodeEnclosure.columns condition is an injective
map of the two realified copies of each source complex negative
column into the global real column type. The source complex residual
uses its own source negative columns; extra explicit global real
columns assigned to that node do not enter it. In the normalized
hybrid recipe, preserve every generated projection ID and its value
(including zero copies), and remove the explicitly identified extra
columns at that complex node. The original complex-node conditions
continue to hold; the global lower bound only improves.

This argument relies on the correct source injection and the
identification of extra global columns. Those are verified in the
normalized reference definition, not against the unavailable
authentic global table.

## Literal count certificate for a reparameterized candidate

Take the disjoint union of compressed node-local factors, unchanged
uncertain real occurrences and preserved complex projections.
Assign them to their original nodes. The finite global column type
has precisely the summed candidate count. If this is <= |B|, the
candidate satisfies the literal numerical count used by
PassesPivotCount, rather than requiring the new spectral hypothesis.
Root/front forms, leaf forms, positive slacks and pivot coverage
are unchanged, and the local inequalities imply
  H_total >= D - Y_candidate Y_candidate^T.
The kernel of Y_candidate^T has dimension >= n-candidate_count
and metric margin 1 relative to D. A count failure is inconclusive.

This is a mathematically valid construction under the normalized
data hypotheses. It is not an actual new Lean TreeEntry object,
proof transport through the dependent source fields, or full Lean
replay. Mapping all normalized data to the original PDE certificate
and constructing/verifying the actual candidate in Lean remain open.
The existing rank-bound and spectral routes can be stronger:
dependent columns at different nodes cannot always be compressed
locally without altering enclosures.

## Implementation and reproduction

check_b39_b40_b41_interval_tree.py exposes local_only=True, which
checks the full local and global structural conditions without
requiring an exterior spectral witness. It makes no positive-index
claim in local-only mode. The compression checker uses that receipt
and returns the candidate algebraic factors and count separately.
The source-leaf wrapper also composes with the recipe in PR #671.

  python3 -B research/test_b41_local_gram_compression.py

Eight focused tests cover the exact irrational sqrt(2) factor,
cross-node noncompression, uncertain columns, zero rank, removal
of complex extras without deleting injections, source-shaped
composition, 60 independent exact rank and 180 quadratic identity
checks, and rejection of invalid local/inventory data. No authentic
certificate, formal replay, native build, dispatch or policy change.
