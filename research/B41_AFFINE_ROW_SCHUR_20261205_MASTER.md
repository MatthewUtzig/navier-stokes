# B.41 exact affine-row positive-index decision (2026-12-05)

Classification: conditional finite-dimensional theorem with bounded exact-rational
reference implementation. No actual Appendix B certificate, full Lean replay
or unforced PDE blow-up verified. Extends B41_ADAPTIVE_INDEX_COVER_20261205.md
and B41_INTERVAL_SCHUR_INERTIA_20261205.md. Inspected baseline b1a784b294d1999c14cb3080b371ed1e66799096.

## Theorem

Assume H(t) >= D-Y(t)Y(t)^T in Loewner order, D diagonal strictly positive,
0<tau<=1, and t in a closed rational interval [l,h]. All entries of Y are
rational constants except one row y(t)=a+t b, with rational a,b. Put
C(t)=tau D-Y(t)Y(t)^T and k=n-bad_budget, with 1<=k<=n.
There is an exact rational decision of n_+(C(t))>=k for every t.
A false decision produces a rational t where the normalized lower matrix
does not have the required positive index; this is not evidence that H fails.

Permute the varying row last. The fixed principal block is P, the coupling
u(t) is affine, and the last diagonal c(t) is quadratic. Eliminate P
by rational congruence. A nonzero diagonal pivot contributes its sign;
if all diagonals are zero but some off-diagonal entry p is nonzero,
the principal block [[0,p],[p,0]] contributes one positive and one negative
direction and has rational inverse. Each Schur update keeps the remaining
fixed block constant, couplings affine and last diagonal quadratic.
Continue until the fixed residual block is zero. Thus C(t) is congruent
to a constant nonsingular block of positive index r, together with

    [[0_j, v(t)], [v(t)^T, s(t)]]

where v is affine, s is quadratic, and j may be zero.
If v(t) is nonzero, align one zero-block coordinate with it, yielding
a 2-by-2 block of negative determinant and j-1 zeros, so the residual
positive index is one. If v(t)=0, the residual positive index is one
exactly when s(t)>0, and zero otherwise. This also covers j=0.

If r>=k the decision is affirmative; if r+1<k it is negative with t=l.
Otherwise require s(t)>0 on the common zero set of the affine v.
A nonzero constant component or inconsistent affine roots gives no common
zero. A nonconstant component pins a single rational candidate, which
must satisfy all other equations and belong to [l,h]. If all components
vanish identically, minimize s at the endpoints and, if its quadratic
coefficient is positive, its stationary point when interior. The minimum
is attained at a rational t. Equality is rejected, including endpoints.
These cases exhaust all possibilities, hence the procedure is exact
for the stated family (subject to reference implementation resource caps).
All operations are rational. A positive result gives an (n-bad_budget)
dimensional subspace at each actual t on which H>(1-tau)D strictly;
the subspace need not be common to all t. Compactness and continuity
give a uniform positive eigenvalue margin, but this checker does not
supply an explicit lower bound on its magnitude.

## Counterexample to varying-subspace vertex-only checks

D=I, tau=1, Y(t)=[[t,2],[2,0]], t in [-4,4]. The constant block is -3,
and scalar Schur residual is -3+t^2/3. Both endpoints have positive index
one, but t=0 has zero positive eigenvalues. This is a full independent
one-entry box. It does NOT contradict the fixed-K vertex theorem, which
requires the same trial subspace at every vertex. This case is useful
as a negative regression for any proposed adaptive-cover shortcut.

Singular fixed block: Y(t)=[[t,1/2],[1,0]], D=I, tau=1. The null coupling
is -t. At t=0, s=3/4>0, so index >=1 for all t. Replacing 1/2 by 1
gives equality at zero and must be rejected, even though every other
parameter passes.

## Reproduction

    python3 -B research/check_b41_affine_row_schur.py

X48 scratch readback: 260 deterministic rational instances (83 accepted,
177 declined), 1256 independent exact characteristic-polynomial/Descartes
positive-index comparisons, and explicit boundary, saddle-pivot, singular
and malformed-input cases passed. Every declined instance was independently
checked at its returned rational witness. Accepted-instance sample checks
are regressions only; the congruence argument proves interior soundness.
The verifier limits dimensions to 12, input rational bit size to 128 and
checked intermediate bit size to 4096, declining by exception on excess.
It is not a complete verifier for multirow uncertainty or arbitrary B.41 data.
The actual local B.39/B.40 hypotheses, tree assembly, authentic certificate
bytes and formal/PDE reconstruction are external obligations. No X24
dispatch, native build, route attestation or live Moana changes occurred.
