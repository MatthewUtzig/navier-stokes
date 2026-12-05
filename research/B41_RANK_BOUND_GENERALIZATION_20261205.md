# B.41 rank-bound generalization — 2026-12-05

## Statement

Let (A) and (B) be finite index sets, (n=|A|+|B|), and let
(c_1,\ldots,c_m\in\mathbb R^n) be the global real columns appearing in the
B.41 quadratic estimate. Form the column matrix
[
Y=[c_1\ \cdots\ c_m]\in\mathbb R^{n\times m}
]
and define
[
F:\mathbb R^n\to\mathbb R^m,\qquad F(x)=Y^Tx.
]

The dimension conclusion needed by the pivot argument follows from
[
\operatorname{rank}(Y)\le |B|,
]
not specifically from (m\le |B|). Indeed,
[
\dim\ker F
=n-\operatorname{rank}(F)
=|A|+|B|-\operatorname{rank}(Y)
\ge |A|.
]

## Relation to the paper's condition

The paper uses the sufficient condition (m=|C|\le |B|). Since
[
\operatorname{rank}(Y)\le\min(n,m)\le m,
]
the paper's condition implies the rank condition.

The converse need not hold. For example, with (|B|=3), four global columns
may have rank three if one is a linear combination of the others. Then
(dim\ker F\ge |A|) still follows, even though the raw column count is
four.

On (ker F), every global column inner product vanishes. Thus the negative
column penalty in B.41 disappears. If the local B.41 inequality holds, the
root-front matrix is positive semidefinite, and every global variable has a
strictly positive pivot slack at some node, the remaining pivot contribution
is strictly positive for every nonzero (x\in\ker F).

This recovers the same finite-dimensional positivity conclusion using the
weaker rank bound.

## Computational verification

Moana pack `navier-stokes.b41-global-conditions` version 0.2.0 now:

- verifies the local-to-global column bijection;
- preserves multiplicity in the raw global column count;
- builds the exact rational matrix (Y);
- computes (operatorname{rank}(Y)) by rational Gaussian elimination;
- reports whether the original paper count condition holds;
- checks the weaker rank-based dimension condition.

Tests include repeated columns, a non-identical dependent column, and an
independent additional column that pushes the rank above (|B|).

## Limitations

This is a valid linear-algebraic generalization of the dimension step, not a
complete new blowup proof. The repository's existing Lean
`PassesPivotCount` theorem still uses the raw column-count hypothesis. A
separate Lean theorem must formalize the rank-bound variant and connect it to
the existing signed-tree quadratic estimate.

The reference checker uses exact rational columns. It does not establish rank
bounds for interval-valued columns from their floating-point centers, and it
is not mapped to the unpublished upstream numerical certificate.
