# B.41 lifted Schur multiplier certificate (2026-12-05)

Conditional finite-dimensional proof-audit improvement following
[B41_GROUPED_VERTEX_MAJORANTS_20261205.md](B41_GROUPED_VERTEX_MAJORANTS_20261205.md)
(PR #504) and [B41_SIGNED_PROJECTED_MARGIN_20261205.md](B41_SIGNED_PROJECTED_MARGIN_20261205.md).
No concrete Appendix B certificate, Lean theorem or unforced blow-up is verified.

## Proposition

Assume H >= D - YY^T, D=diag(d_i)>0, Y=C+Delta, |Delta_ij|<=r_ij.
Fix an n-by-k rational trial basis K, k>=|A|, with row vectors v_i.
Let G=K^T D K, B=C^T K (m-by-k), eta>=0. For every r_ij>0
choose a rational a_ij>0; set a_ij=0 when r_ij=0. Define

    T = sum_(i,j:r_ij>0) a_ij v_i^T v_i,
    w_j = 1 - sum_(i:r_ij>0) r_ij^2/a_ij,
    W = diag(w_j),
    M = G - T - B^T W^(-1) B.

If every w_j>0 and M-eta I is strictly positive definite, then
K^T H K >= M for all admissible Y, so q(Kx)>eta ||x||^2 for x!=0.
K is injective and H has positive index at least k. The full matrix
M can also serve as the input margin of the state-terminal bridge in
PR #501. The original B.41 lower bound and state hypotheses remain
independent proof obligations.

Proof: for arbitrary x in R^k and z in R^m, the exact uncertain term
obeys

    2 sum_ij Delta_ij (v_i x) z_j
        >= -x^T T x - sum_j (1-w_j) z_j^2

by scalar weighted Young, regardless of correlations or signs of Delta.
Thus the lifted block matrix

    [ G     (Y^T K)^T ]       [ G-T   B^T ]
    [ Y^T K    I_m   ]   >=  [ B      W  ].

For each fixed x, minimize both quadratic forms over all z. The
left minimum is x^T (G-(Y^T K)^T(Y^T K)) x. The right minimum is x^T M x
because W>0, proving the claimed Loewner lower bound. Strict positivity
implies injectivity, then min-max gives the positive-index conclusion.
With zero radii the method is exact on the chosen normalized subspace.

Unlike full-box or grouped vertex enumeration, this requires no vertex
enumeration. Form row sums of a_ij first. The arithmetic cost is
O(nmk+(n+m)k^2+k^3) with dense input; W stays diagonal. The certificate
contains one positive multiplier per uncertain entry. It is sufficient,
not necessary: failure to find suitable multipliers or a rejected
witness does not refute the normalized condition. Rational bit growth
is not captured by the arithmetic-operation count.

## Strict example versus projected absolute uncertainty

Let n=k=2, m=1, K=[[1,1],[1,-1]], D=diag(2,1/4),
C=0, r=(1,0)^T. The first uncertain row of Y generates a projected
perturbation proportional to (1,1), not two independent uncertain
coordinates. Choose a_11=3/2, a_21=0 and eta=1/4. Then W=1/3 and

    G=[[9/4,7/4],[7/4,9/4]],
    T=(3/2)[[1,1],[1,1]],
    M=[[3/4,1/4],[1/4,3/4]].

M has eigenvalues 1 and 1/2. M-eta I is SPD.
The earlier signed projected diagonal envelope instead uses E=(1,1),
P=E^T E, and positive weights (s,t). Its diagonal charge has trace
2+t/s+s/t >=4. The trial x=(1,-1) has x^T G x=1 but diagonal
charge >=4, so that envelope fails for every positive weight.
This is a strict improvement on this example, not a general dominance
claim. The exact vertex oracle still certifies this small box.

## Reproducibility

    python3 -B research/test_b41_lifted_schur.py

The reference checker uses Fraction arithmetic, exact LDL/Schur pivots,
strict W positivity, fixed small dimensions and no search. Inputs
must be exact rationals, not binary floats; malformed inputs fail.
The regression includes a correlated-projection example, exact
boundary rejection, no uncertainty, nonzero centers, and direct
vertex domination of the certified matrix. It does not replace a
production interval solver or modify current B.41 acceptance rules.

Next obligation: obtain actual B.39/B.40 interval data, map the root
form and multiplicities to H >= D-YY^T, supply a witness K and
multipliers, and connect the resulting margin to a formally checked
terminal theorem.
