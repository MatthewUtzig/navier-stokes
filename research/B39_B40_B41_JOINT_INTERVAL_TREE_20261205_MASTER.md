# Joint normalized interval B.39/B.40 to B.41 tree receipt

2026-12-05. Conditional normalized reference verifier. This integrates
the sufficient local weighted comparisons in B39_WEIGHTED_DIAGONAL_DOMINANCE.md
and B40_TREE_MATRIX_REFERENCE.md with the real signed-tree assembly and
selected-column quantitative slack of PRs #572/#581/#593/#620.
No authentic upstream certificate bytes, source-field mapping, PDE leaf
correspondence, formal proof replay or blow-up theorem are verified.

## Local inequality
For a node let N be the sum of its assigned leaves and child fronts,
H the approximate input, V its front, K its base, P its pivot set,
p pivot values, m radii, and Y+,Y- the positive and negative columns.
The checker independently reconstructs N and verifies the sufficient
B.39 weighted diagonal comparisons
  q_N >= q_H - |x|^T E |x|,
  q_K >= q_V + sum_(i not in P) m_i x_i^2 - |x|^T F |x|.
For interval symmetric A and nonnegative E, use lower A_ii+E_ii
and upper max(0,|A_ij|-E_ij) times w_j^+/w_i^-.
Then form the interval residual
  B=H-diag_P(p)-Y+Y+^T+Y-Y-^T-K
and check w_i^+ sum_j (|B_ij|^+ + E_ij^+ + F_ij^+)/w_j^- <= m_i^-.
By the symmetric weighted Young inequality the total error is
bounded by sum_i m_i x_i^2. Combining the two B.39 inequalities
with the residual identity therefore yields
  N >= V + diag_P(p-m) + Y+Y+^T-Y-Y-^T.
Check strictly positive pivot slack lower bounds with
s_i^+<=p_i^- - m_i^+; discard the positive Gram to obtain the
local sufficient lower form. All interval operations use exact
rational endpoints. Dependency overestimation may reject valid data.

## Global normalization
Verify one finite rooted tree, each nonroot front included once,
each supplied leaf/negative column ID assigned once, and inventory
equality to separately supplied expected IDs. The expected inventories
must still be proved complete by an upstream mapping. Preserve every
column occurrence, including zero imaginary parts: for complex z=a+ib
and real x, |x^T z|^2=(x^T a)^2+(x^T b)^2. Real and complex columns
therefore contribute one and two real columns, respectively.
Sum the local inequalities, canceling nonroot fronts, verify root PSD
by a signed midpoint-radius lower form and exact Schur PSD, and set
D_i=sum_(nodes with pivot i) s_i^- >0. The result is the normalized
interval receipt L>=D-YY^T, with L the sum of actual leaf forms.
Every variable must have positive pivot coverage.

If the realified column count meets the bad-dimension budget, use
the direct rank receipt. Otherwise use a selected-column witness and
automatic quantitative slack. This provides a positive-index lower
bound and D-metric margin even where the literal count fails.
The checker does not establish that the chosen bad dimension matches
the actual theorem, the state/free-graph or gauge assumptions, or
that the normalized leaf forms equal the actual PDE forms.
No upstream acceptance rule is changed.

Reproduce: python3 -B research/test_b39_b40_b41_interval_tree.py
Focused tests cover more columns than budget, multi-node cancellation,
complex multiplicity, interval row debt, independent exact global
vertex checks, local B.39/B.40 rejection, root/pivot/graph/inventory
failures, and inconclusive spectral tests. The full interval proof,
not vertex enumeration, establishes soundness. Reference work and
rational sizes are bounded. String tokens permit bounded integer,
fraction or ordinary decimal notation only; scientific exponents are
rejected before conversion. No worker dispatch, native build,
policy change or cross-instance artifact transfer.
