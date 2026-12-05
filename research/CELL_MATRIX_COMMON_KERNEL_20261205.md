# Exact common-kernel compression for cell positivity

Date: 2026-12-05. Conditional reference theorem, extending PRs #508
and #520. No actual certificate, theorem instantiation or blow-up claim.

## Structural kernel identity

Let B(x,y)=A(x,y)-lambda I=sum B_ij x^i y^j, a symmetric rational
matrix polynomial. Define N=intersection ker B_ij. Then N equals
intersection ker B(x,y) over any rectangle with nonempty interior.
One inclusion follows from linearity; for the other, for fixed v
the components of the polynomial B(x,y)v vanish on an open set,
so every coefficient vanishes.

Let S be the span of all rows of all B_ij. Then S=N^perp by the
definition of a kernel. Take independent rational rows spanning S
and put their transposes in columns of a full-column-rank K.
Every real vector v has a unique decomposition v=Kz+w with w in N.
Since B_ij are symmetric and annihilate N,

    v^T B(x,y) v = z^T K^T B(x,y) K z.

Thus positivity of the original shifted matrix is equivalent to
positivity of the compressed polynomial K^T B K on the same cell.
No numerical nullspace tolerance or rational orthonormalization
is needed. This equivalence concerns PSD at threshold lambda;
one must not compare the compressed matrix against lambda I.
If a further Euclidean margin mu is desired on S, the correct
compressed threshold is mu K^T K, not mu I.

If S has dimension zero, B is identically zero and certification
is immediate. If S has full dimension no compression is necessary.
Otherwise exact elimination on the stacked rows finds a basis.
Rows of reduced form are used only to test independence; the
implementation retains independent original rational rows. Every
new reduced row vanishes at every earlier pivot; induction proves
the span and rank are preserved.

## Variable curvature and structural nullspaces

PR #520 preserves the exact directions of constant curvature
matrices. Its midpoint-radius diagonal majorant can introduce
positive curvature on a common nullspace when a coefficient varies.
Compression before the majorant construction removes that problem.

For example, write J for the all-ones two-by-two matrix and let

    A=I+f(x)J,
    f(x)=(x-1/2)^2+1/16+x^3/64.

Here B has common kernel span(1,-1). The uncompressed directional
checker cannot certify the root at threshold 1 with its diagonal
uncertainty envelope. Compression to a single coordinate gives
4 f, for which the curvature root check succeeds. This is an
exact example, not a floating point singular-value comparison.
The improvement avoids testing irrelevant symmetry/null directions.

A negative principal minor in the compressed space implies failure
of the original PSD condition by congruence. Reports therefore label
the minor space and include the exact basis rows, so the determinant
can be reconstructed. Noncertified curvature penalties are never
reported as pointwise counterexamples.

## Reproduction and limitations

    python3 -B -m unittest discover -s research -p 'test_cell_matrix*.py' -v
    python3 -B research/cell_matrix_common_kernel.py input.json

The JSON shape and input caps from #508 remain; only schema changes
to navier_stokes.cell_matrix_common_kernel.v1. Compression is performed
internally using exact Fraction arithmetic, rather than re-parsing
generated coefficients. The original directional checker public
validation is unchanged. A finite cell budget can remain inconclusive.
This handles only exact common kernels of rational coefficient
matrices, not approximate kernels, spatially rotating kernels,
interval-coefficient uncertainty or unidentified upstream fields.
Actual data and the full proof chain remain open.
