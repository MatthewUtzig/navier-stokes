# B.41 polynomial spectral filter certificate (2026-12-05)

Conditional supplement to B41_INTERVAL_SPECTRAL_MOMENT_20261205.md.
No claim of verifying the unpublished Appendix B data or PDE blow-up.

## Lemma

Use the same normalized B.41 hypotheses H >= D-YY^T, D positive diagonal,
n=a+b, and B=Y^T D^(-1)Y. Let theta=1-delta, with 0<delta<1.
Choose rational roots r_j in [0,theta), and define

    P(t) = product_j (t-r_j)
    f(t) = t P(t)^2.

Then f(t)>=0 for t>=0, and f(t)>=f(theta)>0 for t>=theta:
on [theta,infinity) every factor is positive and nondecreasing.
Thus if tr(f(B)) < (b+1) f(theta), at most b eigenvalues of B
are >=theta. The spectral-subspace argument of the previous lemma
gives a dimension >=a subspace with x^T H x > delta x^T D x.
The subspace may vary with Y.

## Exact interval certificate without subtraction of moments

Since B is symmetric and P(B) commutes with B,

    tr(B P(B)^2)
      = tr(P(B) Y^T D^(-1) Y P(B))
      = sum_ij W_ij^2/d_i,   W=Y P(B).

Enclose the signed Gram entries B_jk with exact rational interval
sums of products, and use the exact square range on diagonal entries.
Starting from Y's input interval matrix, multiply successively by
the interval enclosures of B-r_j I, preserving signed endpoint sums.
Interval arithmetic remains enclosing even though these matrices
are correlated: it enlarges the set of possible intermediate values.
The sum of upper square endpoints divided by d_i gives a rigorous
upper bound on the trace. No subtraction of separately bounded
spectral moments is necessary. The strict comparison with
(b+1) theta product_j(theta-r_j)^2 is sufficient.

## Example beyond all eight supported pure moments

Take n=m=8, D=I, b=1, delta=1/100. Restrict Y to diagonal boxes:
the first entry lies in [1008/1000,101/100], the other seven in
[948/1000,19/20]. The pure trace tests at p=1,...,8 all fail.
For one filter root r=9/10, the upper bound is

    (101/100)^2 ((101/100)^2-9/10)^2
    + 7 (19/20)^2 ((19/20)^2-9/10)^2

which is strictly below 2*(99/100)*(9/100)^2.
The filter discounts the cluster near lambda=9/10. This example
does not assert that every possible pure moment order fails, only
the eight orders supported by the existing reference checker.

## Validation and limits

    python3 -B research/test_b41_spectral_filter_bound.py

The test suite independently expands the polynomial into exact
trace powers using closed walks, at all sixteen corners and center
of twelve synthetic 2-by-2 boxes, for one- and two-root filters.
It rejects threshold equality and malformed or excessive inputs.
The example checks all eight earlier moment orders. Arithmetic
work estimate O((1+#roots)n m^2), capped reference checker;
not a bound on rational bit complexity. Interval dependency can
make the bound conservative. Failure is inconclusive. No automatic
root discovery, common fixed subspace, formal Lean mapping, or
concrete upstream certificate coverage is established.
