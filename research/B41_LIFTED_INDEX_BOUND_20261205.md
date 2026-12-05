# B.41 adaptive centered-column lifted index bound (2026-12-05)

**Scope.** Conditional finite-dimensional supplement to B41_LIFTED_SCHUR_MULTIPLIER_20261205.md
(PR #518) and B41_ADAPTIVE_INDEX_COVER_20261205.md (PR #585).
Inspected base: 89adac693b4da840351283729c0bf6f18c7a3090.
No authentic Appendix B input, Lean rebuild, actual solution, or PDE blow-up
is certified. New contribution: variable-index rather than full SPD use of
the lifted lower matrix, a saturated zero-centered column rule, and a
deterministic combined adaptive partition verifier.

## The lower matrix

Suppose H(Y) >= D - YY^T, D=diag(d_i)>0, and the n-by-m real matrix Y
lies in a rational entry box. Let tau in (0,1], b<n, and k=n-b.
On a box write each column y_j=c_j+e_j with |e_ij|<=r_ij.
Let s_j=sum_i r_ij. For any x in R^n, z in R,

    2 z e_j^T x <= sum_i a_ij x_i^2 + beta_j z^2,
    beta_j = sum_(r_ij>0) r_ij^2/a_ij,

where a_ij>0 on positive radii and a_ij=0 otherwise.
Taking the supremum over z of 2 z y_j^T x-z^2 gives

    (y_j^T x)^2 <= sum_i a_ij x_i^2 + (c_j^T x)^2/(1-beta_j)

if beta_j<1. If beta_j=1 and c_j=0, the supremum of the *upper*
expression is just sum_i a_ij x_i^2: no inverse of a zero pivot
is taken. If c_j!=0 and beta_j=1 this rule is not allowed.

For nonzero c_j take a_ij=r_ij(1+s_j) so beta_j=s_j/(1+s_j).
For zero c_j and s_j>0 take a_ij=r_ij s_j, beta_j=1.
For an exact zero column the contribution is zero.

Define f_j=1+s_j for nonzero c_j, and f_j=s_j otherwise. The explicit
rational lower matrix is

    L = tau D - diag_i(sum_j r_ij f_j)
              - sum_(c_j != 0) (1+s_j) c_j c_j^T.

Then tau D-YY^T >= L for every realization, including correlated
subsets. If the positive index of L is at least k, its positive spectral
subspace has dimension at least k, and H(Y)>(1-tau)D on that subspace
as a quadratic form. No common subspace across separate leaves is asserted.
Strictly zero eigenvalues do not count. Exact rational congruence as in
PR #585 proves inertia, including indefinite matrices; SPD is unnecessary.

## Strict one-leaf example

D=I_2, tau=1, b=1, Y=[[s,1/4],[4,0]], s in [-1/4,1/4].
Every realization has rank two. The entrywise Gram midpoint/radius lower
matrix of #585 is diag(-1/8,-16), with zero positive eigenvalues.
The lifted matrix above is diag(5/8,-19), with exactly one positive
eigenvalue. Thus the new one-leaf test succeeds without splitting.
The example separates these sufficient tests, not all existing methods.

For the scalar zero-centered column [-1/2,1/2], D=1/3, tau=1, the
saturated rule gives L=1/12, the exact worst-case lower bound.
At D=1/4, the boundary value has zero positive index and is rejected.

## Adaptive cover

Use the same longest-side bisection as #585, accepting a leaf when
either its original Gram lower matrix or the new lift certifies k
positive eigenvalues. Replay every leaf without trusting discovery
metadata. A failed test or cap exhaustion is inconclusive.

The parent completeness theorem remains valid in the unbounded
mathematical search because every parent-accepted leaf also passes the
combined test. Independently, the lifted lower matrix converges uniformly
to tau D-YY^T as the maximum entry radius tends to zero on the initial
compact box: the diagonal penalty tends to zero and the factor
1+s_j tends to one. This remains true along zero-centered columns.
The strict spectral gap and compactness thus also yield termination
in the unbounded lift-only variant. Finite reference caps are not
a termination guarantee.

The implementation inherits n,m<=12, 511 nodes, depth<=24, 128-bit
input and 4096-bit working rational limits. No floating-point tests,
network fetch, or native backend are used. The proof assumes the
original normalized B.41 inequality, signed-tree input provenance,
and all necessary state and gauge hypotheses; these are not discharged.

## Reproduction

    python3 -B research/test_b41_adaptive_index_cover.py
    python3 -B research/test_b41_lifted_index_bound.py

The new tests include strict improvement, saturation and equality,
zero-radius identity, complete cover replay, malformed inputs,
budget refusal, and exact PSD corner/interior regressions.
The finite sample tests are regressions, not the proof of interior validity.

X48 readback (2026-12-05): all six new and seven parent unit tests
passed, with 1,452 new exact PSD corner/interior comparisons and 624
parent exact vertex regressions. This is synthetic reference validation.
