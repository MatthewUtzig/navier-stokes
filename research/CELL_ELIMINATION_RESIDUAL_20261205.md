# Exact normalized cell elimination residual

The Lean source `lean/CellLayerChallenge.lean` defines
`Assembly.bandEliminated`, `Assembly.rowsEliminated`,
`Assembly.EliminationConditions.residual_value_le` and `slack_zero`.
This reference checker follows their algebra on rational polynomial
fields with an independently supplied **declared** complex linear kernel.
It builds on the exact cell Gram reconstruction, without claiming that
the upstream admissible subspace or fields have been supplied.

## Elimination identity

Let x = C y, where the columns of C are the exact basis of ker(E)
computed by rational complex row reduction. For each band and gradient
channel, let g be the linear polynomial map given by bandMap C, let t
be the turned sum of potentialSource C and pairingSource C, let w>0
be the band weight, and let s be bandSlack. Let J(f,g) denote the
radially weighted integrated complex polynomial pairing matrix.
The Hermitian band contribution for s>0 is exactly

    w J(g,g) - J(g,t) - J(t,g) - J(t-wg,t-wg)/(w s).

For s=0, the checker requires every polynomial coefficient of
t-wg to vanish in every basis column and channel. This proves the
identity on the declared kernel, everywhere the polynomials represent
the formal functions (globally for the actual all-p slack_zero field).
The last term is then zero, consistent with Lean's division-by-zero
convention, and the remaining band term is -w J(g,g).

Let V be the turned rowBand fields. The row map after the band
contraction is Q = rowMap C - sum J(V,g). The normalized local Gram
checker proves rowWeight positive definite and rowFull dominates it
plus a PSD band load, so rowFull is positive definite. Its exact
complex rational inverse is checked on both sides. Then

    rowsEliminated(C y) = y* Q* rowFull^-1 Q y.

Writing L for the declared matrix cellForm-energyLeafForm,
the entire inequality follows from positive semidefiniteness of

    C*(potentialKept+pairingKept-top-L) C
      + sum band contributions + Q* rowFull^-1 Q.

All integral terms are reconstructed by exact affine tensor moments;
no quadrature or externally asserted Gram matrices are accepted.
A negative Schur witness is lifted to the ambient coordinates and its
membership in ker(E) is checked exactly. A zero-dimensional kernel
is explicitly marked vacuous; it does not establish any upstream
subspace coverage.

## Input

Run `python3 research/cell_elimination_residual.py certificate.json`.
Run focused tests with `python3 -m unittest discover -s research -p
test_cell_elimination_residual.py` (single shell line).

Schema `navier_stokes.cell_elimination_residual.v1`:

- local_gram: a complete `navier_stokes.cell_gram_integrals.v1` object;
- dimension: ambient complex dimension 1..12;
- constraints: up to 24 rows of the complex matrix E (each entry
  [re,im] canonical rational strings); [] means the whole space;
- left_residual, potential_kept, pairing_kept, top: complete Hermitian
  upper triangles [i,j,re,im] of dimension;
- row_map: complex matrix with one row per local_gram row and dimension
  columns;
- band_fields: exactly one entry for each declared local_gram band
  label, with label, potential_source, pairing_source, band_map.
  Each field contains dimension columns of 12 sparse polynomial
  components in the same reference coordinates as local_gram.

The checker limits normalized input to 64 KiB, 1024 source monomials
and 60000 integral term-pair products beyond the local_gram cap.
It requires exact Hermitian input matrices, a sufficient restriction
of the real-part formal quadratic forms.

## Scope

CERTIFIED is only a statement about the declared normalized data and
kernel. The actual upstream field correspondence, admissible predicate
S being contained in this kernel, all-p polynomial identity where
required, actual mesh/label coverage, complete CellCalculus conditions
and final theorem remain unverified. In particular, the supplied
left_residual must be independently reconstructed from the real
CellCalculusEntry. A result is not a complete blow-up certificate.
