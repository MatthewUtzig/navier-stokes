# Componentwise supersolution inverse bounds for interval Neumann certificates

Date: 2026-12-05. Classification: exact finite-dimensional lemma and
independent opt-in checker; conditional on supplied interval enclosure.
Extends WEIGHTED_NEUMANN_INTERVAL_MATRIX_CERTIFICATE_20261205.md.
No profile construction or actual Appendix B certificate is verified.

## 1. The componentwise comparison

Let V range over a closed interval box of square real matrices, and
let B be a fixed rational approximate inverse. Choose either residual

    R_R = I - V B       or       R_L = I - B V.

Using outward exact interval multiplication define the nonnegative
rational matrix M_ij = sup |R_ij| over the residual-entry enclosure.
The supremum over the enclosure need not be attained simultaneously;
entrywise |R| <= M is the only property used.

Suppose a rational weight w>0 satisfies Mw<w componentwise.
Write d=w-Mw>0 and q=max_i (Mw)_i/w_i<1.
Then ||D^-1 R D||_inf <= q and ||D^-1 M D||_inf = q, D=diag(w).
Both I-R and I-M are invertible by the Neumann series, and
entrywise |R^k| <= M^k. Hence

    |(I-R)^-1| <= (I-M)^-1 = sum_{k>=0} M^k.

Both V and B are invertible because their square product is.
For any nonnegative rational vector b, set

    alpha = max_i b_i/d_i,        x_0 = alpha w,
    x_{j+1} = b + M x_j.                                    (1)

Then x_0 >= b+M x_0. Positivity implies x_j decreases
componentwise, and every x_j is nonnegative and a supersolution:
x_j >= b+M x_j. Unrolling the latter inequality and using M^k->0
(or summing partial Neumann sums) gives

    (I-M)^-1 b <= x_j     for every j>=0.                    (2)

In fact x_j converges to (I-M)^-1 b.

## 2. Orientation-specific inverse bounds

For the right residual, V^-1=B(I-R_R)^-1. With b=ones, (2) yields

    ||V^-1||_inf <= max_i (|B| x_j)_i.                        (3)

For the left residual, V^-1=(I-R_L)^-1 B. With b=|B|ones,

    ||V^-1||_inf <= max_i (x_j)_i.                            (4)

Here |B| denotes entrywise absolute values, not a determinant.
The order of the products matters. The bounds use the entire
nonnegative residual matrix instead of collapsing it to its largest
row sum. They are valid uniformly for every V in the supplied box.

A separately supplied nonnegative rational x satisfying x>=b+Mx
is also a valid supersolution after a strict weighted contraction has
been established. The checker uses (1), requiring no external
optimization or floating-point inverse.

## 3. Dominance over the existing weighted norm bound

Let kappa=max w/min w and C=||B||_inf. Since
d_i >= (1-q)w_i, alpha <= ||b||_inf/((1-q) min w).
For j>=1, x_j <= x_1 and

    x_1 = b + alpha M w
        <= b + ||b||_inf q/(1-q) * w/min w.

Therefore max x_j <= ||b||_inf(1+kappa q/(1-q)).
For the right orientation, ||b||_inf=1 and (3) is no worse than
C(1+kappa q/(1-q)). For the left, ||b||_inf=C and (4) gives the
same conclusion. Every further iteration weakly improves the bound.
For all-ones weights this dominates the unweighted norm bound
C/(1-q). Thus checking both all-ones and supplied weights in both
orientations never worsens any successful existing norm certificate.

This does not claim that the entrywise comparison is optimal for
the original correlated interval family, nor that a weight always
exists for an invertible interval family. Failure is inconclusive.

## 4. Worked nilpotent example

Take V=diag(10,1/10) and B=[[1/10,1],[0,10]].
The left residual absolute majorant is M=[[0,1/10],[0,0]].
For all-ones w, q=1/10, b=|B|ones=(11/10,10).
Then d=(9/10,1), alpha=10, x_0=(10,10),
x_1=(21/10,10), and x_2=x_1.
The componentwise certified bound is 10, exactly ||V^-1||_inf.
The original left-sided bound is 100/9. The unweighted right
residual norm is 10 and therefore does not certify the matrix.

## 5. Reproducibility and limits

The opt-in checker consumes the existing interval Neumann v1
certificate format, reuses its strict parser and interval arithmetic,
checks both orientations and both all-ones and supplied weights,
and selects the smallest exact ordinary infinity-norm bound. It
recomputes every residual entry and every supersolution inequality.
It caps refinement passes at four to avoid uncontrolled rational
growth, runs serially, and does not alter the registered v1 result
schema or runtime. It is not wired into the default Moana verifier
selection path. Integration would require explicit result-schema
and regression updates.

Commands:
    python3 -B research/check_neumann_componentwise_supersolution.py --self-test
    python3 -B research/check_neumann_componentwise_supersolution.py certificate.json

The input's enclosure and evidence hashes still need independent
validation and mapping to the actual paper/Lean matrix. Synthetic
examples remain example-only. This is a stronger certificate
arithmetic primitive, not validation of the absent certificate.
