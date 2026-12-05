# Rational compression witness for the B.41 exterior quotient
2026-12-05 — conditional finite-dimensional improvement of PR #559.

Let H >= D-YY^T, D diagonal positive, A=D^(-1/2)Y, and lambda_i the
decreasing eigenvalues of AA^T. The exterior quotient requires an
upper bound E for e_(b+1)(lambda) and lower bound L for
prod_(i=1)^b lambda_i. This note constructs L from arbitrary rational
trial subspaces rather than just coordinate compressions.

Take an exact real rational n-by-b full-column-rank matrix W.
M=W^T D W is positive definite. The columns of
Q=D^(1/2) W M^(-1/2) are orthonormal, so by interlacing

    det(W^T YY^T W) / det(M)
      = det(Q^T AA^T Q) <= prod_(i=1)^b lambda_i.

Cauchy-Binet writes the numerator as the sum over b-column sets J
of det((W^T Y)_:J)^2. Enclose each entry of W^T Y by exact signed
linear interval arithmetic, then enclose each minor determinant.
For an interval [l,h], a lower bound for its square is zero when it
contains zero, otherwise min(l^2,h^2). Sum these lower bounds and
divide by the exact positive det(M). The quotient L_W is a certified
lower bound for the leading spectral product; no square roots need
be computed. Combine L_W with the previous lower bound by max.
If E < tau L_W, with 0<tau<=1, the dimension n-b strict
D-metric margin 1-tau follows from PR #559.

Strict example: n=m=4, D=I, b=1, s=(1,1,-1,-1),
Y_ij=1/2+3 s_i s_j/16, tau=3/4. The two nonzero singular values
are 2 and 3/4 (orthogonal rank-one terms), hence E=9/4,
S=73/16, and the previous coordinate lower bound is L=73/64.
None of E<tau^2, E<tau L, or 2E<tau S passes.
For W=(1,1,1,1)^T the compression lower bound is exactly 4,
so E < tau*4=3. The new test succeeds even where all three prior
criteria fail.

The witness is supplied externally. Heuristic floating-point
eigenvectors could propose it, but only the rational witness and
exact interval inequalities authorize acceptance. A singular witness
is rejected; work and input sizes remain bounded by the reference
checker. Failure is inconclusive. A Y-dependent positive subspace
is certified, not a shared state-terminal trial basis.

Reproduce: python3 -B research/check_b41_exterior_witness.py
Four focused synthetic tests exercise the strict improvement, witness
rescaling, a nonorthogonal two-column witness, weighted D, malformed
witnesses and exact PSD vertex regressions. No actual upstream
certificate data, formal theorem instantiation, PDE solution, or
blow-up proof verified. No worker dispatch or fleet policy change.
