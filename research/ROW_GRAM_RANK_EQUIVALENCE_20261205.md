# Exact coefficient-rank equivalence for Lean rowGram positivity

Classification: source-aligned conditional finite-dimensional equivalence,
normalized rational complex polynomial subset. No upstream certificate data.

## Source crosswalk

At upstream ad53419de079eb8f95f60313473374624a348546,
lean/CellLayerChallenge.lean defines CellBox.refR/refZ as nondegenerate
affine maps to [-1,1] under IsCellBox, and CellPoly.eval as a tensor
power polynomial in these reference coordinates. RowValues.testField
supplies three CellPoly components for each cell, label, and test index.

Assembly.testAt evaluates these polynomials. Assembly.rowGram has entries
zero between different rowLabel values, and within a label

    G_ij = integral_K r sum_(c=0)^2 conj(f_i,c(r,z)) f_j,c(r,z) dr dz.

Assembly.RowConditions requires label_tested, test_range,
rows_injective, rows_onto and gram_pos = PosDef(rowGram).
The following equivalence gives a way to decide the normalized
gram_pos condition without quadrature.

## Theorem

On any valid cell 0<=r1<r2, 0<=z1<z2, a finite set of three-component
complex polynomials is linearly independent over C iff its Gram matrix
with measure r dr dz is positive definite.

For a vector x, the quadratic form is the integral of
r |sum_i x_i f_i|^2. It is nonnegative. If the integral vanishes,
continuity and positivity of r on the open interior force the
vector-valued polynomial sum to vanish there. The affine reference
map is invertible, so its monomial coefficients all vanish by polynomial
identity. Conversely coefficient vanishing makes the integral zero.
Thus the Gram nullspace equals the nullspace of the coefficient matrix
M whose rows are (component, radial exponent, axial exponent) and whose
columns are test indices. The argument also covers an axis cell r1=0:
the weight is positive on its interior. If row labels form blocks and
the declared row mapping is a bijection onto all tests in each label,
the full Gram is positive definite iff each block coefficient matrix has
full column rank. Identical tests in different labels do not cause
dependence because rowGram has zero cross-label entries.

For rational complex coefficients M=A+iB, the real block matrix
[[A,-B],[B,A]] represents M on real and imaginary parts. Full complex
column rank n is equivalent to real rank 2n. Exact rational row
reduction decides this and supplies a nonzero null witness otherwise.
The checker recomputes the null-vector equality and embeds the
witness into the supplied full row order. This avoids numerical Gram
conditioning, interval integration, and approximate eigenvalues.

## Independent exact integral formula for rational cells

When actual Gram entries are also needed, put a=(r1+r2)/2,
b=(r2-r1)/2, d=(z2-z1)/2. For reference coordinates X,Y in [-1,1],
r=a+bX and dr dz=b d dX dY. Define M_k=0 for odd k, 2/(k+1) for even k.
Then the exact integral of r X^u Y^v is

    b d (a M_u + b M_(u+1)) M_v.

Multiply complex-conjugated coefficient pairs and sum these rational
moments. This formula is not needed for the rank decision; the tests
include an independent simple Gram minor.

## Reproduction and limitations

    python3 -B -m unittest discover -s research -p test_row_gram_rank.py -v
    python3 -B research/row_gram_rank.py input.json

Input schema navier_stokes.row_gram_rank.v1:
cell [r1,r2,z1,z2] canonical rationals; tested_labels array of distinct
integer pairs; blocks one per declared label, with label, test_count,
tests (array of exactly three component polynomials per test);
each polynomial is an array of [radial exponent,axial exponent,re,im]
with canonical rational strings; [] is zero. rows is an array of
[label integer 1,label integer 2,test index], in original order.
The checker validates the normalized cell and exact injective/onto
coverage before doing any rank check. It requires a nonempty declared
row set and bounds labels to 32, tests per label to 12, total rows to 24,
degree to 6, total terms to 512 and input to 64 KiB.

CERTIFIED proves positive definiteness of the normalized rowGram;
DEPENDENT provides a complex rational null vector in full row order.
Malformed or over-budget input is rejected. The externally supplied
tested-label set, row counts and all CellPoly coefficients must be
mapped to the actual Lean D and B records independently; the actual
upstream certificate is absent. Other RowConditions, band/row weight
inequalities, field provenance and full CellSystemCondition are not
discharged by this equivalence.
