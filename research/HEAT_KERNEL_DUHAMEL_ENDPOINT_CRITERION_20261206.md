# General endpoint criterion for one-derivative heat Duhamel maps

**Date:** 2026-12-06
**Status:** exact scaling lemma and endpoint audit; not a Navier–Stokes regularity or blow-up theorem.

## Lemma

Let d be a positive integer, 1 <= p <= q <= infinity, and consider the standard heat-semigroup estimate
\[
\|\nabla e^{\nu\tau\Delta} f\|_{L^q(\mathbb R^d)}
\le C (\nu\tau)^{-\gamma}\|f\|_{L^p(\mathbb R^d)},\qquad
\gamma=\frac12+\frac d2\left(\frac1p-\frac1q\right).
\]
Absolute integration of this majorant over a time interval ending at the evaluation time is finite exactly when
\[
\gamma<1
\quad\Longleftrightarrow\quad
\frac1p-\frac1q<\frac1d.
\]
At equality, each dyadic time shell contributes the same positive amount; for gamma greater than one, the shell contributions grow geometrically toward the endpoint.

## Proof

For 0 < epsilon < T,
\[
\int_\epsilon^T \tau^{-\gamma}\,d\tau=
\begin{cases}
(T^{1-\gamma}-\epsilon^{1-\gamma})/(1-\gamma),&\gamma\ne1,\\
\log(T/\epsilon),&\gamma=1.
\end{cases}
\]
Let I_k=[2^{-(k+1)}T,2^{-k}T]. If gamma < 1, its integral is
\[
T^{1-\gamma}2^{-k(1-\gamma)}
\frac{1-2^{-(1-\gamma)}}{1-\gamma},
\]
a summable geometric sequence. If gamma=1, it is log 2 for every k. If gamma>1, it is
\[
T^{1-\gamma}2^{k(\gamma-1)}
\frac{2^{\gamma-1}-1}{\gamma-1},
\]
which grows geometrically. This proves the criterion for the scalar majorant.

For the scale-matched pair p=d/2 and q=d (where these exponents are admissible), the difference 1/p-1/q equals 1/d, hence gamma=1 in every dimension. In particular, the five-dimensional meridional-vorticity bridge p=5/2 to q=5 is exactly logarithmic.

## Interpretation for the 5D axisymmetric lift

For
\[
\partial_t\eta+V\cdot\nabla_5\eta
=\nu\Delta_5\eta+\partial_z(\xi^2),
\]
the free heat estimate maps L^{5/2,1} to L^{5,1} with a one-derivative time singularity (t-s)^(-1). Thus a uniform-in-time L^{5/2,1} bound on xi^2 does not, by itself, yield an L^1_t L^{5,1}_x estimate by absolute Duhamel integration.

This is a failure of that proof route, not a no-go theorem for the PDE. Cancellation in the derivative source, time regularity, transport structure, frequency localization, or coupled meridional/swirl estimates may improve the bound. Any such repair must be established along the same solution and retain pressure and boundary terms.

## Exact-rational regression

The companion Python module and tests encode the exponent algebra using fractions.Fraction. They are arithmetic regression checks, not numerical simulations and not a substitute for the heat-kernel theorem.

## Proof obligations not discharged

1. Derive any positive temporal gain from the coupled Navier–Stokes evolution rather than assume it.
2. Preserve transport, pressure, and boundary contributions.
3. Verify all Lorentz-space versions under the precise hypotheses of the chosen heat estimate.
4. Do not infer a profile, finite-energy localization, or blowup from this endpoint obstruction.
