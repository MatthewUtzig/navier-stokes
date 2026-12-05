# Characteristic-coefficient Bernstein PSD certificates (2026-12-05)

Conditional local reference theorem and checker. Builds on PR #513,
BERNSTEIN_PRINCIPAL_MINOR_PSD_20261205.md. No full Appendix B mapping,
numerical certificate replay or blow-up theorem.

## Theorem

For real symmetric M=A-lambda I at a point, write

    det(t I + M)=t^n+e_1 t^(n-1)+...+e_n.

Then M is PSD if and only if every e_k>=0. Necessity follows from
the nonnegative eigenvalues. Sufficiency follows because a monic
polynomial with all other coefficients nonnegative is strictly
positive for t>0, whereas any negative eigenvalue of M would
supply a positive real root. Symmetry is essential.

For a rational matrix polynomial on [0,1]^2, each e_k is a
rational polynomial. It is the sum of all order-k principal
minors. Certify nonnegative tensor Bernstein coefficients of e_k
on every leaf of a complete dyadic cover. This proves the matrix
inequality globally. Only n scalar polynomials need certification
rather than 2^n-1 individual minors, though polynomial arithmetic
cost and coefficient growth still need budgeting.

Compute e_k without enumerating all minors, by Newton identities
over Q[x,y]:

    e_0=1, s_j=tr(M^j),
    k e_k = sum_{j=1}^k (-1)^(j-1) e_(k-j) s_j.

The identities follow by differentiating det(I+z M) as a formal
power series at z=0, using the inverse geometric series; all
divisions are by positive integers. The verifier performs these
identities exactly using rational polynomial matrix multiplication.

## Strict improvement over individual principal-minor Bernstein

Take v=(x-1/3,1), M=vv^T. Every dyadic subdivision of finite depth
has a leaf with x=1/3 strictly inside its x interval, since 1/3
is not dyadic. The principal minor (x-1/3)^2 vanishes there.
All tensor Bernstein basis functions are positive at interior
points of a cell. If a nonzero polynomial has all nonnegative
coefficients, its value at an interior point must be positive.
Consequently the individual principal-minor certificate cannot
certify this example at any finite subdivision depth.

In contrast e_1=1+(x-1/3)^2 has degree-two x Bernstein coefficients
10/9, 7/9, 13/9 and e_2=0 identically. The characteristic test
certifies the whole square at the root. This is an exact
cancellation improvement, not numerical relaxation of the bound.

The proof-level coefficient test is weaker than requiring each
individual principal minor's nonnegative Bernstein coefficients:
if all minors certify at their own degrees, their common-degree
elevations remain nonnegative, so the sums certify too. This is not
an unconditional runtime dominance claim: degree growth,
computational costs and different admissible input caps matter.

## Bounds, soundness and tests

Same normalized input schema as bernstein_matrix_bound.py,
dimension <=4, with n times each entry degree <=12 in each
coordinate. All coefficient polynomials then have degree <=12.
The shared dyadic subdivision depth/cell budget is unchanged.
Exact zero coefficients are represented by empty dictionaries.
A negative corner coefficient implies the original symmetric
matrix is not PSD; a negative quadratic witness is recomputed
before returning COUNTEREXAMPLE. Failed coefficient tests and
budget exhaustion never return CERTIFIED. Strict uniform
coercivity gives a strictly positive minimum for every e_k;
unbounded subdivision then succeeds by scalar Bernstein
completeness. Rank-deficient cases can still be inconclusive.

Run:

    python3 -B -m unittest discover -s research -p 'test_bernstein*bound.py' -v
    python3 -B research/bernstein_characteristic_bound.py input.json

New tests compare Newton identities with independent principal
minor polynomials, exercise a four-dimensional singular Gram
matrix and a non-dyadic zero, exhaust all 729 symmetric 3x3
constant matrices with upper entries in {-1,0,1} against the
original Schur-based checker, verify counterexample witnesses,
check threshold shifts and reject budget/degree violations.

This improves a candidate verifier component, not the proof
status of any actual Appendix B predicate. Actual certificate
data, normalization, cell coverage and theorem correspondence
remain required.
