# Retaining positive B.39/B.40 gains in the B.41 full metric

2026-12-05. Conditional normalized interval reference improvement
to PR #634 and the selected-column/terminal metric sequence
#572/#581/#593/#620. No authentic upstream mapping or PDE theorem.

## Improved global lower form

The local inequalities of PR #634 give, before discarding positive
contributions, the sum-of-leaves inequality
  H_total >= D + V_root + sum_node Y_plus Y_plus^T - Y Y^T.
The nonroot fronts cancel. D is the diagonal sum of certified positive
pivot slacks. Y contains all realified negative columns.

For a symmetric interval matrix with midpoint C, entry radii R, and
fixed positive rational weights w, weighted Young proves the
uniform lower form A >= C-diag((R w)_i/w_i).
In particular, the already certified PSD root lower form can be kept.
For each node's positive Gram, obtain an interval enclosure of its
entries and the same signed lower form. Keep the latter only when
exact Schur PSD succeeds. Otherwise discard that entire Gram lower
form and use zero, which is valid because the actual Gram is PSD.
For complex columns, use the real and imaginary parts separately.
Every retained term is uniformly PSD and lies below its actual gain.

Consequently G = D + retained root and Gram lower forms is fixed,
rational, SPD, and
  H_total >= G - Y Y^T,       G >= D > 0.
The default diagonal checker remains available. A full-metric interval
certificate is sufficient but need not dominate the diagonal checker:
changing coordinates can enlarge independently enclosed intervals.

## Rational spectral reduction

Compute an exact LDL factorization G = L diag(d') L^T with unit lower
triangular L, positive pivots, and verify the exact residual. Verify
T L = I for T=L^-1. Then
  T H_total T^T >= diag(d') - (T Y)(T Y)^T.
Enclose T Y with signed linear interval sums. Apply the existing
selected-column signed automatic slack to the resulting box. If it
certifies margin mu>0 on a subspace S of dimension n-b, transfer back
by x=T^T z: x^T H_total x >= mu x^T G x for x in T^T S.
Invertibility preserves the dimension. The direct column-count case
gives mu=1 on ker Y^T without a coordinate transform.

With the separate exact gauge and state/free-graph hypotheses of
PR #593, the same affine minimization proof applies to general G:
  C_terminal = mu (J G^-1 J^T)^-1.
Surjectivity of J gives SPD. For any Jx=z, the minimizer is
  x_* = G^-1 J^T (J G^-1 J^T)^-1 z.
The cross term vanishes on ker J and the value is z^T C_terminal z/mu.
This is sharp given only the metric hypothesis. The metric checker
verifies inverse residuals and SPD with bounded exact rational
arithmetic. It does not verify the separate state or gauge hypotheses.

## Strict examples

D=I_3, Y=I_3, bad dimension b=1, and root front
  V_root = [[2,1,0],[1,2,0],[0,0,0]].
Take a single node with exact leaf H_total=V_root and equal positive
pivots. The diagonal residual is identically zero; selected-column
strict positivity fails. Keeping the root gives
  G = [[3,1,0],[1,3,0],[0,0,1]].
The nontrivial positive subspace is certified by the exact full-metric
algorithm, with fixed-majorant spectral margin 1/2. A separate
zero-root example retains the positive Gram diag(1,1,0) and certifies
mu=1/2 exactly where the diagonal certificate fails.

## Reproduction and scope

  python3 -B research/test_b41_full_metric.py
  python3 -B research/test_b39_b40_b41_interval_tree.py

The new tests cover both strict examples, rank, transformed intervals,
a weighted PSD lower form, safe omission of an uncertifiable Gram
lower form, diagonal compatibility, 40 exact affine minimizer checks,
and malformed input. Arithmetic and dimensions remain capped.
For retain_gains=True the margin refers to the returned full G
(not merely D); the terminal metric uses this same G.
The normalized reference is not the actual Appendix B mapping,
formal replay or Navier-Stokes blow-up. No admission policy, fleet
dispatch, native build or cross-instance artifact transfer is involved.
