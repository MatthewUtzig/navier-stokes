# The borderline 1/r tail: sign-preserving radial weights and their boundary debt

Date: 2026-12-06 UTC
Status: exact weight classification and boundary-flux identity; conditional on decay for integration by parts; not a blow-up result.

## 1. Reparameterise the weight

For a radial weight \(\phi(r)\), define
\[
L(r)=r\phi(r),\qquad \phi(r)=\frac{L(r)}r.
\]
Then the coefficient in the swirl-flux commutator is exactly
\[
\phi+r\phi'=L'.
\]
Thus the pointwise sign condition is simply \(L'\geq0\).

If \(L\) vanishes near the axis and is nontrivial, it cannot return to zero at infinity while remaining nondecreasing. The previous compact-support no-go theorem is an immediate consequence.

## 2. The unique borderline tail

If \(L\) is nondecreasing, nonnegative, and has a finite positive limit \(L_\infty>0\), then
\[
\phi(r)=\frac{L(r)}r\sim\frac{L_\infty}{r}.
\]
More generally, once \(L(r_0)>0\),
\[
\phi(r)\geq\frac{L(r_0)}r\qquad (r\geq r_0).
\]
Therefore \(1/r\) is the slowest-decay boundary compatible with a nonzero globally sign-preserving nonnegative weight whose \(L\) remains bounded.

A concrete smooth example is
\[
L(r)=\frac{r^2}{1+r^2},\qquad
\phi(r)=\frac{r}{1+r^2},
\]
for which
\[
\phi+r\phi'=L'(r)=\frac{2r}{(1+r^2)^2}>0.
\]
The commutator coefficient is positive and integrable in \(dr\), while the weight itself has the borderline \(1/r\) tail.

## 3. Exact boundary-flux identity

Recall \(Q=-\partial_r(r\xi^2)\). On a finite interval \([a,R]\),
\[
\begin{aligned}
\int_a^R \phi Q\,r\,dr
&=-\int_a^R L(r)\,\partial_r(r\xi^2)\,dr\\
&=\int_a^R L'(r)\,r\xi^2\,dr
-\big[L(r)r\xi(r)^2\big]_{a}^{R}.
\end{aligned}
\]
Consequently, the whole-ray identity
\[
\int_0^\infty \phi Q\,r\,dr
=\int_0^\infty L'(r)r\xi^2\,dr
\]
is valid only when the endpoint fluxes \(L(r)r\xi^2\) vanish at both ends (or when a separately justified limiting argument controls them).

For the example \(L=r^2/(1+r^2)\), the origin endpoint is harmless for bounded \(\xi\), but the infinity endpoint requires
\[
r\xi(r,z,t)^2\longrightarrow0
\]
in a suitable pointwise or integrated sense. Finite physical swirl energy alone does not automatically provide this pointwise trace.

## 4. The mass tradeoff

The cylindrical radial mass of the weight is
\[
\int_0^\infty \phi(r)\,r\,dr
=\int_0^\infty L(r)\,dr.
\]
If \(L\to L_\infty>0\), this diverges. Thus the sign-preserving escape from compact support necessarily pays an infinite weight-mass cost.

The weighted swirl observable itself is
\[
\int_0^\infty \phi(r)\,r\,\xi^2\,dr
=\int_0^\infty L(r)\xi^2\,dr,
\]
which may still be finite for a particular solution, but that requires a separate estimate. The natural lifted five-dimensional energy controls \(\int r^3\xi^2\,dr\,dz\), not automatically this unweighted \(dr\,dz\) quantity.

## 5. Research consequence

The cutoff problem has now been reduced to a precise alternative:

- Compact or finite-radial-mass weights necessarily have a negative commutator region.
- Globally sign-preserving nonnegative weights must carry a nonintegrable \(1/r\)-or-slower tail.
- The borderline \(1/r\) family makes the commutator coefficient nonnegative, but introduces an endpoint flux and a new weighted-integrability requirement.

The next analytical task is to determine whether the coupled axisymmetric equations provide a trace/flux estimate for \(r\xi^2\) at infinity and control of \(\int L\xi^2\,dr\,dz\). If not, the noncompact weight merely relocates the original difficulty.

**No blow-up or regularity conclusion follows.** The result identifies the exact tail and boundary debt of the only pointwise-sign-preserving localization strategy.
