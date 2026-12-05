# Scaling obstruction to an arbitrary-L3 enstrophy Grönwall estimate

**Date:** 2026-12-05  
**Status:** Standalone analytic counter-audit of a proposed inequality; no attribution to a specific pull request. The inequality is not valid for arbitrary finite L3 norm on R3.

## 1. Inequality under audit

Consider the proposed estimate
\[
\left|\int_{\mathbb R^3}\omega\cdot S\omega\,dx\right|
\leq \frac{M^2}{4\nu}\|\omega\|_2^2
+\frac{\nu}{2}\|\nabla\omega\|_2^2,
\]
where \(M=\sup_{0\leq t\leq T}\|u(t)\|_3\), \(S=\tfrac12(\nabla u+\nabla u^T)\), and \(\omega=\nabla\times u\). The following scaling argument shows that this cannot hold with only the stated finite-L3 hypothesis and a universal constant.

## 2. Parabolic-scaling obstruction

For a smooth divergence-free field v, set
\[
\mathcal S(v)=\int\omega_v\cdot S_v\omega_v,\quad
E(v)=\|\omega_v\|_2^2,\quad
D(v)=\|\nabla\omega_v\|_2^2,\quad M(v)=\|v\|_3.
\]
Under \(u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)\), the corresponding spatial quantities scale as
\[
M(u_\lambda)=M(u),\quad E(u_\lambda)=\lambda E(u),\quad
D(u_\lambda)=\lambda^3D(u),\quad
\mathcal S(u_\lambda)=\lambda^3\mathcal S(u).
\]
Applying the proposed inequality at corresponding initial times and dividing by \(\lambda^3\) gives
\[
|\mathcal S(u_0)|\leq
\frac{M^2 E(u_0)}{4\nu\lambda^2}+\frac{\nu}{2}D(u_0).
\]
Letting \(\lambda\to\infty\) forces \(|\mathcal S(u_0)|\leq\nu D(u_0)/2\).

Amplitude multiplication gives \(\mathcal S(av)=a^3\mathcal S(v)\) and \(D(av)=a^2D(v)\). Any smooth compactly supported divergence-free seed with nonzero stretching therefore contradicts the forced bound for sufficiently large a. Smooth local Navier–Stokes solutions exist for such initial data; their L3 norm is finite on a sufficiently short existence interval, and parabolic scaling preserves that norm.

## 3. Nonzero-stretching seed

Choose a smooth cutoff chi equal to one on a long cylinder and set \(u_s=curl(0,0,xy chi)\). On that cylinder, \(u_s=(x,-y,0)\), so \(S_s=diag(1,-1,0)\) and \(\omega_s=0\).

Choose smooth compactly supported phi(x,z) with \(\Delta phi\) nonzero and \(g_L(y)=g(y/L)\), where g is smooth, compactly supported, and equals one on [-1,1]. Set psi=phi(x,z)g_L(y) and \(v=curl(0,psi,0)=(-\partial_z psi,0,\partial_x psi)\). On its support,
\[
\omega_v=(\phi_xg_L',-\Delta_{x,z}\phi\,g_L,\phi_zg_L').
\]
Thus
\[
\int\omega_v\cdot S_s\omega_v
=\int(\phi_x^2(g_L')^2-(\Delta_{x,z}\phi)^2g_L^2)\,dx\,dy\,dz<0
\]
for sufficiently large L, because the first y-integral is O(L^-1) and the second is O(L).

For \(u_s+\epsilon v\), the stretching integral is a polynomial with a nonzero quadratic coefficient, so some epsilon gives a smooth compactly supported divergence-free field with nonzero stretching.

## 4. Valid critical form bound

Hölder and Sobolev give
\[
|\mathcal S(u)|\leq \|u\|_3\|\omega\|_6\|\nabla\omega\|_2
\leq C_{\rm Sob}\|u\|_3D(u).
\]
This yields
\[
\frac12E'(t)+(\nu-C_{\rm Sob}M)D(t)\leq0,
\]
which closes by absorption only when \(C_{\rm Sob}M<\nu\). It does not give the proposed arbitrary-M exponential enstrophy bound.

## 5. Scope

This rejects the displayed elementary estimate under the stated hypotheses. It does not disprove endpoint L∞_t L3_x regularity criteria such as Escauriaza–Seregin–Šverák, and it does not prove blowup. The seed construction is analytic; the accompanying script checks only scaling exponents and rational algebra, not the PDE solution.
