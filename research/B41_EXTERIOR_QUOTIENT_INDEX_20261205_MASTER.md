# B.41 exterior-moment quotient positive-index certificate (2026-12-05)

Conditional finite-dimensional result; no upstream certificate, Lean build,
or PDE blow-up theorem verified. Base e0013d3982d13eeea84acf703de8aa5717da91c3.
Extends B41_EXTERIOR_MOMENT_POSITIVE_INDEX_20261205.md.

Assume H >= D-YY^T in Loewner order with D diagonal positive, Y real,
and exact rational interval enclosures of its entries. Write A=D^(-1/2)Y
and let lambda_1 >= ... >= lambda_n >= 0 be the eigenvalues of AA^T.
Fix 0 <= b < n, r=b+1, and 0 < tau <= 1. If rank(Y) <= b the result
follows immediately. Otherwise let E be an upper bound for e_r(lambda),
the sum of squared r-minors of A by Cauchy-Binet.

For every b-row set I and b-column set J enclose det(Y_IJ) in [l,h].
A lower bound ell_IJ for the squared A-minor is zero if 0 is in [l,h],
otherwise min(l^2,h^2)/prod_(i in I) d_i. For b=0 use 1.
Let L be the maximum of the row sums and column sums of ell_IJ,
and S the total sum. A fixed row sum is bounded above by the determinant
of the corresponding principal compression of AA^T, by Cauchy-Binet.
Interlacing bounds that determinant by prod_(i=1)^b lambda_i. The same
argument for A^T A proves the column-sum bound (the positive spectra
agree; pad with zeros). Thus L <= prod_(i=1)^b lambda_i and S <= e_b.

Since E >= e_r >= prod_(i=1)^r lambda_i >= L lambda_r,
E < tau L implies lambda_r < tau. Independently,
r e_r = sum_(|I|=b) prod_(i in I) lambda_i * sum_(j not in I) lambda_j.
Every complement includes at least one of the largest r eigenvalues, so
r e_r >= lambda_r e_b. Hence r E < tau S also implies lambda_r < tau.
Combine these strict tests with the prior sufficient test E < tau^r.

On the complement of the top b eigenvectors, I-AA^T > (1-tau) I in
quadratic-form order. Pull back by D^(1/2) to obtain an (n-b)-dimensional
subspace where x^T H x > (1-tau) x^T D x for every nonzero x. The
subspace can depend on Y; this is not a shared-basis terminal receipt.

Example D=I, Y=diag(100,t), t in [1/4,1/2], b=1, tau=1/2:
E=2500, L=10000, S=160001/16. The old test fails, but E<tau L.
At Y=diag(100,1), tau=1, the strict test fails as required.

Reproduce: python3 -B research/check_b41_exterior_quotient.py
The implementation uses the previous bounded rational determinant
and upper-moment checker, and separately caps lower-moment work.
Synthetic tests check the strict improvement, equality rejection, rank
and zero budget, aggregation, and 250 rational boxes with 1792 exact
PSD vertex comparisons on 112 accepted boxes. Vertex tests are
regressions only; the proof covers the full interval. No actual B.39/B.40
normalization, authentic certificate mapping, or full formal theorem
correspondence is supplied. Failure is inconclusive.
