# Rational error absorption for complex realified nodes

The previous mixed-tree reference required direct PSD comparisons to
the realified input and front. This extension permits explicit
nonnegative complex-coordinate input and front error matrices, as
in PassesComplexNodeEnclosure, with a sufficient rational pullback
test. It still does not map the unpublished upstream data.

Let E be the coordinate realification matrix, C,G symmetric
entrywise nonnegative error matrices, and t>=0. The two actual
comparison hypotheses are

    y^T(I - t Re(E* M E))y >= -t |Ey|^T C |Ey|,
    y^T(F - t Re(E* (S-diag_notP(r)) E))y <= t |Ey|^T G |Ey|.

The residual row budget must include both errors:

    w_i sum_j (|R_ij| + C_ij + G_ij)/w_j <= r_i.

Weighted Young's inequality then gives the same signed local lower
bound for I-F as the error-free case, with slack delta-r and the
weighted split negative columns. Both errors are charged; checking
the residual alone is insufficient.

## Rational pullback of the error form

To check the comparisons without square roots of real variables,
choose a nonnegative rational P with each row supported on its
owned real/imaginary coordinates. For distinct owned indices,
require sum P_ik^2<=1, so (P|y|)_i<=|(Ey)_i| by Cauchy-Schwarz.
If a nonpivot aliases its real and imaginary index, the bound is
instead P_ik^2<=2. A row with no indices is identically zero.
The default is weight 1 for one index and 7/10 each for two.

For the diagonal part of C, use the exact identity
|(Ey)_i|^2 = y_a^2+y_b^2, including repeated ownership if aliased.
For the off-diagonal part use P. With lower interval endpoints
t_lo,C_lo this gives a symmetric nonnegative real matrix B:

    |y|^T B |y| <= t |Ey|^T C |Ey|.

The full diagonal error is retained, not multiplied by the squared
allocation coefficient. For a real symmetric interval defect A,
either of these sufficient tests verifies y^T A y<=|y|^T B|y|:

1. diag(B_ii)-A is robust PSD (the off-diagonal nonnegative budget
   is not even needed).
2. A_ii upper <= B_ii and max|A_ij|<=B_ij for i!=j.

Apply to the input defect t Re(E* M E)-I and front defect
F-t Re(E*(S-diag_notP(r))E. Error comparisons use LOWER endpoints,
while combined row costs use UPPER endpoints. An uncertain error
therefore cannot silently supply more comparison allowance than its
guaranteed value. The checker returns conditional normalized local
receipts and the same weighted negative-column representation.

## Tests

python3 -B research/test_complex_node_error_absorption.py

Five tests include two nonzero diagonal errors saturating the combined
row budget, off-diagonal allocation with an indefinite comparison
defect, zero-error parity, alias ownership and rejection of insufficient,
negative or over-budget errors and invalid allocation witnesses.

This is a sufficient local reference test for both comparison
hypotheses, not an actual tree/PDE correspondence or Lean verification.
No worker dispatch or native build.
