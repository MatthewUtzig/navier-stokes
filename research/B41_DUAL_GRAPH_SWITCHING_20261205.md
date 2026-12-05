# B.41 dual graph switching reduction — conditional exact certificate

2026-12-05. Parent: research/B41_ORTHANT_POSITIVE_SUBSPACE_20261205.md (PR #494). Cached fork main: 8a1e5326 (PR #497); freshness not established because GitHub API returned 403 rate limit. This is an independent mathematical supplement, not an upstream B.41 certificate, Lean theorem, profile existence proof or PDE blow-up.

Let G and B be symmetric rational k by k matrices; for the parent symmetric interval relaxation B=R^T R with R entrywise nonnegative. The parent tests H_S=G-SBS positive definite for every diagonal sign S. Let G- and B-components be the connected components of the respective off-diagonal nonzero graphs. Form a bipartite multigraph with these two sets of components as vertices, and one edge per coordinate, joining its G-component to its B-component. Its connected components correspond to union-graph components. Parallel edges are retained.

## Theorem

If T is a diagonal sign matrix constant on each G-component, then TGT=G. If U is constant on each B-component, then UBU=B. Consequently
    H_(TSU) = T H_S T.
Hence the inertia of H_S is invariant under switching signs at either endpoint of any edge in the bipartite graph. Fix any spanning forest of that graph. Every edge-sign assignment can be switched to one having +1 on each forest edge, by propagating vertex switches along the forest. The remaining edge signs are free, and two normalized assignments are switching-equivalent only if identical: any switch preserving the forest signs is constant on each connected component and leaves all edges unchanged. Thus it suffices to enumerate exactly 2^(k-c_G-c_B+c_U) canonical assignments, where c_G,c_B count the two component sets and c_U counts union components. This is the exact orbit count for this switching group, not a lower bound on all possible algorithms.

Moreover H_S is block diagonal over the union components J. The positivity test can be performed independently on each block, with a total of sum_J 2^(|J|-c_G(J)-c_B(J)+1) block LDL tests (early rejection permitted), rather than the product of counts for whole matrices. In particular, when the bipartite multigraph is a forest, one nominal test G-B per union block is necessary and sufficient. This strictly extends the diagonal-G and diagonal-B shortcuts. Parallel edges must not be collapsed.

Example: G has only off-diagonal edge 1--2; B has only edge 2--3. The bipartite graph is a tree and all eight sign matrices have congruent H_S, even though neither G nor B is diagonal. With G having two-by-two block [[3,1],[1,3]] and third diagonal 3, B=R^T R with R=[[0,1,1]], G-B is SPD by its leading principal minors 3, 5, 7.

This improves the exact enumeration cost without altering the uncertainty relaxation. The parent still supplies the connection from the symmetric projected interval box to the original B.41 lower bound. Rejection is not evidence against the actual upstream quadratic form. The real upstream intervals, proof hypotheses and global numerical certificate remain missing.

## Validation

The accompanying standalone Fraction checker computes graph components, a spanning forest of the bipartite multigraph, and exact positive pivots. It applies a total-factorization cap and returns inconclusive on cap exhaustion. Deterministic regression compares the reduced criterion against full enumeration on small rational Gram examples, including forest and parallel-edge cases. No worker dispatch or Zig performance claim.

X48 verification readback: 120 deterministic exact full-enumeration comparisons (41 positive, 79 negative), plus explicit forest, parallel-edge, disconnected-block, cap-exhaustion and malformed-input cases, passed. The normal Git transport subsequently established fork main at e1ff9744034a2d00000ee3effabebfa5c1ebd6fb (PR #572). Its research tree has no dual-graph-switching file. The authenticated GitHub API remained rate-limited (core remaining 0), so no merge is claimed.
