# Axisymmetric 5D energy exchange and source-concentration obstruction

**Date:** 2026-12-06  
**Status:** exact identities for smooth, sufficiently decaying axisymmetric solutions; exact functional scaling obstruction. This is not a blow-up construction.

## 1. Lift and notation

For axisymmetric 3D Navier–Stokes with swirl, set
\[
\xi=u^\theta/r,\qquad \eta=\omega^\theta/r,\qquad a=u^r/r.
\]
Write the meridional streamfunction as
\[
u^r=-r\phi_z,\qquad u^z=2\phi+r\phi_r,\qquad -\Delta_5\phi=\eta,
\]
where \(\Delta_5=\partial_{rr}+3r^{-1}\partial_r+\partial_{zz}\). Lift the transport field to \(\mathbb R^4\times\mathbb R\), with \(r=|x'|\):
\[
V(X,t)=((u^r/r)x',u^z).
\]
The 3D divergence constraint gives
\[
\operatorname{div}_5 V=2a.
\]
The streamfunction identities give
\[
V\cdot\nabla_5\phi=2\phi\phi_z=-2a\phi,
\qquad
\boxed{\operatorname{div}_5(\phi V)=0.}
\tag{1}
\]

## 2. Coupled lifted equations

For smooth axisymmetric solutions, the swirl and meridional-vorticity equations are
\[
(\partial_t+V\cdot\nabla_5)\xi
=\nu\Delta_5\xi-2a\xi,
\tag{2}
\]
\[
(\partial_t+V\cdot\nabla_5)\eta
=\nu\Delta_5\eta+\partial_z(\xi^2).
\tag{3}
\]
All integrations below require sufficient decay and regularity at the axis and infinity.

## 3. Exact paired energy exchange

Multiplying (2) by \(\xi\), using \(\operatorname{div}_5V=2a\), and integrating by parts yields
\[
\boxed{
\frac12\frac{d}{dt}\|\xi\|_2^2
+\nu\|\nabla_5\xi\|_2^2
=-\int a\xi^2\,dX.
}
\tag{4}
\]
Let \(A=(-\Delta_5)^{-1}\), so \(\phi=A\eta\). Pair (3) with \(\phi\). The transport term vanishes by (1):
\[
\int \phi V\cdot\nabla_5\eta\,dX
=-\int\eta\operatorname{div}_5(\phi V)\,dX=0.
\]
The diffusion and source terms are
\[
\nu\int\phi\Delta_5\eta\,dX=-\nu\|\eta\|_2^2,
\qquad
\int\phi\partial_z(\xi^2)\,dX
=-\int\phi_z\xi^2\,dX=\int a\xi^2\,dX.
\]
Therefore
\[
\boxed{
\frac12\frac{d}{dt}\|\nabla_5\phi\|_2^2
+\nu\|\eta\|_2^2
=\int a\xi^2\,dX.
}
\tag{5}
\]
Adding (4) and (5) cancels the indefinite transfer:
\[
\boxed{
\frac12\frac{d}{dt}
\left(\|\xi\|_2^2+\|\nabla_5\phi\|_2^2\right)
+\nu\left(\|\nabla_5\xi\|_2^2+\|\eta\|_2^2\right)=0.
}
\tag{6}
\]
Up to fixed angular measure factors, this is the usual kinetic-energy equality in lifted variables. It supplies no additional coercive norm and does not by itself control a critical continuation norm such as \(\int_0^T\|\eta(t)\|_{L^{5,1}}dt\).

## 4. Concentration obstruction for a frozen-source estimate

Consider
\[
I(\xi)=\int_{\mathbb R}\int_0^\infty \xi(r,z)^4r\,dr\,dz
=|S^3|^{-1}\int_{\mathbb R^5}|\xi(X)|^4r^{-2}\,dX.
\]
Choose nonzero smooth compactly supported \(\psi\), radial in \(x'\in\mathbb R^4\), and define
\[
\xi_\varepsilon(X)=\varepsilon^{-3/2}\psi(X/\varepsilon),
\qquad
\Gamma_\varepsilon=r^2\xi_\varepsilon.
\]
The corresponding pure-swirl velocity \(u^\theta_\varepsilon=r\xi_\varepsilon\) is smooth, axisymmetric and divergence-free. Exact dilation gives
\[
\|\xi_\varepsilon\|_2^2=\varepsilon^2\|\psi\|_2^2,
\qquad
\|\nabla_5\xi_\varepsilon\|_2^2=\|\nabla_5\psi\|_2^2,
\]
\[
\|\Gamma_\varepsilon\|_\infty
=\varepsilon^{1/2}\| |y'|^2\psi(y)|_\infty,
\qquad
I(\xi_\varepsilon)=C_\psi\varepsilon^{-3}\to\infty,
\]
where \(C_\psi=|S^3|^{-1}\int |\psi(Y)|^4|Y'|^{-2}dY\) is finite. Also, for every Lorentz second index \(q\),
\[
\|\xi_\varepsilon^2\|_{L^{5/2,q}(\mathbb R^5)}
=\varepsilon^{-1}\|\psi^2\|_{L^{5/2,q}}.
\]
Thus instantaneous swirl energy, swirl dissipation and \(\|\Gamma\|_\infty\) do not uniformly control this weighted source or the frozen-source \(L^{5/2,1}\) input.

This is a one-time-slice functional concentration example, **not** a Navier–Stokes trajectory. It does not rule out time-integrated estimates using the coupled meridional evolution.

## 5. Source evolution and research implications

For \(F=\xi^2\), equation (2) gives
\[
(\partial_t+V\cdot\nabla_5)F
=\nu\Delta_5F-2\nu|\nabla_5\xi|^2-4aF.
\tag{7}
\]
The next meaningful question is whether (1), (3), and (7) yield a time-integrated Dini or bilinear estimate retaining the exact transfer cancellation, without assuming the target strain norm.

Research rules:
1. Preserve (6) as a consistency identity in all lifted estimates.
2. Do not estimate \(\partial_z(\xi^2)\) as independent forcing when a multiplier can retain the cancellation.
3. Do not infer a time-integrated estimate from the one-slice scaling calculation.
4. Keep the DSS certificate/profile audit independent; this calculation neither verifies nor replaces it.

## 6. Verification classification

- Lifted divergence and streamfunction identity (1): exact algebra.
- Paired energy identities (4)–(6): exact for smooth decaying solutions, subject to justified integrations by parts.
- Concentration scaling: exact functional obstruction.
- Source evolution (7): exact algebra.
- Endpoint Lorentz closure for the full PDE: open.
- Finite-time blow-up: not claimed.

## Reproducibility

The accompanying Python checker uses exact rational arithmetic to verify the six dilation exponents. It does not verify the PDE identities or any blow-up theorem.
