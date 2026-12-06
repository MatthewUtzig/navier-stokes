# Exact energy obstruction for the unsteady Gaussian Burgers-vortex model

**Date:** 2026-12-06  
**Status:** Exact analytic obstruction; not a finite-energy blowup construction.

## Result

For the unsteady Gaussian Burgers-vortex ansatz
\[
u_r=-\frac{\alpha(t)}2r,\quad u_z=\alpha(t)z,\quad
u_\theta=\frac{\Gamma}{2\pi r}(1-e^{-r^2/a(t)^2}),
\]
with \(\Gamma\ne0\), \(a(t)>0\), and \(\alpha(t)\ne0\), the kinetic energy on \(\mathbb R^3\) is infinite at every fixed time at which the ansatz is defined. This is independent of the approach to the putative blowup time.

The obstruction has two independent pieces: the affine strain has quintic-in-radius energy growth, and the z-independent swirl has logarithmic radial energy growth per unit axial length.

## 1. Orthogonal energy splitting

The cylindrical velocity components are mutually orthogonal, so
\[
\frac12|u|^2=\frac12(u_r^2+u_\theta^2+u_z^2).
\]
There is no cancellation between the affine and azimuthal contributions in kinetic energy.

## 2. Affine strain contribution

Let \(B_R\subset\mathbb R^3\) be the ball of radius \(R\). Since
\[
|u_{\rm aff}|^2=\alpha^2\left(\frac{x^2+y^2}{4}+z^2\right)
\]
and \(\int_{B_R}x_i^2\,dx=4\pi R^5/15\), one obtains exactly
\[
\frac12\int_{B_R}|u_{\rm aff}|^2\,dx
=\frac{\pi}{5}\alpha^2R^5.
\]
Thus any nonzero spatially uniform affine strain is outside \(L^2(\mathbb R^3)\).

## 3. Swirl contribution and its exact finite-radius formula

Per unit axial length, the swirl energy inside a cylinder of radius \(R\) is
\[
E_\theta(R)=\frac12\int_0^R u_\theta(r)^2\,2\pi r\,dr
=\frac{\Gamma^2}{8\pi}I(X),\qquad X=R^2/a^2,
\]
where
\[
I(X)=\int_0^X\frac{(1-e^{-x})^2}{x}\,dx.
\]
An exact expression is
\[
I(X)=\log X+\gamma-\log2+2E_1(X)-E_1(2X),
\]
where \(E_1(X)=\int_X^\infty e^{-s}s^{-1}\,ds\) and \(\gamma\) is Euler's constant. Differentiating the right-hand side gives \((1-e^{-X})^2/X\), and its limit at zero is zero, proving the identity.

Since \(E_1(X),E_1(2X)\to0\),
\[
E_\theta(R)=\frac{\Gamma^2}{4\pi}\log(R/a)
+\frac{\Gamma^2}{8\pi}(\gamma-\log2)+o(1).
\]
In particular, the radial energy diverges logarithmically for every nonzero circulation. The field is also independent of \(z\), so its energy over the full axial line is infinite even before taking the radial limit.

## 4. Consequence for the blowup programme

The exact Gaussian core solves a useful local vorticity/strain balance, but it cannot be used directly as smooth finite-energy initial data on \(\mathbb R^3\). The failure is structural, not a small error in a coefficient or a numerical truncation.

A finite-energy construction must replace both nonintegrable features:
1. Localize or self-generate the affine strain, while retaining the required strain on the shrinking core.
2. Close the swirl circulation at large distance, for example through a globally compatible counter-rotating configuration or a closed vortex geometry.

Any such replacement changes the global pressure and velocity fields. The localization residual, nonlocal pressure, and viscous interaction must be estimated in the actual three-dimensional equations; the exact straight-vortex identity does not transfer automatically.

## 5. Verification status

The companion exact-rational checker `check_exact_gaussian_burgers_vortex.py` verifies the all-radius Gaussian vorticity coefficient identity and affine pressure Hessian coefficients for a finite parameter grid. It does not certify the global energy obstruction numerically; that obstruction follows from the displayed exact integrals.

**Conclusion:** the unsteady Gaussian Burgers vortex is an exact infinite-energy benchmark. It identifies the local core scaling but also gives a precise analytic no-go for treating the unlocalized ansatz as a Clay-problem counterexample.
