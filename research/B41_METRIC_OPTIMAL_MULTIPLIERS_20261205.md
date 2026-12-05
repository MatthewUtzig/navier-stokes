# B.41 metric-optimal lifted Schur multipliers (2026-12-05)

Conditional continuation of PR #518 (B41_LIFTED_SCHUR_MULTIPLIER_20261205.md).
The goal is automatic discovery of rational multiplier witnesses, not
an assertion of a concrete Appendix B certificate or PDE blow-up.

## Columnwise optimal trace cost

Use the notation of #518. Let X be any rational symmetric positive
definite k-by-k matrix. Write v_i=K_i and b_j=B_j as row vectors and set

    ell_i = sqrt(v_i X v_i^T),
    beta_j = sqrt(b_j X b_j^T),
    s_j = sum_i r_ij ell_i.

For admissible a_ij and w_j>0, the trace penalty is

    tr(X(T+B^T W^(-1) B))
      = sum_j [sum_(i:r_ij>0) a_ij ell_i^2 + beta_j^2/w_j].

Its infimum over all admissible positive real multipliers is exactly

    sum_j (beta_j+s_j)^2.                           (1)

Proof: put q_ij=r_ij^2/a_ij on positive-radius entries. The admissible
weights q_ij and w_j satisfy sum_i q_ij+w_j=1. Weighted Cauchy gives

    sum_i (r_ij ell_i)^2/q_ij + beta_j^2/w_j
       >= (s_j+beta_j)^2.

If all the relevant norms are positive, equality holds by taking
q_ij=r_ij ell_i/(s_j+beta_j), w_j=beta_j/(s_j+beta_j).
With zero norms, replace each norm by a strictly positive upper
approximation tending to it. The resulting costs tend to the same
lower bound. When a column has no uncertainties, w_j=1, and the
column cost equals beta_j^2 without a multiplier. Thus (1) includes
zero rows and centers, and is an infimum even when attainment fails.

## Explicit rational construction and certification

Let L_i>ell_i and B_j^+>beta_j be strictly positive rational upper
bounds. Set h_j=B_j^+ + sum_i r_ij L_i and

    a_ij = r_ij h_j/L_i if r_ij>0, else 0.
    w_j = B_j^+/h_j > 0.

Then the exact trace penalty is at most sum_j h_j^2. This follows
termwise since a_ij ell_i^2 <= r_ij h_j L_i and
beta_j^2/w_j <= B_j^+ h_j. Strict dyadic upper bounds can be computed
using integer square roots, without binary floating point. Their
errors go to zero as the precision increases.

In particular, if G-eta I is SPD, choose X=(G-eta I)^(-1). Whenever

    sum_j (beta_j+s_j)^2 < 1,                        (2)

sufficiently fine rational bounds give sum_j h_j^2<1. Since P=
T+B^T W^(-1)B is PSD, the largest eigenvalue of
(G-eta I)^(-1/2) P (G-eta I)^(-1/2) is at most its trace, so
G-eta I-P is SPD. The #518 witness therefore exists, and the
construction finds it at sufficiently high precision. This is a
sufficient condition for the full matrix margin, not a necessary
condition. A chosen metric or finite precision can fail even if
another witness succeeds. The reference checker still checks the
actual SPD residual rather than accepting solely on this estimate.

The trace optimum is valid for any SPD metric X; metric choice may
be explored heuristically without altering the exact acceptance
predicate. In dimension k=1 condition (2) is also the exact fixed
scalar robust-margin condition because independent column maxima
are simultaneously attainable. This observation is only a check
on (1), not a claim to supersede independent scalar-sector work.

## Regression and limits

    python3 -B research/test_b41_metric_multipliers.py

Uses the unchanged exact checker of #518. The automatic routine uses
one fixed dyadic precision per call (1 to 64 bits), exact rational
Gauss-Jordan inversion, and bounded matrix dimensions. It does not
search over metrics, dispatch jobs, parse the actual certificate,
or claim a formal proof of B.41. Rational bit complexity remains
unbounded for arbitrarily large supplied integer numerators.
