# Square-root-free weighted Gram inertia

## Scope

A reference diagnostic for real negative-column penalties with rational
nonnegative weights, including time/cell weights arising from complex
realification. It is not an upstream Appendix B certificate or a proof of
the PDE statement.

## Proposition

Assume D is a positive diagonal n-by-n matrix, the columns z_j of Z are
real, and H >= D - sum_j w_j z_j z_j^T in the Loewner order, where
0 <= w_j <= u_j are bounded weights. Let 0 < tau <= 1 and b < n.
Drop all columns with u_j = 0 and put U = diag(u_j) on the remaining
columns. Define the symmetric shifted matrix

    C = tau U^(-1) - Z^T D^(-1) Z.

If C has at most b nonpositive eigenvalues, there is a subspace of
dimension n-b on which H > (1-tau)D (strictly as quadratic forms).

Indeed, congruence by U^(1/2) gives tau I - U^(1/2)Z^T D^(-1)Z U^(1/2).
Its nonpositive count equals the number of eigenvalues >= tau of
D^(-1/2) Z U Z^T D^(-1/2), using the equality of nonzero singular-value
spectra and tau > 0. The remaining eigenspace has strict margin.
Since replacing the weights by their upper endpoints increases the
negative penalty, this subspace works for every admissible weight at
that fixed Z. It may vary with Z.

No square roots are needed in the rational implementation: construct
the ordinary tau I - Z^T D^(-1)Z enclosure and change diagonal entry j
by tau(1/u_j-1). All original input intervals are validated before
discarding any zero-weight columns. The Descartes and Schur upper bounds
apply to this symmetric enclosure without modifications. Threshold
equality is counted as bad. All positive column weights remain in the
ordered column list, including duplicates.

## Complex realification application

For real y, complex E and f, and t >= 0, write E^* f = a+i c. Then

    t |f^* E y|^2 = t (a^T y)^2 + t (c^T y)^2.

The pair of rational interval columns a,c can therefore carry weight
t directly. One need not replace sqrt(t) by a rational upper bound,
which can lose strict margin. This identity alone does not establish
the complex local slack inequality, coordinate restriction, tree
assembly, or actual IsState correspondence.

## Regression example

D=I, Z=diag(3/5,1), weights (2,9), tau=3/4, b=1.
The first normalized penalty is 18/25 < 3/4, so the weighted method
certifies one strict positive direction. Inflating sqrt(2) to 3/2
changes that penalty to 81/100 > 3/4, losing the sufficient test.

Run: python3 -B research/test_b41_weighted_gram_inertia.py

The suite compares exact rational inertia of tau D - Z U Z^T with
the shifted-column result on rectangular point matrices, and checks
interval corners and centers against independent exact point inertia.
The same bounded dimensions and exact input rational syntax as the
existing B.41 reference checker apply. No worker dispatch, native
build, Lean verification, or upstream mapping is claimed.
