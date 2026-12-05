# Adaptive exact-rational B.41 positive-index cover (2026-12-05)

Classification: conditional finite-dimensional result and bounded synthetic
reference verifier. No authentic Appendix B data or PDE blow-up is certified.
Base inspected: 1e7c6b27361c7a37e14b7c4a084fa87421eebc8b (PR #562).

## Statement

Assume H(Y) >= D - Y Y^T in Loewner order for a positive diagonal rational
D of size n and a real n-by-m Y enclosed in a compact rational entry box.
The normalized B.41 lower form and its provenance are external obligations.
Fix rational 0 < tau <= 1 and integer 0 <= b < n. Set C(Y)=tau D-Y Y^T.
On a subbox enclose C entrywise, using exact square ranges on the diagonal,
and symmetric rational midpoint M and radius R. Let d_i=sum_j R_ij and
L=M-diag(d_i). For every x,
|x^T(C-M)x| <= sum_ij R_ij |x_i||x_j| <= sum_i d_i x_i^2,
by symmetry and 2|x_i x_j| <= x_i^2+x_j^2. Thus C >= L uniformly.

If L has at least k=n-b strictly positive eigenvalues, its positive spectral
subspace has dimension at least k and H(Y) > (1-tau)D as a quadratic form
on that subspace, with strictness for nonzero x. Exact congruence verifies
the positive index: a nonzero scalar pivot contributes its sign, with the
remainder given by the Schur complement. If all diagonals vanish but an
off-diagonal c is nonzero, the 2x2 block [[0,c],[c,0]] has inertia (1,1,0)
and inverse [[0,1/c],[1/c,0]]. A zero residual contributes zero eigenvalues.
No zero pivot is counted as positive. Sylvester inertia is preserved at
each elimination. There is no floating-point spectral calculation.

## Finite adaptive cover and completeness (unbounded mathematical search)

Bisect the longest nondegenerate Y-entry interval at its rational midpoint
(ties lexicographic). Stop a leaf when the index test succeeds. If every
Y in the original box has lambda_k(C(Y))>0, where eigenvalues are ordered
decreasingly, compactness and eigenvalue continuity give a uniform gap
delta=min_Y lambda_k(C(Y))>0. Along every infinite longest-side bisection
path all side lengths tend to zero: for any epsilon>0, each side of
initial finite length can be halved only finitely often while >epsilon.
The entry enclosure radii tend uniformly to zero as box diameters shrink,
because the products are polynomials on a bounded box. If rho=max_i d_i,
then ||C(Y)-L||_2 <= 2 rho (operator norm of a symmetric matrix bounded
by its maximum absolute row sum). Min-max gives lambda_k(L)>=delta-2rho.
All sufficiently fine boxes therefore pass. A finitely branching binary
tree with arbitrarily long paths would have an infinite path; hence the
uncapped search terminates after finitely many nodes. This theorem does
not imply termination within the implementation's finite resource caps.

The positive subspace may differ across leaves. The basis-free terminal
metric in B41_BASIS_FREE_TERMINAL_METRIC_20261205.md can use this index
conclusion under its separate state and gauge hypotheses, because its
quotient lower bound is uniform even when the trial subspace varies.
For correlated inputs the test over the enclosing independent box is
sufficient but completeness is only claimed for the full box.

## Strict separation from a fixed positive line

Take D=I_2, tau=1, b=1, and Y=[[s,0],[1,1/4]], s in [-2,2].
Since ||Y e_2||=1/4, the smallest eigenvalue of YY^T is at most 1/16
(the two square Gram matrices have the same eigenvalues). Hence C has
one positive eigenvalue at least 15/16 for every s. But for any nonzero
x=(a,b'), the minimum of x^T C(s)x over the endpoints is
a^2+15 b'^2/16 - (2|a|+|b'|)^2 =
-3a^2-4|a b'|-b'^2/16 < 0. Thus no common positive line exists.
The initial interval diagonal lower matrix is diag(-5,-33/16), which
fails. Bisection succeeds with 11 nodes and 6 leaves, depth 3:
00,010,011,100,101,11. Each bit selects a deterministic half.

## Reproducibility and limits

    python3 -B research/test_b41_adaptive_index_cover.py

Seven synthetic exact-rational tests ran model-side: 200 known-inertia
congruences, 100 random boxes (86 certified), 624 exact vertex regression
comparisons, the rotating positive line, equality rejection, malformed
inputs, budget exhaustion, missing/forged/duplicate leaf rejection, and
the scalar/2x2/zero pivot cases. Vertex tests are regressions, not the
proof of interior coverage. The reference search has caps n,m<=12,
511 nodes, depth<=24, 128-bit input and 4096-bit intermediate rationals.
A replay verifier independently walks the deterministic partition tree
and tests every leaf; a partial cover cannot certify. Nonacceptance is
inconclusive. No actual B.39/B.40 enclosure, tree provenance, complete
Appendix B certificate, Lean replay, or PDE reconstruction is supplied.
No worker dispatch or native build was performed.
