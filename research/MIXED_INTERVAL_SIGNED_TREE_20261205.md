# Mixed real/complex interval signed-tree reference

Integrates PRs #578, #588 and #596 with the B.41 basis-free terminal
bound. This is a bounded normalized checker; the upstream numerical
certificate and actual IsState remain unverified.

## Local-to-global inequalities

For each node v, the local real or complex residual checker constructs
a real input I_v, a real comparison front B_v, fixed lower gains g_v,
and ordered weighted columns (z_c,t_c), such that

    I_v >= B_v + diag(g_v) - sum_c t_c z_c z_c^T.

Complex nodes use the coordinate identity in
COMPLEX_NODE_WEIGHTED_REALIFICATION_20261205.md. Real nodes are the
same weighted Young bound with factor one. All terms have outward
rational interval enclosures except the lower gains.

The supplied tree provides actual real fronts F_v and labeled leaf
forms, each with exactly one owner. The checker verifies

    sum(child fronts and owned leaves) >= I_v,
    B_v >= F_v

by robust PSD of interval differences (midpoint minus diagonal
radius load). This is stronger than the general upstream
PassesComplexNodeEnclosure comparison, which permits explicit
input/front errors in complex coordinates. Equal-looking boxes
are NOT interpreted as exact equality of realizations.

Sum the local inequalities over the rooted tree. Child fronts
telescope, leaving the total leaf form T. Require root front PSD
and D=diag(sum_v g_v)>0. With nonnegative upper weights u_c,

    T >= Hbar = F_root + D - sum_c u_c z_c z_c^T
      >= D - sum_c u_c z_c z_c^T.

This Hbar is an explicit sufficient lower form, not a claim of
equality with an upstream SignedTree.rootForm. Every real and
imaginary column remains in the list with multiplicity; weights
need not be rational squares. The root gauge check requires exact
zero rows of Hbar for the discarded slaved indices. The interval
enclosures are checked without assuming correlations.

## Weighted terminal conclusion

The weighted inertia bound proves that, for each realization,
Hbar has a retained positive subspace with strict D-margin 1-tau
and dimension at least the retained slaved dimension. Conditional
on IsState for T, the base-state bound and exact gauge independence,
the quotient metric construction from PR #560 yields

    Q(v) >= (1-tau) z_R(v)^T (J D_R^-1 J^T)^-1 z_R(v),

strictly for z_R(v) nonzero. Here J=[I,-L_R].
The checker verifies the finite-dimensional tree comparisons and
gauge rows, not the PDE-dependent state hypotheses.

## Schema and limitations

Top-level keys: n, bad_dimension, nodes, leaves. Node keys:
id, parent, kind (real or complex), front (real symmetric interval
box), local. Complex local schema is defined in PR #596; real local
schema uses input, base, pivots, pivot_value, weight, radius,
positive_columns, negative_columns (real interval boxes).
Leaf keys: id, node, form. Zero/duplicate local columns are not
deduplicated. The bounds n<=8, 16 nodes, 32 leaves, at most 6 global
real columns and bounded rational syntax are reference-only limits.
This is not a production parser or a full interval replay.
Failure is inconclusive.

Run: python3 -B research/test_mixed_interval_signed_tree.py

Six regression tests cover mixed two-node assembly with nonsquare
factor, outward nonpoint factors/columns, an exact gauge, a nonzero
free graph, 32 parity cases and rejected tree mutations.
No worker dispatch, Lean build, native build or blow-up claim.
