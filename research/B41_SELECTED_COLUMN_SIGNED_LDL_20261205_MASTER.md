# B.41 signed midpoint-radius residual-Gram LDL (2026-12-05)

Evidence: conditional finite-dimensional interval theorem and synthetic
reference checks. Follow-up to PR #572. No authentic Appendix B
certificate, formal theorem replay, or PDE blow-up proof verified.

Use the selected-column exterior Gram M and lower anchor bound g0>0
from B41_SELECTED_COLUMN_EXTERIOR_GRAM_20261205_MASTER.md. Let a symmetric
entrywise interval enclosure [L,U] be given for M. Set C=(L+U)/2 and
R=(U-L)/2 entrywise. With rational weights w_i>0, put
delta_i=sum_j R_ij w_j/w_i.

For any real x, write E=M-C. Then
x^T E x <= sum_ij R_ij |x_i x_j| <= sum_i delta_i x_i^2.
The second inequality applies 2ab <= a^2+b^2 in the form
2|x_i x_j| <= (w_j/w_i)x_i^2 + (w_i/w_j)x_j^2, and uses R symmetric.
Consequently M <= C+diag(delta) in Loewner order, without losing the
signs of the off-diagonal midpoint entries C_ij.

If S=tau*g0*I-C-diag(delta) is positive definite, then M<tau*g*I
and PR #572 proves the strict (n-b)-dimensional D-metric margin.
Check S>0 by exact rational symmetric LDL/Schur pivots, rejecting
zero or negative pivots and any arithmetic bit-cap exceedance.
The minimum pivot is diagnostic only, not an eigenvalue lower bound.

## Dominance over weighted Gershgorin with the same weights
For every off-diagonal interval, max(|L_ij|,|U_ij|)=|C_ij|+R_ij.
If the prior weighted Gershgorin test succeeds, then
S_ii > sum_(j!=i) |S_ij| w_j/w_i. Congruence by diag(w) gives
a symmetric strictly diagonally dominant matrix with positive
diagonal, hence S is positive definite. Thus the exact mathematical
criterion never loses an acceptance from the old weighted criterion;
the bounded implementation can still decline due to its work/bit caps.

Strict example: D=I_4, anchor e0 and residual columns
(0,1/2,-1/2,0), (0,0,1/2,-1/2), (0,-1/2,0,1/2).
Then g=1, M has diagonal 1/2 and every off-diagonal -1/4.
Its eigenvalues are 3/4,3/4,0. At tau=1 the absolute row test gives
1, so it fails strictly even with arbitrary positive weights:
the nonnegative absolute-value matrix has Perron eigenvalue 1.
The signed exact LDL test passes with minimum pivot 1/3.
Narrow interval perturbations are also checked in the regression.

The existing checker is refactored to expose its exact Gram enclosure;
its public certify API and eight focused tests are retained. The new
checker tests signed cancellation, interval perturbation, strict
boundary, rank, metric, malformed inputs, old-test dominance, and
independent exact PSD principal-minor regressions on interval vertices.
The interval theorem, not the vertices, proves soundness.
The subspace remains dependent on actual Y; no shared-basis terminal
receipt or actual B.39/B.40 mapping is supplied.

Reproduce:
  python3 -B research/check_b41_selected_column_gram.py
  python3 -B research/check_b41_selected_column_signed_ldl.py
No fleet admission, native build, worker transfer, or policy change.
