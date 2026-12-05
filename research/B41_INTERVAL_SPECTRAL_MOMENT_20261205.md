# B.41 interval spectral-moment positive-index certificate (2026-12-05)

Conditional finite-dimensional supplement to B41_RANK_BOUND_GENERALIZATION_20261205.md
and B41_ROBUST_PENALTY_CERTIFICATE_20261205.md. This is not the actual
Alpoge–Buckmaster numerical certificate or a proof of PDE blow-up.

## Lemma

Suppose H is a real symmetric n-by-n matrix, n=a+b, a>0, b>=0, and
H >= D - YY^T in Loewner order for D=diag(d_i)>0 and Y an n-by-m matrix.
The local-to-global B.41 inequality, pivot coverage and all penalty
normalizations are separate hypotheses. Let B=Y^T D^(-1)Y. Fix an integer
p>=1 and rational 0<delta<1. If

    tr(B^p) < (b+1)(1-delta)^p,

then H has at least a positive eigenvalues, and on a subspace S of
dimension at least a, x^T H x > delta x^T D x for every nonzero x in S.
In particular its a-th largest eigenvalue is at least delta min_i d_i.

Proof: B is PSD; b+1 eigenvalues >=1-delta contradict the trace bound.
The nonzero spectrum with multiplicity of B equals that of
A=D^(-1/2)YY^T D^(-1/2). Hence at least a eigenvalues of A are
strictly below 1-delta. Map their spectral subspace by D^(-1/2).
For x in the resulting S, write z=D^(1/2)x. Then x^T H x >=
z^T(I-A)z > delta||z||^2 = delta x^T D x. Min-max gives the stated
eigenvalue conclusion. This does not require a common S for all Y.

## Interval extension

For intervals Y_ij in [l_ij,u_ij], enclose B_jk by summing exact
interval products Y_ij Y_ik / d_i over i. On the diagonal use the exact
square range (zero lower bound if the input straddles zero).
Let M_jk be the maximum absolute endpoint of that Gram interval.
This retains cancellation of signed row contributions. Then

    0 <= tr(B^p) <= tr(M^p)

because the trace is a sum over closed index walks of length p, and
each signed product is bounded by the product of the entrywise
nonnegative majorants. M need not be PSD. Thus the same strict
test with tr(M^p) suffices for each realization, including correlated
subsets of the interval box. It is a sufficient test, not necessary.
The resulting subspace may depend on the realization. Do not use this
to claim a simultaneous common trial subspace.

## Exact full-rank interval example

Take n=m=3, b=1, D=I, Y diagonal with entries in [1,51/50],
[83/100,17/20], [83/100,17/20]. Every Y is full rank.
At delta=1/100, the trace tests p=1 and p=2 fail, but p=3 passes:

    (51/50)^6 + 2(17/20)^6 < 2(99/100)^3.

Thus all realizations have two positive eigenvalues for the lower form.
This illustrates why higher spectral moments can help despite a failed
raw rank budget or first-moment test. Higher p is not always better:
a single large eigenvalue can dominate the bound. Equality must not pass.

## Reference implementation

    python3 -B research/test_b41_spectral_moment_bound.py

The standalone verifier uses exact Fraction endpoints, strict comparisons,
O(n m^2 + p m^3) arithmetic operations and a bounded operation estimate.
It avoids interval vertex enumeration; however, rational bit complexity
is not bounded by the operation estimate. The reference checker limits
p to 8. A work-budget rejection is inconclusive. Tests cover exact
equality rejection, signed cancellation, higher moment separation,
malformed input and independent cycle-expansion checks at every corner
and the center of 18 synthetic 3-by-2 boxes.

A failed certificate test does not refute B.41. This supplements, but
does not alter, the existing B.41 acceptance predicates. Actual
certificate bytes, B.39/B.40 enclosures, formal correspondence, and
complete certificate replay remain outstanding.
