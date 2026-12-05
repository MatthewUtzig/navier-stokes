# B.41 interval characteristic sign-count certificate (2026-12-05)

Conditional supplement to B41_INTERVAL_SPECTRAL_MOMENT_20261205.md,
B41_EXTERIOR_MOMENT_POSITIVE_INDEX_20261205.md and
BERNSTEIN_CHARACTERISTIC_PSD_20261205.md. No actual Appendix B
certificate or unforced PDE blow-up is verified here.

## Theorem
Assume H is real symmetric and H >= D-YY^T in Loewner order, where
D=diag(d_i)>0 and the real n-by-m matrix Y is enclosed by rational
entry intervals. For rational 0<tau<=1 and integer 0<=b<n, set
B=Y^T D^(-1)Y, C=tau I_m-B. Compute interval enclosures of the
coefficients of P(t)=det(t I_m+C) in descending order. Let U be the
maximum, over all sign strings consistent with these intervals, of
the number of sign changes after deleting zeros PLUS the number of
trailing zeros in the original string. If U<=b, each realization of
H has a dimension n-b subspace on which x^T H x >
(1-tau) x^T D x for every nonzero x.

Proof: P is monic, with real roots lambda_j(B)-tau, multiplicities
included. Descartes' rule bounds strictly positive roots by the
variation of nonzero coefficient signs. The zero root multiplicity
equals the trailing zero count. Thus at most U eigenvalues of B
are >=tau. Because tau>0, the same count holds for
D^(-1/2)YY^T D^(-1/2), even if n differs from m. On the orthogonal
complement of its top b eigenvectors all eigenvalues are <tau.
Pull that subspace back under D^(1/2); the asserted strict form
bound follows from the Loewner hypothesis. For m=0 the polynomial
is 1 and the bound is zero.

The interval verifier first encloses signed Gram row sums; diagonal
products use the exact square range. Newton identities
e_0=1, k e_k=sum_(j=1)^k (-1)^(j-1)e_(k-j) tr(C^j) give the
coefficients of det(t I+C). Interval addition, multiplication and
positive rational division preserve enclosure, including correlations.
The sign dynamic program keeps (last nonzero sign, trailing zero
count) and the maximum attained variation for that state. A zero
extends the trailing count; a nonzero sign resets it and increments
variation exactly when its sign changes. Induction gives U even
when intervals straddle zero. Equality at tau is counted as bad,
not silently treated as a positive direction.

For point intervals the bound is exact: a monic real-rooted polynomial
with trailing zeros removed has V(P)+V(P(-t)) <= degree (between
consecutive nonzero coefficients with degree gap g, the two variations
sum to at most g). Descartes' two inequalities and the absence of
nonreal roots force equality individually. Thus U counts all
nonnegative roots including multiplicity. This is not a common
basis certificate across an interval family.

## Strict synthetic separation
Take D=I_2, Y=diag(3,s), s in [3/4,4/5], b=1, tau=9/10.
Rank exceeds b. Every trace-power counting test fails because
9^p > 2(9/10)^p for p>=1. The exterior moment also fails:
9*(3/4)^2 > (9/10)^2. Yet the polynomial
(t-81/10)(t+9/10-s^2) has signs (+,-,-) throughout the interval.
The reference Newton interval arithmetic also proves these signs,
hence U=1. This demonstrates a sufficient alternative even when
the previous moment routes are inconclusive; it does not dominate
all robust positive-subspace tests.

## Validation and scope
Run python3 -B test_b41_descartes_index.py from this file's directory.
Exact rational arithmetic only. Caps n<=16, m<=6, input rational
numerator/denominator bits<=128. Work is bounded by these caps;
interval dependency can prevent certification. Rejection is not
evidence of a false B.41 condition. This is an independent diagnostic,
not a modification to the existing acceptance path. The actual
B.39/B.40 enclosures, tree assembly, certificate bytes, Lean
correspondence, profile existence and PDE breakdown remain open.
