# B.41 exact univariate polynomial rank-event certificate (2026-12-05)

Classification: conditional finite-dimensional algorithm and exact-rational
reference checker. Extends PR #599 (single affine row) to arbitrary multirow
affine dependence on one parameter. No authentic Appendix B certificate,
Lean replay, or unforced Navier–Stokes blow-up verified.

## Rank-event theorem

Let C(t) be a real symmetric n-by-n matrix with rational polynomial entries
on a closed rational interval [l,h]. Write its characteristic polynomial

    det(lambda I-C(t)) = lambda^n + c_1(t) lambda^(n-1) + ... + c_n(t).

Let r be the largest index with c_r not identically zero, taking c_0=1.
For every t, the largest index with c_i(t) nonzero is exactly rank C(t):
symmetry makes the zero root's algebraic multiplicity n-rank C(t), and the
product of the remaining nonzero eigenvalues is nonzero. Thus rank<=r
everywhere and equals r wherever c_r(t) is nonzero. On each connected
component of the complement of the real roots of c_r, the positive index
is constant. Indeed ordered real eigenvalues are continuous; constant
rank prevents any change of sign count locally (nonzero eigenvalues
stay separated from zero locally, and the remaining ones stay zero).

This allows permanent null directions; det C may vanish identically.
Only the square-free part of c_r, not the product of all characteristic
coefficients, is needed to isolate rank events. Check endpoints, a rational
sample in each open rank cell, and every rank-event root in the interval.

The exact positive index at a parameter is the number of sign variations
in the descending characteristic coefficient list, ignoring zeros.
For completeness, all roots are real by symmetry. Remove trailing
zero coefficients (zero roots); Descartes gives upper bounds V_+ and V_-
for positive and negative root counts. For a gap of d between consecutive
nonzero exponents, the total contributions to V_+ and V_- are 1 if d is
odd, and 0 or 2 if d is even, hence at most d. The sum of the variations
is at most the degree of the polynomial after removing zero roots.
Since all remaining roots are real and nonzero, the two upper bounds
must both be equalities, counting multiplicities.

## Exact algebraic-event test

Compute the c_i by polynomial Faddeev-LeVerrier recurrence over rationals.
Let P be the square-free monic part of c_r. Sturm sequences count distinct
roots of P in open intervals, including intervals whose endpoints are
roots: use the one-sided signs of the sequence, found by the first
nonzero Taylor derivative at the endpoint. Bisect rationally until each
open cell has zero or one P root; rational split points are checked.

At a cell (a,b) containing precisely one P root alpha, verify the index
in both adjacent open portions using one-sided signs at a and b.
If a portion fails, a rational witness is obtained by bisection toward
that endpoint. The remaining obligation is the index exactly at alpha.
For each c_i, its value vanishes at alpha iff it is identically zero
or gcd(P,c_i) has a root in (a,b). All other c_i are nonzero at alpha.
Refine the isolating interval by bisection until none of these nonvanishing
coefficients has a root inside it, then evaluate their signs at a rational
midpoint. This terminates absent resource caps, since distinct polynomial
roots are finitely many and separated, and nonvanishing coefficients
are locally sign constant. If alpha is a rational split point, directly
evaluate at it. The resulting sign list gives the exact positive index
at the isolated algebraic root. A failing event returns P, a rational
isolating interval and the coefficient signs. No approximate eigenvalues.

The bounded implementation returns success only when every endpoint,
open cell and event passes. Any cap failure raises an exception and must
be regarded as inconclusive. The mathematical procedure is finite without
caps; root/bit separation may make some cases impractical.

## Genuine B.41 multirow affine equality obstruction

Take tau=1, D=I_3 and

    Y(t) = [[5/3,0,0], [4t,3t,1], [4t,-3t,1]],  0<=t<=1.

Eliminating the first diagonal pivot P=-16/9 in I-YY^T yields the
row metric M=diag(-9/16,1,1) and Schur residual

    [[0,18t^2-1], [18t^2-1,0]].

Hence there is exactly one positive eigenvalue except at the unique
irrational t=1/sqrt(18), where both residual eigenvalues are zero and
the positive index is zero. Every rational sample, including endpoints,
passes the one-positive-direction condition, yet the interval fails.
This is why algebraic rank-event verification is necessary even for
affine Y. Replacing the last two diagonal entries of D by 101/100
adds 1/100 to both Schur diagonals and restores strict positivity of
at least one eigenvalue throughout the interval.

Under the external B.41 lower bound H>=D-YY^T, success for C=tau D-YY^T
with positive index >=n-b gives the corresponding pointwise D-metric
positive subspace. No common subspace or actual upstream data is assumed.

## Reproduction and boundaries

    python3 -B research/check_b41_polynomial_rank_event.py

X48 scratch: 135 rational synthetic families, 32 accepted and 103 declined;
519 independent exact rational inertia comparisons and 90 one-row oracle
comparisons passed. Explicit tests include the isolated irrational Gram
obstruction and its repaired margin, polynomial isolated zero, permanent
kernel, repeated roots, rational endpoints and misleading endpoints.
Random failures happened to have rational witnesses; the algebraic
witness path was explicitly exercised. Matrix size <=5, entry degree <=4,
polynomial degree <=24, affine column count <=8, input 128-bit and checked
4096-bit work rationals, node cap 511 and refinement depth 96.
No actual B.39/B.40 inequalities, certificate mapping, full formal proof
or PDE trajectory verified. No native build or X24 worker dispatch.
