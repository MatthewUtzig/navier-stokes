# Automatic quantitative B.41 slack from the signed residual Gram

2026-12-05. Conditional finite-dimensional result; follow-up to PRs
#572, #581, #593. No authentic Appendix B certificate, full Lean build,
or unforced PDE blow-up theorem verified.

Let g>=g0>0 be the actual/lower anchor Gram determinant and M be the
residual exterior Gram. The signed interval majorant B=C+diag(delta)
from PR #581 satisfies 0<=M<=B. Suppose the tau=1 matrix
S=g0 I-B is strictly positive definite. The exact rational inverse
has norm R=||S^-1||_infinity>0. Since S is symmetric positive definite,
lambda_max(S^-1)<=R and S>=eta I for eta=1/R>0.
Hence M<=B<= (g0-eta)I, and eta<=g0 because B>=0.
Dividing by g>=g0 yields M/g<= (1-eta/g0)I. On the complement
of the selected columns this gives the non-strict metric margin
mu=eta/g0>0. The basis-free terminal metric (PR #593) requires only
non-strict H>=mu D on the positive subspace, so this is sufficient.

## Rational refinement
For a fixed interval majorant the best scalar certified by this
argument is mu*=lambda_min(S)/g0 in (0,1]. The exact inverse norm
gives a strictly positive starting lower bound even if the true
margin is smaller than any prescribed fixed dyadic grid.
Bracket mu* between that lower bound and 1. For the midpoint t,
strict exact LDL on S-t*g0 I succeeds only if t<mu*. Otherwise t
is an upper bound. After k steps the bracket width is at most 2^-k.
The rank-only case supplies mu=1 directly. A failed tau=1 test is
inconclusive; neither this bracket nor its upper endpoint bounds
the best possible actual certificate/positive-subspace margin.

Compose the lower bracket endpoint with
mu*(J D^-1 J^T)^-1 under the independently established state/gauge
hypotheses. This eliminates the hand-selected positive tau slack
from the previous composition. The positive subspace can vary
with Y; all interval and state hypotheses remain necessary.

Strict signed example from PR #581: S has diagonal 1/2 and off-diagonal
1/4. Its smallest eigenvalue is 1/4, while the inverse row norm gives
initial mu=1/5. Twelve exact steps narrow the bracket to width
<=1/4096, retaining a positive margin. For scalar residual
1-2^-40 the initial exact mu=2*2^-40-2^-80 is positive, even though
a grid with 24 dyadic steps starting at zero could miss it.

The existing signed checker is refactored to expose its exact margin
matrix; its public certify_signed API and all seven tests are retained.
The new checker uses bounded exact rational inversion with residual
identity, a maximum of 24 refinement steps, and seven focused tests
including independent exact principal-minor checks of interval
vertices. The proof, not vertex enumeration, establishes soundness.
Reproduce:
  python3 -B research/check_b41_selected_column_gram.py
  python3 -B research/check_b41_selected_column_signed_ldl.py
  python3 -B research/check_b41_basis_free_terminal_metric.py
  python3 -B research/check_b41_automatic_terminal_slack.py
No fleet dispatch, native build, live policy change or bulk transfer.
