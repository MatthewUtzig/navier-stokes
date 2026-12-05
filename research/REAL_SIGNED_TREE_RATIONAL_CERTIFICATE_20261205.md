# Exact rational real signed-tree enclosure and coercivity certificate (2026-12-05)

## Scope and source

Reference for the real-matrix branch of the definitions in
[lean/CellLayerChallenge.lean](../lean/CellLayerChallenge.lean), namespace
Breakdown.CertCell.Certificate, specifically SignedTree.nodeInput,
PassesPivotCount, slackRemainder and PassesRealNodeEnclosure.
The checker uses dense exact rational point matrices, not the unavailable
original interval data. It does not verify the complex-realification branch,
the correspondence between leaf forms and the PDE, or the other Appendix B
conditions. It is not a Lean proof or a reproduction of the blow-up claim.

## Local comparison

Fix a finite ambient real coordinate space of dimension n. For a node v let
N_v be its reconstructed input: the sum of its assigned leaf forms and the
fronts of children. Let P_v be the pivot set, H_v its front, D its approximate
input, S its base, delta its pivot values, w>0 its weights, rho its
nonnegative radii, s its declared pivot slacks, U its positive columns, and
V its assigned global negative columns.

Write Diag_P(a) for the diagonal with entries a_i on P and zero elsewhere.
The residual is

    R = D - Diag_P(delta) - U U^T + V V^T - S.

Suppose all matrices in the quadratic comparisons are symmetric. The
following exact componentwise bounds are sufficient for the two enclosure
conditions in Lean:

    E_ij >= |D_ij - (N_v)_ij|
    F_ij >= |(H_v)_ij - (S - Diag_{P^c}(rho))_ij|.

Indeed, for any real x, a symmetric error matrix G with |G_ij|<=E_ij
satisfies |x^T G x| <= |x|^T E |x|. The same reasoning applies to F.
The checker computes E and F exactly rather than trusting supplied bounds.

Set K_ij=|R_ij|+E_ij+F_ij. The required row bounds are

    w_i sum_j K_ij / w_j <= rho_i.

The orientation of the weights matters. By the inequality
2|x_i x_j| <= (w_i/w_j)x_i^2 + (w_j/w_i)x_j^2 and symmetry of K,

    |x|^T K |x| <= sum_i [w_i sum_j K_ij/w_j] x_i^2
                  <= sum_i rho_i x_i^2.

Combining the two comparisons with the residual identity gives

    N_v >= H_v + Diag_P(delta-rho) + U U^T - V V^T

in the sense of quadratic forms. If 0<s_i<=delta_i-rho_i on pivots,
we obtain the simpler local bound

    N_v >= H_v + Diag_P(s) - V V^T.

The checker explicitly reconstructs N_v, R, E, F and every row cost.
It is stronger than mere validation of the input JSON structure; it
rejects any violated sufficient condition.

## Global comparison

Require a finite rooted tree with one root, one valid parent for every
nonroot node, no cycles, and every node reaching the root. Assign every
leaf and every negative column to exactly one node. Summing the local
bounds cancels each nonroot front exactly once. With L the sum of all
leaf forms, H_root the root front, and W all global negative columns,

    L >= H_root + Diag(t) - W W^T,
    t_i = sum_{v: i in P_v} s_{v,i}.

If H_root is positive semidefinite and each variable occurs in some
pivot set, then t_i>0 and

    x^T L x >= min_i t_i ||x||_2^2   whenever W^T x=0.

If the number of negative columns is <= b, the coercive subspace has
dimension at least n-b. This lower bound does not require linear
independence of the negative columns. Repeated pivot coordinates at
different nodes are allowed and their positive slacks accumulate.

These conclusions follow for the supplied exact leaf forms only. A
separate certificate must identify them with the actual PDE forms.

## Root positive semidefiniteness

The checker tests the exact symmetric root matrix by Schur complements.
A negative diagonal disproves PSD. A zero diagonal of a PSD matrix has
a zero row, as follows by testing x=e_i+t e_j for sufficiently small
signed t. A positive diagonal pivot permits elimination using its
Schur complement, since completing the square preserves PSD
equivalence. An all-zero remaining diagonal requires an all-zero
remaining matrix. Thus the algorithm also handles singular PSD roots,
without relying on approximate eigenvalues or nonsingularity.

## Input and reproduction

Run:

    python3 -B research/check_real_signed_tree.py --self-test
    python3 -B research/check_real_signed_tree.py certificate.json

Schema: a JSON object with n, bad_dimension, nodes, leaves, and
negative_columns. Nodes have unique string id, parent (null for root),
front, input, base, pivots, slack, pivot_value, weight, radius, and
positive_columns. Leaves have node and form; negative_columns have node
and vector. Coordinate indices are zero-based. All matrices and vectors
are given in ambient coordinates; columns are lists of vectors. Rationals
must be integers or strings accepted by Fraction (no floats or booleans).
Slack and pivot_value are full length n vectors, of which only pivot
entries matter. Every matrix is symmetric. Leaf and column identities
are their list positions, so duplicate vector values count separately.
The bad_dimension bounds their number and must lie in [0,n].

The checker returns an exact rational coercivity margin for ker W^T,
the dimension lower bound, and explicit local row costs. Resource
limits and rejection of duplicate JSON object keys are deliberate.
The synthetic fixtures test soundness-critical failure modes, not the
actual unpublished certificate. Dense rational reference arithmetic is
not a scalable interval implementation; sparse/block and outward-rounded
variants are subsequent work.
