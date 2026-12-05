# B.41 interval Schur-inertia refinement (2026-12-05)

Conditional reference improvement building on the exact characteristic
sign-count certificate (PR #547), not validation of upstream Appendix B
data or a proof of PDE blow-up.

## Lemma
Let C be symmetric and enclosed in a symmetric rational interval matrix.
A fixed pivot index set I with complement R determines
C=[[P,U^T],[U,V]]. If every realization of P is invertible, exact
congruence by the block unit triangular matrix with upper-right block
-P^-1 U^T gives diag(P,S), where S=V-U P^-1 U^T. Sylvester's law of
inertia therefore makes the nonpositive index additive:
n_-(C)+n_0(C)=n_-(P)+n_-(S)+n_0(S).

For a 1x1 pivot whose interval excludes zero, n_-(P) is either zero
or one as indicated by its strict sign. For a symmetric 2x2 pivot
P=[[a,b],[b,d]], if the rational interval for ad-b^2 is strictly
negative, P has one negative and one positive eigenvalue, uniformly.
No square roots are necessary. Its inverse is
[[d,-b],[-b,a]]/(ad-b^2), enclosed by interval arithmetic.
In both cases reciprocal intervals are used only if they exclude zero.

Enclose S entrywise, retaining symmetry, and repeat at most m times.
If no certified pivot remains, apply the characteristic sign-count
upper bound to the unresolved symmetric block. Add the exact negative
pivot count. This is a rigorous upper bound for the number of
nonpositive eigenvalues of every actual C. Since both this bound and
the direct characteristic bound are valid, their minimum is valid.
No assertion of a common positive subspace for all realizations.

For B.41, use C=tau I-Y^T D^-1 Y and the same H>=D-YY^T hypothesis
and tau>0 as PR #547. The resulting bad-index bound <=b certifies
an (n-b)-dimensional subspace with H>(1-tau)D on that subspace.
All normalization and actual certificate input obligations persist.

## Strict synthetic separation
D=I, Y=diag(s,1/2), s in [2,10], tau=1, b=1.
Then C=diag([ -99,-3 ],3/4). Interval Newton identities can
overestimate e_2 enough to include positive values, so the direct
sign-count test gives upper bound 2. Two strict scalar pivots count
exactly one negative direction. Thus the refinement certifies the
required positive index. The exact characteristic theorem is not
weaker; this example separates two interval enclosures.

A matrix [[0,1],[1,0]] has no nonzero scalar diagonal pivot, but
the negative 2x2 determinant certificate resolves its inertia.
At a zero pivot no division is performed. An all-zero residual is
counted entirely as nonpositive; threshold equality never disappears.

## Scope and reproduction
Run python3 -B research/test_b41_interval_schur_inertia.py and
python3 -B research/test_b41_descartes_index.py.
The first-pivot choice is deterministic, not optimized. Exact Fraction
arithmetic and input caps are inherited from PR #547. Interval wrapping
and rational denominator growth may limit practical coverage; this is
not a general large-matrix or native-acceleration implementation.
A failed sufficient test is inconclusive. No upstream certificate,
Lean rebuild, remote dispatch or exact PDE trajectory is supplied.
