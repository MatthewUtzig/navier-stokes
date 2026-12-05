# B.41 anisotropic terminal metric from overlapping local covers

Date: 2026-12-05. Conditional composition of PR #651 with the
basis-free state-terminal metric theorem. This does not establish
the actual Appendix B data, gauge independence, IsState, or PDE blow-up.

## Retain the diagonal load metric

The grouped-index theorem supplies a realization-dependent subspace T
defined by the local restrictions. Its codimension is bounded by the
structural maximum matching of the local constraint supports. For
every x in T,

    x^T H x >= sum_i (1-load_i) d_i x_i^2,

where H>=D-YY^T and load_i is the sum of the positive local thresholds
over groups supported on row i.

Instead of replacing this diagonal by min_i(1-load_i)D, choose a fixed
set E of coordinate exclusions. Intersect T with x_i=0 for i in E.
The matching graph receives one additional singleton-supported
constraint slot for each excluded coordinate. This can cost less
than |E| additional rank if local constraints share those supports.
Call the resulting subspace T_E and the augmented matching bound M.

Let U be the complement of E and w_i=(1-load_i)d_i for i in U.
If every w_i>0 and M<=b, T_E has dimension >=n-b and

    x^T H x >= sum_(i in U) w_i x_i^2     (x in T_E).

In particular H is strictly positive on T_E except at zero. No
positivity assumption on excluded row loads is needed. The excluded
coordinates are zero on T_E, not deleted from the physical state
problem. These conditions are uniform over the original coefficient
box. The local bases and T_E may vary with realization.

## Exact state-terminal composition

Let J be the exact a-by-n state map, a=n-b>0, e.g. J=[I,-L]
after independently justified gauge reduction and coordinate ordering.
Assume H is nonpositive on ker J and Q(z)>=x^T H x for all
admissible x with Jx=z. For the original terminal argument these
hypotheses come from the base state and IsState. They are not
verified by the present checker.

Since H>0 on nonzero vectors of T_E, J restricted to T_E is
injective. Its domain has dimension at least a and codomain
dimension a, hence this restriction is an isomorphism. In
particular J_U is surjective: its column space contains J(T_E).

Write W=diag(w_i) on U and

    G=J_U W^(-1) J_U^T,
    C=G^(-1).

G is SPD. For any z, take the unique x in T_E with Jx=z.
Among all x_U with J_U x_U=z the exact weighted minimum is

    min x_U^T W x_U = z^T C z,

attained at x*=W^(-1)J_U^T C z. Indeed J_U x*=z and any
difference with x* is W-orthogonal to x*. It follows that

    Q(z) >= z^T C z.

This is a non-strict terminal bound with an SPD metric; it implies
strict positivity for z!=0. It does not require a common positive
basis or a numerical eigenvector. It also permits stronger weighted
metrics than the scalar worst-row bound. Excluding coordinates
can help but costs the augmented matching rank; arbitrary exclusion
is not justified by a gauge label.

## Separation examples

1. For the connected chain of PR #651, the loads are
   (2/5,4/5,4/5,2/5), D=I and J=I. The exact terminal metric is
   diag(3/5,1/5,1/5,3/5), versus (1/5)I from the scalar bound.

2. Use four rows and three columns. Every column has row 0
   coefficient in [59/100,61/100] and one distinct leaf row in
   [9/100,11/100]. All other entries are zero. Each local cover
   certifies tau=2/5 and b_g=0. Row 0 has load 6/5, so the global
   scalar criterion fails. Exclude row 0 at matching cost one.
   For J=[0,I_3], the terminal metric is (3/5)I_3. The synthetic
   H=I-YY^T is negative on the free row since
   1-3*(59/100)^2<0. Define Q(z) as the supremum of x^T H x over
   the free coordinate with Jx=z; it is finite. The Schur
   complement at every one of the 64 vertices exceeds or equals
   the claimed metric. The theorem, not these vertices, proves
   the interval-wide result.

3. A rank-only group supported on row 0 and an exclusion of
   row 0 have two constraint slots but matching rank one. The
   checker reuses the support information instead of charging
   both constraints as independent.

## Implementation and tests

The grouped-index checker exposes a replayed row-load/constraint
receipt without asserting a global margin. Its existing public
verify_grouped_index API is retained. The new checker verifies
the augmented matching bound, all retained weights, and exact
rational SPD inversion of G, including inverse residuals. It
returns None on inconclusive verification, including singular J_U.
It accepts generic rational J but cannot verify its correspondence
with the actual state map or the external assumptions above.
The existing dimension, bit and aggregate cover limits apply.

    python3 -B research/test_b41_support_grouped_index.py
    python3 -B research/test_b41_grouped_terminal_metric.py

Seven new tests include exact scalar/anisotropic examples, 64
terminal Schur-complement vertex comparisons, matching reuse,
a free-graph quotient, malformed input, singular and nonpositive
weight rejection, and 100 independent rational weighted-minimum
checks. All seven existing grouped-index tests are retained.
No authentic numerical certificate, native build, Lean replay or
distributed worker execution is asserted.
