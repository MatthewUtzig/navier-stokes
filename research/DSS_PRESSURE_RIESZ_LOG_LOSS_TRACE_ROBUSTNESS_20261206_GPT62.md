# Pressure-kernel logarithmic loss and robustness of the DSS trace law

**Date:** 2026-12-06
**Status:** conditional analytic estimate; candidate bridge from the written profile bounds to the pressure hypothesis in the radial trace identity. The canonical pressure gauge must be confirmed.

## 1. The hypothesis mismatch

The written Alpöge–Buckmaster profile definition gives
\[
|W(s,y)|\le C(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C(1+|y|)^{-2}.
\]
Their Remark 1.2 derives
\[
|\nabla^2W(s,y)|\le C(1+|y|)^{-3}.
\]
The profile definition does not explicitly impose the pointwise bound
\(|\nabla q|\lesssim(1+|y|)^{-3}\). The formal profile hypothesis in the adapted comparison adds this pressure-gradient bound. The earlier radial energy-flux identity assumed it, so its applicability to the written theorem requires a separate pressure argument.

## 2. Canonical pressure representation

Assume at each similarity time that pressure is fixed in the canonical whole-space gauge
\[
q=R_iR_j(W_iW_j),
\]
where \(R_i\) are the Riesz transforms (the overall sign depends on the Laplacian convention and is irrelevant to the estimates). This is the \(L^3\) pressure because \(W\in L^6(\mathbb R^3)\), hence \(W_iW_j\in L^3\), and the Riesz transforms are bounded on \(L^3\).

Let \(F_{ij}=W_iW_j\) and \(g_{kij}=\partial_kF_{ij}\). The derivative bounds imply
\[
|g(s,y)|\le C(1+|y|)^{-3},\qquad
|\nabla g(s,y)|\le C(1+|y|)^{-4}.
\]
Distributionally,
\[
\partial_kq=R_iR_jg_{kij}.
\]

## 3. Calderón–Zygmund kernel split

The nonlocal part of \(R_iR_j\) has a principal-value kernel \(K_{ij}\) satisfying
\[
|K_{ij}(h)|\le C|h|^{-3}
\]
and spherical cancellation. There can also be a local multiple of the identity, which contributes \(O(|g(y)|)\).

Fix \(R=|y|\ge2\) and split the singular integral into:

1. **Near:** \(|h|<R/2\). Subtract \(g(y)\) using kernel cancellation. Since \(|\nabla g|\lesssim R^{-4}\) on this region,
   \[
   \int_{|h|<R/2}|K(h)|\,|g(y-h)-g(y)|\,dh
   \lesssim R^{-4}\int_0^{R/2}d\rho
   \lesssim R^{-3}.
   \]

2. **Middle:** \(R/2\le |h|\le2R\). Here \(|K(h)|\lesssim R^{-3}\), while
   \[
   \int_{|z|\le3R}|g(z)|\,dz
   \lesssim \int_0^{3R}\frac{\rho^2}{(1+\rho)^3}\,d\rho
   \lesssim \log(2+R).
   \]
   This region contributes \(O(R^{-3}\log(2+R))\).

3. **Far:** \(|h|>2R\). Then \(|y-h|\gtrsim |h|\), and
   \[
   \int_{|h|>2R}|K(h)|\,|g(y-h)|\,dh
   \lesssim\int_{2R}^\infty \rho^{-3}\rho^{-3}\rho^2\,d\rho
   \lesssim R^{-3}.
   \]

The local identity term is also \(O(R^{-3})\). Thus, under the canonical pressure representation,
\[
\boxed{
|\nabla q(s,y)|
\le C\frac{\log(2+|y|)}{(1+|y|)^3}.
}
\]
All constants are uniform in similarity time if the stated profile bounds are uniform.

The estimate uses the second spatial derivative bound on \(W\), not a pressure decay assumption.

## 4. Pressure normalization at infinity

The radial derivative estimate is integrable. For each direction \(\theta\), \(q(s,r\theta)\) therefore has a radial limit as \(r\to\infty\). For two directions, the difference on the sphere is bounded by its arc length times the gradient bound:
\[
|q(s,r\theta)-q(s,r\theta')|
\lesssim r\frac{\log(2+r)}{r^3}
\lesssim\frac{\log(2+r)}{r^2}.
\]
The directional limits agree. Denote the common limit by \(c(s)\). Integrating the radial derivative gives
\[
\boxed{
|q(s,y)-c(s)|
\le C\frac{\log(2+|y|)}{(1+|y|)^2}.
}
\]

## 5. The radial energy-flux identity survives the logarithm

In the finite-radius identity
\[
E(R)+4\nu G(R)=RS(R)+\mathcal R(R),
\]
the convective and viscous boundary terms remain \(O(R^{-1})\). The pressure boundary term is now
\[
O\left(R^2\cdot\frac{\log R}{R^2}\cdot\frac1R\right)
=O\left(\frac{\log R}{R}\right).
\]
Consequently
\[
|\mathcal R(R)|\le C\frac{\log(2+R)}R.
\]

With \(F(R)=E(R)/R\), the same identity gives
\[
F'(R)=\frac{4\nu G(R)-\mathcal R(R)}{R^2}.
\]
Since \(G_\infty-G(R)=O(R^{-1})\) and
\[
\int_R^\infty\frac{\log(2+\rho)}{\rho^3}\,d\rho
=O\left(\frac{\log(2+R)}{R^2}\right),
\]
we obtain
\[
E(R)=LR-4\nu G_\infty
+O\left(\frac{\log(2+R)}R\right).
\]
Substitution back into the exact identity yields
\[
\boxed{
S(R)=L+O\left(\frac{\log(2+R)}{R^2}\right).
}
\]
If \(W\) is nonzero, the same nonnegativity argument as in the finite-part identity forces \(L>0\). Hence \(S(R)\ge L/2\) for every sufficiently large \(R\).

The spherewise Hölder argument then gives the logarithmic lower bound on the space-time critical \(L^3\) mass, with exactly the same leading constant as the pure \(R^{-3}\) pressure-decay version.

## 6. The unresolved pressure-gauge obligation

The kernel estimate proves the desired logarithmic bound for the canonical Riesz-transform pressure. To apply it to the profile in the written theorem, verify that its pressure is this canonical pressure up to a function of similarity time.

The pressure Poisson equation alone permits an added harmonic function. An arbitrary nonconstant harmonic addition is not covered by the kernel estimate. One must use the actual pressure convention or the momentum equation and the profile's function-space hypotheses to exclude such a component. Do not silently identify an arbitrary smooth pressure with the canonical \(L^3\) pressure.

This is the precise remaining bridge. If it is discharged, the trace-law and logarithmic critical-norm consequences no longer need the stronger pointwise \(O(R^{-3})\) pressure-gradient assumption.

## 7. Verification boundary

- The near/middle/far kernel split is an analytic estimate, conditional on the canonical Riesz pressure representation.
- The pressure gauge is not inferred solely from the Poisson equation.
- No numerical profile or unpublished certificate is checked here.
- No profile existence, physical localization, or finite-time blow-up theorem is established.
