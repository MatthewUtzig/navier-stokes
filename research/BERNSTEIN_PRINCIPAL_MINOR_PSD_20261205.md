# Exact principal-minor Bernstein PSD certificate (2026-12-05)

Status: conditional local reference verifier. Dependency: PR #500,
BERNSTEIN_MATRIX_COERCIVITY_20261205.md. No mapping to actual Appendix B
cell data, no full numerical certificate replay, no blow-up theorem.

## Theorem

Let A be a symmetric rational matrix polynomial in x,y on [0,1]^2,
and let lambda be rational. Put M=A-lambda I. For each nonempty
index set J form P_J=det M[J,J] by exact polynomial arithmetic.
If every P_J has nonnegative Bernstein coefficients on every leaf of
a complete dyadic square subdivision, then A>=lambda I everywhere.

Proof: the tensor Bernstein basis is nonnegative and sums to one,
so P_J>=0 on each certified leaf. For a real symmetric matrix M
at any point, the expansion

    det(t I+M)=t^n+sum_{k=1}^n t^(n-k) sum_{|J|=k} det M[J,J]

is strictly positive for t>0 when all principal minors are
nonnegative. A negative eigenvalue would give a positive root,
contradiction. This proves PSD including zero eigenvalues.
Conversely PSD implies all principal minors nonnegative by restriction.
Leading principal minors alone are insufficient for semidefiniteness:
diag(0,-1,0) has all leading minors zero but is not PSD.

## Strict improvement over coefficient-matrix PSD for singular cases

Take M(x,y)=[[1,x],[x,x^2]]. It is vv^T with v=(1,x),
and has minors 1, x^2, and 0. They certify at the root square.
In contrast on any dyadic x interval [a,a+h] of positive length,
the degree-two middle Bernstein coefficient matrix is

    [[1,a+h/2],[a+h/2,a^2+a*h]].

Its determinant is -h^2/4, so the earlier common-degree coefficient
matrix PSD test never certifies this example by finite subdivision.
For every x,y the matrix is PSD, with rank exactly one.
The same cancellation is useful for rank-deficient polynomial Gram blocks.
The new method is not asserted to dominate the coefficient-matrix test
for all inputs or finite budgets; the two are complementary.

## Soundness and limits

The checker uses the existing matrix input schema (upper-triangle terms,
canonical rationals, threshold, depth/cell caps) with dimension <=3 and
entry bidegree <=4, so each minor has bidegree <=12. It shares the
dyadic cell budget across all 2^n-1 minors. Empty polynomial dictionaries
represent exact zero. Only a complete certified leaf cover returns
CERTIFIED. Failure of a Bernstein coefficient or exhaustion of a cap
does not refute the inequality. A negative corner minor is checked
by direct polynomial evaluation and a negative quadratic witness
from the original shifted matrix is recomputed before returning
COUNTEREXAMPLE. Malformed inputs are rejected; no floats or eigenvalue
approximations are used.

For strict uniform coercivity, all minors are uniformly positive
on the compact square. The earlier scalar Bernstein completeness
argument applies to each polynomial; a common sufficiently fine
dyadic subdivision then succeeds without caps. More generally,
the same conclusion holds when each minor is identically zero or
uniformly strictly positive. Isolated zeros of other minors can
still prevent this sufficient certificate from succeeding.

## Reproduce

    python3 -B -m unittest discover -s research -p 'test_bernstein*bound.py' -v
    python3 -B research/bernstein_principal_minor_bound.py input.json

The determinant expansion is checked against an independent 3x3
formula; tests include singular rank-one Gram blocks, shifted
thresholds, nonleading-minor failures, exact negative witnesses,
interior counterexamples, budget exhaustion and malformed input.
The 3x3 bound avoids exponential large-block enumeration. For larger
blocks use the existing matrix-coefficient checker or a separately
audited structured certificate.

Next obligation: obtain the actual normalized Appendix B matrix
polynomials and prove their correspondence to the theorem predicates,
including denominators, domain coverage, and all omitted cells.
