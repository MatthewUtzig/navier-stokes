# Exact derivative and angular component-form blocks in monic coordinates

This extends CELL_RATIONAL_LOW_SLOT_20261205.md. The formal componentForm
splits into a scalar derivative form (radial/height projection, inner
and outer forms) and an angular form evaluated on angularArray(k,C).
For a single scalar component let the abstract coordinates be the low
tensor coefficients and four sets of face row values, in order:
low (j,l), then each face e=0,1,2,3 with l=0..side_degree.
Scale low coordinates by sqrt(h_j*k_l); scale radial-face row values
by sqrt(k_l) and height-face row values by sqrt(h_l). These are positive
squared norms of monic polynomials. Every scaled lowPairRow, radialMoment,
heightMoment and projected derivative entry is now rational.

All testSupForm blocks become R^T G^-1 R using monomial test rows R
and exact rational Gram G. Nonempty test Grams are positive definite:
the monomials are linearly independent on a nondegenerate rectangle
and their weights are positive in the interior. An empty test set
contributes zero. The radial/height inner terms are omitted on axis,
as in the formal definition.

For the angular off-axis Gram, the apparently rational-function
weight (r2-r)/(r*r2) cancels one power of r from each angularTest:
the resulting polynomial weight is r*(1-r/r2). The lowPairRow
integrand similarly reduces to (1-r/r2)*monomial. The diagonal
low-coefficient contribution is h_j*k_l/r2. For angularAxisForm,
the Gram weight is r^3 and the row test is r*monomial. Thus no logs,
irrational roots or numerical quadrature are required.

The checker reconstructs both scalar real symmetric blocks exactly,
including all zero entries, and reports the squared coordinate scales.
These abstract face rows are not yet reconstructed from the actual
CellLayout datum, segment, corner and turn maps. To assemble energyForm,
one must pull back the derivative block by the component C and the
angular block by angularArray(k,C), then combine the strain/curl
weights and subtract the consistently scaled topForm. No claim is
made about actual source correspondence or global certificate validity.

Schema navier_stokes.cell_rational_component_energy.v1:
cell [r1,r2,z1,z2], degree 1..2, side_degree 0..2,
derivative_form and angular_form each a sparse nonzero upper triangle
[i,j,re,im] (canonical rational strings, imaginary parts must be zero
to match the reconstructed real forms). Dimension at most 21.
Run python3 research/cell_rational_component_energy.py certificate.json.

Independent regression checks include analytic entries on axis and
off-axis, exact inverse and reference weight, manufactured null vectors,
and missing-entry rejection. The initial test expectations for one
cross term and off-axis manufactured vector were corrected by direct
integration of the formal row weights; the reconstruction was unchanged.
