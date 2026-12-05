# Exact pressure heads, top blocks and elimination linkage

This normalized rational reference links the earlier InRowRange and
elimination checkers to explicit finite-coordinate formulas in
`lean/CellLayerChallenge.lean`: presUnitMoment, headUnit, topValue,
energyLeafForm, RowConditions/TailConditions and CellLayerEntryConditions.

## Head formula

For constant pressure, presMode is 1 for zero angular mode and 0 for
nonzero integer angular modes (the integral of exp(-in theta) over
a period). Its derivatives vanish. A radial strip of nonzero width
has constant factor edgeSign(c,o)/(c-o)=1/|c-o|; integration in the
normal coordinate cancels the width. Thus presUnitMoment is exactly
the one-dimensional integral of the test polynomial on [lo,hi].
For a height strip, the formula is the integral of r times the
test polynomial. Both are exact rational monomial antiderivatives.
The checker reconstructs one full head vector per declared resolved
label, zero outside its pressure data. It verifies the accounted
restrictions supplied to the prior real row range and checks the full
rowMap and cellForm annihilator conditions, including head_credit.

## Top and residual formulas

For a declared mode degree d>=1, radialEigen is d(d+2)(2/dr)^2
on axis cells and d(d+1)(2/dr)^2 otherwise; heightEigen is
d(d+1)(2/dz)^2. Construct the diagonal representing topValue on
the finite datum inventory: radial lowStrain coefficient (j,l)
contributes 1/radialEigen for d<=j+1; axial contributes
1/heightEigen for j+1<=d and d<=l+1. Other entries are zero.
For each supplied topBlock, exact equality of its real restricted
quadratic form with this diagonal is checked on the earlier computed
real row-range basis C, by Re(C* (topBlock-diagonal) C)=0.
The weighted sum of the blocks (vel_charge) must equal top exactly.

Assemble energyLeafForm from the supplied per-label blocks on cell
data coordinates, zero on ports and auxiliary variables and across
labels. This checks the exact identity left_residual =
cell_form - energyLeafForm rather than accepting an unrelated
residual matrix. It does NOT reconstruct the underlying energyForm
or lowSlotForm of each mode block.

Full gauge directions must match the prior accounted restrictions
and be zero off cell data. The checker verifies rowMap gauge
annihilation. For declared pressure coordinates, it checks zero
rows and columns of potentialKept, pairingKept, top, portForm and
all declared resolved topBlocks, and coefficientwise zero pressure
columns in the three supplied band fields. Global source coverage
outside declared band labels is not established.

## Input

`python3 research/cell_head_top_link.py certificate.json`.
Schema navier_stokes.cell_head_top_link.v1:

- row_range: prior complete cell_row_range.v1 object;
- datum_metadata: null for non-cell coordinates; for each cell
  coordinate {label,kind}. Kind other has no extra keys; low_strain
  has direction (0,1,2), j,l; pressure has integer mode and segment
  {radial,level,other,lo,hi,test} (rational monomial coefficients
  in the physical tangential coordinate, length 1..7).
- full_gauge_dirs: one full complex rational vector per gauge;
- credit_coords: distinct declared cell coordinate indices;
- cell_form, port_form: Hermitian upper triangles;
- energy_blocks: one {label,degree,matrix} per resolved label,
  matrix in that label's datum-coordinate order;
- top_blocks: one {label,vel_charge,matrix} per resolved label,
  ambient matrix.

The prior bounded normalized elimination and real-range checks are
also run. All external label/coordinate inventories, matrix-field
correspondence, source polynomial coverage and certificate provenance
remain unverified. This tool verifies only declared local formulas
and explicitly reports full_certificate_verified=false.

## Formal status clarification

Challenge files intentionally contain sorry statements. As documented
in lean/README.md, the actual solution definitions are in
lean/Solution.lean, which invokes
CellLayerBreakdownClosed.spaceBreakdown_of_cell_system_condition
(the theorem is in namespace Breakdown.CellLayerSystem) and the
torus and combined theorems of CertTorus/CertificateCorollary.lean.
The remaining formal audit is a clean build and transitive axiom
check of that solution route (including comparator statement matching),
not filling the intentional challenge placeholders. The upstream
numerical data and interval verification still need independent
reproduction.
