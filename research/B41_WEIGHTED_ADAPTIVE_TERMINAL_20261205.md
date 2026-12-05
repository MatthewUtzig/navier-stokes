# Weighted adaptive B.41 cover to signed-tree terminal metric (2026-12-05)

Conditional proof-audit integration of PRs #595 and #606 with weighted
real/complex signed-tree receipts. Inspected base:
18da426f2a642ef0b0a762b8b4f4f7cefd252856.
No authentic Appendix B data, Lean theorem, state correspondence or
PDE blow-up is established.

Let H >= D - Y diag(w) Y^T, with D positive diagonal and each w_j in
a nonnegative interval [ell_j,u_j]. Freeze the weights at their
upper endpoints, a valid Loewner lower bound even with correlations.
All entries and weights are validated before dropping zero weights.

On a rational Y box write y_j=c_j+e_j, |e_ij|<=r_ij, s_j=sum_i r_ij.
Multiply each column inequality in PR #595 by u_j. Then

    tau D - Y diag(w) Y^T >= diag(alpha) - C W C^T,

where alpha_i=tau*d_i-sum_j u_j r_ij f_j,
f_j=1+s_j if c_j!=0 and s_j otherwise, and C contains the nonzero
centers with u_j>0, W_jj=u_j(1+s_j). No square roots are required.
Use the singular-diagonal low-rank inertia theorem of PR #606
when appropriate. Alternatively use the weighted entrywise Gram
midpoint-minus-row-radius lower bound. Each accepted leaf has a
strict positive index of at least n-b. Complete binary cover replay
certifies the union, permitting the positive subspace to vary.

On the compact initial box, with the upper weights fixed, both lower
matrices converge uniformly to the true shifted upper-weight form
as entry radii shrink. Thus the unbounded deterministic bisection
search terminates if the kth largest eigenvalue of that form has a
strict uniform positive gap. This is not a termination guarantee
for the bounded reference. Freezing weights can be conservative.

## Terminal composition

The older direct interval Gram tests remain the first choice.
If they fail, the new exact cover search and complete replay are used.
On success only the proved bad-index upper bound b is asserted,
and the existing basis-free quotient metric applies unchanged on the
retained coordinates. The cover receipt is propagated by both the
real interval and mixed real/complex tree assemblers. Their local
checks, gauge-independence checks and state hypotheses are unchanged.
For inputs outside the smaller adaptive row cap, retain the older
result without invoking the fallback. A rejected cover is inconclusive.

## Synthetic separation and checked local assembly

For D=I, tau=1/2, b=1, Y=[[s,1],[1,1]], s in [1/2,3/2],
the direct interval Schur and coefficient tests are inconclusive.
The adaptive cover verifies the strict positive index, including
the weighted case w1 in [1,2], w2 in [1/4,1/2].
For the unweighted real/mixed tree fixture take one pivot node,
zero root front and base, delta=(5/2,3/2), radius=(3/2,1/2),
input and single leaf [[1/4,-2],[-2,-1/2]], and columns of Y.
The exact local row residual upper costs are (3/2,1/2), so
slack D=I is verified. The checked conditional terminal metric
with L=0 is [1/2]. This verifies the normalized local-to-global
diagnostic, not IsState for a PDE trajectory.

## Reproduction

    python3 -B research/test_b41_weighted_adaptive_cover.py
    python3 -B research/test_real_interval_signed_tree.py
    python3 -B research/test_mixed_interval_signed_tree.py
    python3 -B research/test_b41_weighted_gram_inertia.py
    python3 -B research/test_b41_basis_free_terminal_metric.py

The adaptive reference inherits the earlier dimension, bit, node
and depth caps; it performs no network, fleet dispatch, native build
or numerical PDE simulation. The synthetic regression samples are
not the proof of interior validity.

X48 validation (2026-12-05): 31 tests across the five listed suites
passed. The new suite checked 3,056 exact PSD comparisons and a
three-node weighted strict separation, plus both checked tree
assembly paths. Synthetic evidence only.
