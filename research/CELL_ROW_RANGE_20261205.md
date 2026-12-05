# Real row range normalization for the elimination residual

The previous exact residual checker used a declared complex linear kernel.
The actual Lean predicate `Assembly.InRowRange` in
`lean/CellLayerChallenge.lean` is a **real-linear** range. In particular,
its slaved parameters are real, gauge and head parameters are complex,
unused and port coordinates are unrestricted, and kappa/zeta coordinates
must be real. Complexifying the entire range can unnecessarily destroy
a valid coercivity inequality.

## Exact normalization

Partition the finite ambient coordinates into accounted cell data,
unused cell data, ports, kappa and zeta. Restrict each slaved row-value
coefficient column, each gauge direction and each resolved-label head
direction to the accounted coordinates; set all other coordinates to zero.
The exact real generator list consists of:

1. one column for each slaved parameter;
2. two columns v and i*v for each gauge direction and each head direction;
3. e_j and i*e_j for every unused or port coordinate;
4. e_j for every kappa or zeta coordinate.

The real span equals the declared InRowRange set: each parameter in
the formal existential can be expanded in these generators, and every
real generator combination defines such parameters, with the unconstrained
coordinates freely chosen. This uses the declared finite coordinate and
resolved-label inventory; it does not infer that inventory from Lean.

Compute independent generator columns by exact rational row elimination
of the 2n-by-generator-count realification. If C is the selected complex
column matrix, every x in the range has x=C y with y REAL. For Hermitian
residual matrix H after restricting the field maps and computing the
exact band/row integrals, y* H y = y^T Re(H) y. Thus exact real PSD of
Re(H), not complex PSD of H, is necessary and sufficient for the
normalized residual inequality on the range. The zero-slack polynomial
identity is checked columnwise on the same generators. Negative witnesses
are lifted using real coefficients in the chosen independent generators.

For example [[1,2i],[-2i,1]] is indefinite on C^2 but its quadratic form
on R^2 is x_1^2+x_2^2. The regression test certifies the real range and
rejects the overly strong complex-space condition.

## Input and status

`python3 research/cell_row_range.py certificate.json`

Schema `navier_stokes.cell_row_range.v1`:
- elimination: a complete prior `cell_elimination_residual.v1` object
  with constraints=[];
- coordinates: one of accounted, unused, port, kappa, zeta per ambient
  coordinate; kappa and zeta counts must agree;
- slaved_count: number of declared real slaved variables, at most 16;
- row_coefficients: complex matrix, rows in accounted-coordinate order,
  columns in slaved-variable order, exact [re,im] rational entries;
- gauge_dirs: at most 16 complex vectors over accounted coordinates;
- head_dirs: one object {label,entries} for each declared resolved label,
  with entries over accounted coordinates.

The wrapper explicitly constructs the real range. It leaves
source_subspace_verified, upstream_mapping_verified and
full_certificate_verified false. In particular the supplied partition,
rowValue coefficients, gauge/head directions and underlying cell
inventory still need independent correspondence proofs.

The new real-coordinate branch is internal to the residual evaluator;
the existing complex-kernel input contract and tests remain unchanged.
A zero-dimensional declared real range is marked vacuous.
All computations are bounded rational reference operations, not a
new proof of the final Navier-Stokes assertion.

## Remaining formal boundary

The challenge file and CellLayerTheorems intentionally contain sorry
placeholders, as explained by lean/README.md. The actual solution
route in lean/Solution.lean invokes the composed space theorem in
Breakdown/CellReduction/CellLayerBreakdownClosed.lean and the torus
and combined theorems in Breakdown/CertTorus/CertificateCorollary.lean.
The existence of those proof bodies is not a fresh successful Lean
build or axiom audit. The numerical certificate data, correspondence
proofs, and clean validation of the Solution route remain separate
requirements. The intentional challenge placeholders are not by
themselves unresolved proof obligations of Solution.
