# B.41 signed and singular diagonal low-rank inertia (2026-12-05)

Conditional algebraic and implementation supplement to PR #595
(B41_LIFTED_INDEX_BOUND_20261205.md) and the positive diagonal
weighted-Gram inertia theorem. Base: 83d5b4f7623fc1bbe23d820ec67381c4023cac7f.
No upstream certificate, Lean theorem or PDE blow-up is certified.

## Exact formula including zero diagonal entries

Let A=diag(alpha_i) be rational diagonal of arbitrary signs, C be n by m,
and W=diag(w_j)>0. We seek inertia of L=A-C W C^T. Let R={i:alpha_i!=0}
and Z its complement, z0=|Z|. Let p0,n0 count positive and negative
entries of A_R. Form the m-by-m rational symmetric matrix

    S = W^(-1) - C_R^T A_R^(-1) C_R.

Let r=rank(C_Z), and let N have columns a basis for ker(C_Z) in R^m.
Writing (p,n,z)=inertia(N^T S N), the exact inertia of L is

    (p0+r+p-m, n0+r+n, z0-r+z).                     (1)

Empty matrices are permitted. In particular, if no zero diagonal entries
occur then r=0 and N=I; this reduces to ordinary signed Schur inertia.
The formula does not divide by zero, and equality remains zero.

## Proof

The symmetric lift K=[[A,C],[C^T,W^(-1)]] is congruent to
diag(L,W^(-1)) by eliminating its positive definite bottom-right block.
Its inertia is therefore inertia(L)+(m,0,0).

Instead eliminate the nonzero A_R block. The remaining symmetric form
is [[0_z0,C_Z],[C_Z^T,S]]. Independent invertible row/column changes
put C_Z into the block form [[I_r,0],[0,0]], with the last m-r
column vectors chosen from the original kernel basis N. The z0-r
zero rows are null. The nonzero portion, in (active zero rows,
active columns,kernel columns) coordinates, is

    [0    I    0 ]
    [I    S11  S12]
    [0    S21  N^T S N].

The leading saddle block P=[[0,I],[I,S11]] has inertia (r,r,0):
substitute the first variable by itself minus S11 times the second
variable divided by two. Its inverse is [[-S11,I],[I,0]].
Hence the Schur complement onto kernel columns is exactly N^T S N
(the cross-block is [0;S12], and the lower-right block of P^(-1)
is zero). Adding inertia(A_R), the r saddle pairs, the z0-r null
rows, and the kernel inertia, then subtracting (m,0,0), yields (1).

## Application to PR #595

Its lower matrix L has precisely this structure: alpha_i=tau*d_i
minus the diagonal uncertainty penalty, C consists of its nonzero
center columns, and w_j=1+s_j. The alpha_i need not remain positive.
Extracting those factors avoids forming the n-by-n Gram penalty.
Use (1) when m<n, with the original dense exact test as fallback on
a reduced arithmetic-cap error. The leaf's mathematical acceptance
predicate is unchanged; this is an equivalent evaluation of the
existing lower matrix, not a weaker inequality.

For m much smaller than n, forming S and eliminating the zero-row
constraints takes O(n*m^2+m^3) rational operations instead of dense
O(n^3) inertia, with O(n*m+m^2) storage. This is an arithmetic count
rather than an ARM/CPU performance benchmark. Rational bit growth
can still make a sufficient reference calculation inconclusive.

The standalone routine caps n at 128, m at 12, input rationals at
128 bits and working rationals at 4096 bits. The parent adaptive
box search keeps its existing 12-row, 12-column and partition caps.
No worker dispatch, Zig conversion or policy change is implied.

## Reproduction

    python3 -B research/test_b41_signed_diagonal_lowrank_inertia.py
    python3 -B research/test_b41_lifted_index_bound.py
    python3 -B research/test_b41_adaptive_index_cover.py

Compare with independently assembled dense exact matrices, include
zero and signed pivots, rank-deficient zero-row constraints, strict
threshold equality, a 128-row analytic example and the factored lift.
All cases are synthetic; real certificate provenance and the
complete Appendix B/Lean/PDE chain remain external obligations.

X48 validation (2026-12-05): six new, six lifted and seven adaptive
unit tests passed. 420 exact dense-inertia comparisons, 243 with at
least one zero diagonal; 64 factored-lift comparisons; 1,452 prior
PSD comparisons and 624 prior vertex comparisons. Synthetic only.
