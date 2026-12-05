# Physical-energy renormalization of the moving-torus similarity equation

**Date:** 2026-12-05
**Status:** exact coordinate identity and energy balance; not a blow-up or regularity theorem.
**Parent:** `FIXED_CELL_SIMILARITY_FOURIER_FORMULATION.md`.

## 1. Setup and fixed-cell pullback

Let a smooth unforced solution be periodic on the physical torus
\[
\mathbb T_L^3=\mathbb R^3/(L\mathbb Z)^3,
\]
and set \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt\tau\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}P(s,y).
\]
The similarity period is \(\ell(s)=L/\sqrt\tau=(L/\sqrt T)e^{s/2}\).
With \(z=y/\ell(s)=x/L\), define \(q(s,z)=W(s,\ell(s)z)\) and
\(\pi(s,z)=P(s,\ell(s)z)\). The exact fixed-cell equation is
\[
q_s+\tfrac12q+\ell^{-1}(q\cdot\nabla_z)q
=-\ell^{-1}\nabla_z\pi+\nu\ell^{-2}\Delta_zq,
\qquad \nabla_z\cdot q=0.
\]

## 2. Remove the artificial similarity damping

Define \(r(s,z)=e^{s/2}q(s,z)\). Since \(q=e^{-s/2}r\),
\[
q_s+\tfrac12q=e^{-s/2}r_s,
\qquad (q\cdot\nabla)q=e^{-s}(r\cdot\nabla)r.
\]
Multiplying the equation by \(e^{s/2}\) gives
\[
r_s+\alpha(s)(r\cdot\nabla)r
=-\alpha(s)\nabla\Pi+\beta(s)\Delta r,
\qquad \nabla\cdot r=0,
\]
where
\[
\Pi=e^{s/2}\pi,\qquad
\alpha(s)=e^{-s/2}\ell(s)^{-1}=\frac{\sqrt T}{L}e^{-s},
\qquad
\beta(s)=\nu\ell(s)^{-2}=\frac{\nu T}{L^2}e^{-s}.
\]
The nonlinear and viscous coefficients have the same exponential time factor. This equality is not an approximation: it follows from the moving physical period.

## 3. Exact energy identity

Take the L2 inner product with r on the unit torus. Periodicity and incompressibility give
\[
\int_{\mathbb T^3}(r\cdot\nabla)r\cdot r\,dz=0,
\qquad
\int_{\mathbb T^3}\nabla\Pi\cdot r\,dz=0.
\]
Integration by parts therefore yields
\[
\boxed{
\frac12\frac{d}{ds}\|r(s)\|_{L^2(\mathbb T^3)}^2
+\frac{\nu T}{L^2}e^{-s}
 \|\nabla r(s)\|_{L^2(\mathbb T^3)}^2=0.
}
\]
In particular, \(\|r(s)\|_2\) is nonincreasing, and
\[
\frac12\|r(s)\|_2^2+
\frac{\nu T}{L^2}\int_0^s e^{-\sigma}\|\nabla r(\sigma)\|_2^2\,d\sigma
=\frac12\|r(0)\|_2^2.
\]

## 4. Physical interpretation

Because \(z=x/L\) and \(r=e^{s/2}q=\sqrt T\,u(t,Lz)\), the variable r is simply the physical velocity expressed on the fixed unit torus, multiplied by \(\sqrt T\). Thus
\[
\frac12\|r(s)\|_{L^2(\mathbb T^3)}^2
=\frac{T}{L^3}\,\frac12\|u(t)\|_{L^2(\mathbb T_L^3)}^2
\]
for the convention that the unit-cell integral uses ordinary Lebesgue measure and the physical torus integral uses the same coordinate convention. The energy identity is exactly the physical Navier–Stokes energy equality under a change of variables, not a new a priori estimate.

The coefficient ratio is
\[
\frac{\alpha(s)}{\beta(s)}=\frac{L}{\nu\sqrt T},
\]
independent of s. The apparent decay of viscosity in similarity variables is therefore accompanied by the same decay of the nonlinear coefficient after the physical-energy renormalization. One must not interpret the decaying viscosity coefficient alone as evidence that the rescaled dynamics become Euler-like.

## 5. Scope and research consequence

This identity provides a consistency check for moving-torus spectral codes and clarifies which norm is the physical kinetic energy. It does not control critical norms such as \(L^3\), \(\dot H^{1/2}\), or the enstrophy, and hence does not exclude or construct blow-up.

A periodic blow-up argument must still prove the relevant higher-regularity norm becomes unbounded while respecting this energy balance. A numerical solver should monitor both the renormalized physical energy \(\|r\|_2^2\) and the weighted dissipation \(e^{-s}\|\nabla r\|_2^2\).
