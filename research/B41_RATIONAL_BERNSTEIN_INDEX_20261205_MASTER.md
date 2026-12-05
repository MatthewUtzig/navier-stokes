# Rational-matrix B.41 Bernstein positive-index cover

Conditional exact reference theorem following PRs #603 and #609.
Base 6546bbfc03e71aad91707a0a7eb154e8cba67d10.
No actual Appendix B field mapping, Lean replay or PDE blow-up verified.

## Theorem: sign-aware denominator clearing

Let N(s) be a real symmetric rational-coefficient polynomial matrix
and q(s) a scalar rational-coefficient polynomial on [0,1]^2.
For fixed rational threshold lambda, define A(s)=N(s)/q(s)
only when q(s) is nonzero. Set M(s)=N(s)-lambda*q(s)*I.

On any subcell where the exact Bernstein coefficients of q are
strictly positive (respectively negative), q has sign sigma=+1
(respectively -1) everywhere. Then

    A(s)-lambda I = sigma M(s)/|q(s)|.

Inertia is unchanged by positive scalar multiplication. For sigma=+1
use the characteristic coefficients e_k of det(t I+M); for sigma=-1
use (-1)^k e_k, including e_0=1, since these are the characteristic
coefficients of -M. The sign-aware Descartes upper bound from PR #603
therefore certifies the nonpositive index of A-lambda I on the leaf.
A complete subdivision cover with q strictly signed and upper bound
<=b on every leaf proves q is nowhere zero and A has at least n-b
eigenvalues strictly above lambda throughout the square.

No square root, approximate reciprocal, or assumption that the
denominator is positive is required. In particular, a zero denominator
cannot be silently cancelled even if the same polynomial factor occurs
in the numerator: the declared rational representation is undefined
there unless a separate extension theorem is supplied.

The uncapped adaptive search terminates if q is nowhere zero and
A-lambda I has at most b nonpositive eigenvalues at every point:
the continuous nonzero q has locally stable sign, its Bernstein
enclosures converge under restriction, and the local sign-completion
lemma in PR #603 applies to sigma M even at internal coefficient zeros
or zero eigenvalues counted in b. Compactness and the finitely branching
subdivision argument give finite termination. The bounded checker can
still return INCONCLUSIVE.

## Scope for elimination-derived forms

This is a conditional tool for normalized B.41 models in which local
elimination or Schur complements have produced rational functions.
A common denominator and the exact numerator identity must be
independently verified from the original rational entries. For
multiple denominators, their nonvanishing and any common-denominator
conversion are separate obligations. The current code accepts one
common denominator; it does not derive it or validate actual signed
tree elimination. If the supplied matrix is only a lower bound for
the relevant root form, the Loewner comparison and state/terminal
hypotheses still need proof. No input data from the missing original
certificate are instantiated here.

## Strict examples

- q=x^2-x+5/16 is strictly positive (minimum 1/16), but its root
  Bernstein enclosure has a negative coefficient. One subdivision
  certifies q and the index of diag(1,-1)/q.
- q=-1-x and N=diag(-2,1) require the negative-denominator sign
  correction. At lambda=3/4 the index budget b=1 succeeds; at lambda=1
  the first eigenvalue equals the threshold at x=1 and the strict
  test fails.
- q=(x-1/3)^2 and N=q, n=1: the formal cancellation to 1 is not a
  valid nonvanishing receipt. The checker declines every tested cap.

## Reproduce

    python3 -B research/test_b41_rational_bernstein_index.py
    python3 -B research/b41_rational_bernstein_index.py INPUT.json

Schema navier_stokes.rational_bernstein_positive_index.v1 uses the
existing matrix fields, interpreting terms as the numerator, plus
denominator_terms (triples of exponent, exponent, canonical rational)
and max_nonpositive. All caps remain bounded: n<=4, characteristic
bidegrees <=12, dyadic depth <=6, visited cells <=256, denominator terms
<=49, canonical rational strings <=96 characters. Exact synthetic tests
cover negative denominators, threshold equality, poles, subdivision,
work caps, malformed inputs and independent inertia grid regressions.
Grid comparisons are regression tests, not the proof of full coverage.
No fleet worker dispatch or native backend is introduced.
