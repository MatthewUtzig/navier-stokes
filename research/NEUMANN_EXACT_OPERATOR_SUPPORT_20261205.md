# Exact joint weighted residual-square contraction

2026-12-05. Conditional theorem and small-block opt-in verifier.
Extends #548. Does not verify the actual Appendix B numerical certificate.

## Joint row support rather than sum of entrywise hulls

Let V range over an independent closed rational interval matrix box,
with midpoint A and radius E. Fix rational B and set R=I-VB, P=R^2,
C=I-AB. For positive rational w define ||x||_w=max_i |x_i|/w_i.
The exact uniform weighted operator norm is

    q = max_i (1/w_i) max_{s in {-1,1}^n} sup_V (P (s*w))_i.

This follows from the finite support representation of the weighted
absolute row sum; maxima over a finite set commute with suprema.
One may fix s_1=1 and take absolute maxima because reversing every
sign negates the support. This retains correlations between entries
in a row of P; summing separate absolute entrywise hulls need not be
sharp and can reject an otherwise contractive box.

For z=s*w, fix the i-th original row x and put r_k(x)=R_ik.
For k != i, (Rz)_k has the exact independent scalar interval
[(Cz)_k-(E|Bz|)_k,(Cz)_k+(E|Bz|)_k]. These endpoints are
independently attainable in distinct rows of V. Thus the exact
conditional extrema of (Pz)_i are

    r_i(x) (r(x) dot z)
        + sum_{k != i} ((Cz)_k r_k(x) +/- (E|Bz|)_k |r_k(x)|).

The edge-reduction proof of #548 applies verbatim: along a direction
preserving r_i the product is affine, the remaining terms are affine
plus a convex (upper) or concave (lower) absolute-value sum.
Move to an endpoint without worsening the respective extremum,
repeating until all but at most one row coordinate are at endpoints.
Compute exact rational extrema of the piecewise quadratic envelopes
on each edge, including interior stationary points. Hence q is exact
for the independent original V box, not just an upper bound.

## Exact numerator norm and inverse receipt

For N=B(I+R)=2B-BVB, the scalar (Nz)_i is affine in V.
Its exact midpoint and radius are (B(I+C)z)_i and
(|B|E|Bz|)_i respectively. Consequently

    K = max_{i,s} (|(B(I+C)(s*w))_i| + (|B|E|B(s*w)|)_i)

is the exact uniform mixed operator norm from ||.||_w to ||.||_inf.
If q<1 then I-P is invertible by the Neumann series, and
V^(-1)=N(I-P)^(-1). Thus

    ||V^(-1)||_inf <= K / ((1-q) min_i w_i).

This does not require a common entrywise nonnegative contraction
majorant for P. It applies pointwise to every matrix in the box.
The opt-in checker retains the existing exact-hull candidates and
first-power baseline, so the reported inverse bound never worsens.

## Strict rescue

    A = [[3/22,7/44],[7/22,-13/44]]
    B = [[2,3],[3,-1]]
    E_ij = 1/10, w = (1,1)

The #548 exact entrywise hull right/left row-sum bounds are
101/100 and 553/440, respectively; the checker is inconclusive.
The exact joint right row supports are 3/5 and 71/100.
Thus q=71/100<1 and K=17/2, giving the uniform exact-rational
inverse norm bound 850/29. No numerical optimization is involved.

## Reproduction and limits

    python3 -B research/check_neumann_exact_operator_support.py --self-test

The verifier covers right residual joint support and retains prior
left/right entrywise candidates. Sign and edge enumeration is
exponential, so it deliberately caps dimension at five; use it for
small hard blocks and adversarial tests, not large global matrices.
This is a conditional interval-box result. Neither box provenance,
paper theorem correspondence, actual blow-up certificate, nor
production acceptance changes are claimed. No fleet dispatch.
