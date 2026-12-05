# Exact cell Gram integral reconstruction

This is a normalized rational reference checker for the **local matrix gates**
of `Assembly.RowConditions` and `Assembly.EliminationConditions` in
`lean/CellLayerChallenge.lean` (the `rowGram`, `rowBaseWeight`,
`leakGram`, `tailGramPart`, `turnedVec` and `bandGram` definitions).
It does not claim to parse the actual candidate certificate or to formalize the
whole conditions.

## Exact integration and gate proof

For a cell [r0,r1] x [z0,z1], write r=a+bX, z=c+dY with reference
coordinates X,Y in [-1,1], b,d>0. Let I(k)=0 for odd k and 2/(k+1) for
even k. Then the exact integral of X^i Y^j times r dr dz is
`bd (a I(i)+b I(i+1)) I(j)`; the unweighted integral is
`bd I(i) I(j)`. The formal lineWeight is the first weight on axis
cells (r0=0), the second elsewhere. For complex polynomials f,g,
sum over monomial pairs using conjugate(f_coeff)*g_coeff and the appropriate
moment. This reconstructs Hermitian upper triangles exactly. No quadrature,
floating point, externally asserted Gram entries or tolerance is used.

The turn matrix has leading block [[in,-1],[1,in]] and last entry in.
For integer n not in {-1,0,1}, its conjugate inverse leading block is
[[-in,1],[-1,-in]]/(1-n^2), and its last entry is i/n.
For channel j with j mod 3 = 1, add (a+bX) times the corresponding
column contraction against the three velocity polynomials. Otherwise
leave the gradient channel unchanged. The normalized checker computes
this operation directly from all 12 raw rowBand channels with
n = azimuth_order * label.first. It requires positivity of the nine
gradient weights and nonnegativity of the three velocity weights.

Within declared row order, reconstruct:

* G: the radial three-component rowGram, zero across different labels;
* W_min: G divided by each block's test and leak weights, plus
  the sum of all 9-channel strain and 3-channel velocity tail Grams
  divided by their respective positive costs, with the formal lineWeight;
* H: the sum of all radial turned-band Grams divided channelwise by
  their positive gradient weights.

The prior exact coefficient-rank equivalence gives G positive definite.
The two checked exact Schur gates are W-W_min >= 0 and
F-W-H/(1-slack) >= 0 in the Hermitian PSD order, with 0<=slack<1.
Every tail Gram is PSD, and the positive test/leak block scalings of G
are positive definite. Thus W_min and W are positive definite too.
This establishes the normalized local versions of gram_pos,
weight_dominates, row_weight_pos and row_full_dominates. A failed
matrix gate returns an exact negative quadratic witness; rank failure
returns a complex null vector.

## Interface and limitations

Run `python3 research/cell_gram_integrals.py certificate.json`, and
`python3 -m unittest discover -s research -p test_cell_gram_integrals.py`.

Schema: `navier_stokes.cell_gram_integrals.v1`. Keys:

- row_gram: the existing `navier_stokes.row_gram_rank.v1` object
  (including cell, tested label list, tests and row bijection).
- azimuth_order: positive bounded integer.
- row_weights: one object per tested label, with label, test_weight,
  leak_weight (positive canonical rational strings).
- resolved: objects with label, strain_cost, vel_cost, fields.
- band: objects with label, weights (12 rational strings), fields.
- Each fields array has one row per declared row order, with exactly 12
  polynomial lists; a polynomial is sparse [i,j,re,im] terms in reference
  coordinates, with omission meaning exact zero. Explicit [] is zero.
- row_weight and row_full: complete upper triangles [i,j,re,im].
- band_slack: rational in [0,1).

All labels are supplied declarations, not independently established mesh
membership. The checker verifies tested subset, resolved/band disjointness,
negation closure and axis-resolved restriction on that local declared cell.
It additionally requires test weights positive (which must be established
from source data). It checks only these four matrix gates, not the full
RowConditions/EliminationConditions, mesh coverage, kappa bounds, residual
inequality, slack-zero identity, nor the actual upstream candidate.
The input is limited to 64 KiB, dimensions 1..12, bounded sparse degree
and coefficients, at most 16 labels in each resolved/band group, 1024 raw
coefficients and 60000 polynomial term-pair products. Output deliberately
sets upstream_mapping_verified and full_certificate_verified false.
There is no certificate authenticity, dispatch, or proof promotion.
