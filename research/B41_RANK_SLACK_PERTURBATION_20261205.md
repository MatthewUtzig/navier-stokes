# B.41: rank-slack perturbations of adaptive index margins

Date: 2026-12-05. Conditional linear-algebra refinement of
`B41_ADAPTIVE_INDEX_COVER_20261205.md` and
`B41_ADAPTIVE_COVER_MARGIN_20261205.md`. Not a replay of the original
Navier–Stokes certificate and not a proof of blow-up.

## Perturbation theorem

Let D be a positive diagonal n-by-n matrix and Y an n-by-m real matrix
in the old box. Assume the verified cover certifies, for each Y, an
(n-b0)-dimensional subspace S(Y) on which

    x^T (tau D - YY^T) x > eta x^T D x      (x != 0),

with 0 < eta < tau <= 1. Set A = tau - eta. Then
||Y^T x|| < sqrt(A) ||D^(1/2)x|| for nonzero x in S(Y).

Suppose Y' = Y + P + E, where rank(P) <= r <= b-b0 and the entries of
E satisfy |E_ij| <= e_ij with e >= 0. On the intersection
S(Y) cap ker(P^T) there are at least n-b independent directions.
The magnitude matrix Gram W = e^T D^(-1)e is positive semidefinite
and entrywise nonnegative. For every z,

    ||D^(-1/2) E z||^2 <= |z|^T W |z| <= beta ||z||^2,

provided beta I-W is positive semidefinite. By equality of operator
norms of a matrix and its transpose,

    ||E^T x|| <= sqrt(beta) ||D^(1/2)x||.

Consequently, for all nonzero x in the intersection,

    x^T (D-Y'Y'^T)x > [1-(sqrt(A)+sqrt(beta))^2] x^T D x.

The strict inequality comes from the strict old cover margin. It
also holds for any H' >= D-Y'Y'^T in Loewner order. For a rational
requested margin mu > 0, the following two exact comparisons suffice:

    gap = 1 - mu - A - beta >= 0,
    gap^2 >= 4 A beta.

They imply at least n-b strictly positive eigenvalues of H'-mu D.
No square-root rounding or approximate eigenvalues are needed.
Equality in these two comparisons is allowed because the old
subspace estimate is strict.

## Entry boxes and rank slack

Off fixed selected rows R and columns C, allow outward entry expansion
by e_ij. Within their union permit arbitrary real entries. Clamp each
entry of Y' into the old interval, defining Y in the old box. Place the
difference on selected rows/columns into P and its complement into E.
The rank of P is at most min(n,m,|R|+|C|): split it into its selected
rows and remaining entries in the selected columns. Thus the same
uniform conclusion applies if the index slack pays this rank cost.
The bound may overcount rank; nonacceptance is inconclusive.

The checker sets the selected entries of e to zero and defaults beta
to min(trace W, maximum absolute row sum W), valid upper bounds for
lambda_max(W). An optional proposed beta is accepted only after an
exact rational inertia test proves beta I-W positive semidefinite
(including singular equality). It first replays the old cover and
its margin. No numerical certificate data, worker, or deployment
is involved. Existing input/bit/node limits are inherited.

## Separation examples

1. D=I, Y=diag(100,1/4), tau=1, b0=b=1, eta=3/4. The point cover is
   valid. Expand all four entries by 1/100. The earlier Gram
   row-sum debt certifies no positive margin. Here W has row sum
   1/2500, A=1/4, so (sqrt(A)+sqrt(beta))^2=169/625.
   The new checker proves a strict margin mu=1/2 on one direction.
   The result does not grow with the large discarded singular value.

2. D=I_3, Y=0, tau=1, eta=1/2, b0=0. With b=1, one entire
   column can vary without restriction and e=0 elsewhere. The
   checker certifies mu=1/2 on at least two directions. Spending no
   rank slack on that column is rejected.

3. D=I_2, Y=0, tau=1, eta=3/4, b=b0=0, e=[[1,1],[0,1]]/10.
   The default beta=3/100 is inconclusive for mu=11/20, while the
   exact PSD check permits beta=27/1000 and certifies that margin.
   The unjustified beta=26/1000 is rejected.

## Reproduction

From the repository root:

    python3 -B research/test_b41_rank_slack_perturbation.py

Seven focused tests include all 16 expanded vertices in example 1,
rank-slack vertices at magnitudes 10^6, exact PSD bound acceptance
and rejection, equality boundaries, malformed/invalid receipts,
the existing rotating-direction interval cover, and 180 deterministic
random rational cases (82 accepted; 5,248 expanded-vertex inertia
comparisons). These regressions are synthetic. The uniform proof
above, not sampling, justifies the box conclusion.

This reduces the loss from coefficient perturbations in an already
verified conditional B.41 index argument. The authentic upstream
certificate, its equation mapping and independent end-to-end
verification remain missing.
