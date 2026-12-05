# Exact rational congruence of the low-slot matrix

The CellBases normalization in CellLayerChallenge.lean is not generally
rational, even with rational cell endpoints. Construct the unique monic
orthogonal polynomials p_j(r), q_l(z) by exact rational Gram-Schmidt
under the radial weight lineWeight (r on axis, 1 otherwise) and height
weight 1. Their positive squared norms are h_j, k_l. The positive-leading
orthonormal polynomials must be p_j/sqrt(h_j), q_l/sqrt(k_l), by uniqueness
of orthogonal polynomials. This identifies the normalized basis without
approximating irrational coefficients.

Let D be the positive diagonal with entries sqrt(h_j k_l), repeated
over the nine strain and three velocity channels. The full one-mode
low-slot block S satisfies

    (D S D)_{(c,j,l),(d,m,n)}
      = integral r p_j(r)p_m(r) q_l(z)q_n(z) A_cd(r,z) dr dz.

Here lineWeight*rHat=r, including on the axis (at r=0 the product is 0).
For a polynomial coefficient a r^u z^v, the integral factors into two
exact rational monomial-moment sums. Each rational complex entry can
therefore be reconstructed without any square roots. Positive diagonal
congruence preserves PSD and kernel dimension. A certificate testing
a normalized quadratic form must use consistently scaled coordinates
for *every* summand, not mix this matrix with unscaled forms.

The checker enumerates all 9(Q+1)^2+3Q^2 slots of a mode, in channel,
radial-degree, height-degree order, including the complete velocity
subinventory. Different Fourier modes have zero off-diagonal lowSlotForm
entries and identical diagonal blocks at a fixed label. Non-slot data
have zero rows/columns. This tool reconstructs one complete mode block
for a declared rational polynomial localMatrix, not the entire energyForm.

Input schema navier_stokes.cell_rational_low_slot.v1: cell [r1,r2,z1,z2],
degree 1..4, local_matrix sparse upper entries [i,j,terms], each term
[radial power,height power,re,im] in *physical* coordinates, and
scaled_form sparse nonzero upper entries [i,j,re,im] in slot order.
Omitted entries mean zero. Hermitian lower entries are implicit.
All rationals are canonical strings. Limits: 256 nonzero polynomial
terms, 273 slots, prior bounded JSON loader. The checker verifies the
entire claimed rationally scaled block, including missing/unexpected
entries, and reports exact monic coefficients and squared scales.

This is a source-aligned algebraic reduction; it does not establish
IsLeafValues.matrix_le, the actual upstream localMatrix or layouts, or
full certificate coverage. The earlier bounded rational cell-link
checkers do not yet implement the radical-aware coordinate scaling of
all energy and residual terms, so this result is intentionally standalone.
