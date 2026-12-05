# B.41 support-aware grouped index certificates

Date: 2026-12-05. Conditional finite-dimensional refinement of
`B41_ADAPTIVE_INDEX_COVER_20261205.md`,
`B41_GROUPED_VERTEX_MAJORANTS_20261205.md` and
`B41_SPARSE_WEIGHTED_INERTIA_20261205.md`. Unlike fixed-basis grouped
vertex tests, the local positive subspaces may vary with the realization.
Unlike disconnected support components, groups may overlap in rows.
No authentic Appendix B numerical certificate or blow-up is verified.

## The modular theorem

Suppose H >= D - YY^T with D=diag(d_i)>0. Partition the columns of
Y into disjoint nonempty groups g, covering every column exactly
once. Let R_g be the row support of group g (all entries outside R_g
are identically zero throughout the interval box). The groups may
overlap in rows. Write Y_g for the restriction to R_g and its columns.

For each realization, suppose group g has a local subspace T_g of
dimension at least |R_g|-b_g such that

    ||Y_g^T z||^2 <= tau_g z^T D_Rg z    (z in T_g),

strictly for z != 0 when tau_g>0. A complete adaptive local cover
for tau_g D_Rg-Y_g Y_g^T proves this when tau_g>0. Alternatively
tau_g=0 and T_g=ker(Y_g^T) is sufficient with
b_g >= min(|R_g|, number of columns in group g). Empty row support
has rank zero. No joint choice of the local subspaces across
realizations is required.

Define T={x : x restricted to R_g belongs to T_g for every g}.
Its codimension is at most the sum of the local b_g. A stronger
bound is the maximum matching M of the following bipartite graph:
there are b_g constraint slots for each group g, with every slot
adjacent to every row in R_g. Right vertices are the n coordinates.

To prove this, choose a basis of the annihilator of each T_g,
extend by zero outside R_g, and pad by zero functionals to b_g
slots. The resulting stacked matrix A has kernel T. If rank(A)=k,
some k-by-k minor has nonzero determinant, so its determinant
expansion includes a nonzero product of k entries on distinct rows
and columns. Their positions give a matching of size k. Thus
rank(A)<=M, and dim(T)>=n-M. The argument works for every choice
of the local subspaces; no annihilator coefficients need be supplied.

On T, because the column groups are disjoint,

    ||Y^T x||^2 = sum_g ||Y_g^T x_Rg||^2
                <= sum_i load_i d_i x_i^2,
    load_i = sum_(g : i in R_g) tau_g.

Let 0<mu<1. If M<=b and max_i load_i <= 1-mu, then H-mu D
is strictly positive on T except at zero. For strictness, if the
last weighted row sum reaches (1-mu)x^T D x for x!=0, it is
positive, so some positive-tau group has x_Rg!=0, and its local
inequality is strict. If the row sum does not reach that bound,
strictness follows immediately. Consequently H has at least n-b
directions with relative margin strictly greater than mu.
The matching bound and maximum row load are uniform over the
whole box. Correlations among groups need not be assumed independent.

## Synthetic separation examples

* Three one-column groups on row pairs {0,1}, {1,2}, {2,3},
  with nonzero entries in [39/100,41/100]. Each local
  tau=2/5,b_g=0 cover is valid. The support graph is connected.
  Global sum tau=6/5 is inconclusive, but maximum row load=4/5.
  The grouped test certifies four positive directions with mu=1/5.

* On four rows, take three large columns supported on {0,1},
  each with tau=0 and b_g=1. Add small columns with entries 1/5
  on {1,2} and {2,3}, each with tau=1/4,b_g=0. The sum of bad
  budgets is three, but the matching bound is only two. The
  maximum row load is 1/2. The test certifies two positive
  directions with mu=1/2 without computing a large global Gram.
  Combining the three rank-only columns into a single group is
  another way to obtain this saving; matching also handles
  partially overlapping supports.

The example margins are conditional on the normalized lower
form. A failed sufficient test says nothing about the actual
positive index. No upstream proof obligations are bypassed.

## Reference checker

The input is D, an interval matrix Y, global bad budget b,
requested rational mu and groups with exactly these fields:

    {"columns": [column indices], "tau": rational,
     "bad": integer, "leaves": complete binary cover paths}

The support rows are inferred from nonzero interval entries and
ordered increasingly; columns keep their supplied order. For
tau=0, leaves must be empty and bad must cover the rectangular
rank bound. For tau>0 the local submatrix is replayed using the
existing adaptive checker. A standard augmenting-path matching
algorithm computes the maximum structural rank. The aggregate
local binary-tree node count is capped at 511, and existing
12-row, 12-column and rational input limits remain in effect.
No production performance or distributed runtime claim is made.

    python3 -B research/test_b41_support_grouped_index.py

Seven focused tests include the connected chain (64 interval
vertices), Hall-deficient constraints, 200 matching comparisons
against exhaustive subset DP, an adaptive rotating-direction
cover, rank-only/zero-support groups, rejected malformed or
incomplete partitions, threshold equality, and 100 randomized
interval cases (84 accepted; 1,800 exact vertex inertia checks).

The proof, rather than sampling, establishes the uniform result.
Local-to-global tree normalization, state inequalities and gauge
conditions must still be independently established from the
authentic certificate before applying this to Navier–Stokes.
