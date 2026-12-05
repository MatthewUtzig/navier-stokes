# Counter-audit: proposed L3-to-enstrophy Grönwall bound

**Date:** 2026-12-05
**Target:** Open PR #597, “Kato L6-to-vorticity smoothing transfer.”
**Status:** Analytic counter-audit; the proposed instantaneous stretching estimate is not valid as stated.

## 1. Claim under review

PR #597 uses the estimate
\[
\left|\int_{\mathbb R^3}\omega\cdot S\omega\,dx\right|
\leq \frac{M^2}{4\nu}\|\omega\|_2^2
     +\frac{\nu}{2}\|\nabla\omega\|_2^2, \tag{1}
\]
where \(M=\sup_{0\leq t\leq T}\|u(t)\|_3\), \(S=\tfrac12(\nabla u+\nabla u^T)\), and \(\omega=\nabla\times u\). Combined with the vorticity energy identity, (1) gives the claimed exponential enstrophy bound.

The PR's exact-rational checker verifies the arithmetic after (1), but does not prove (1). The estimate is the decisive step and cannot be supplied by the stated L3 bound alone.

## 2. Parabolic-scaling obstruction

For a smooth divergence-free field \(v\), write
\[
\mathcal S(v)=\int\omega_v\cdot S_v\omega_v,\quad
E(v)=\|\omega_v\|_2^2,\quad
D(v)=\|\nabla\omega_v\|_2^2,\quad M(v)=\|v\|_3.
\]
Under the Navier--Stokes parabolic scaling
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\]
the spatial quantities at corresponding times scale as
\[
M(u_\lambda)=M(u),\quad
E(u_\lambda)=\lambda E(u),\quad
D(u_\lambda)=\lambda^3D(u),\quad
\mathcal S(u_\lambda)=\lambda^3\mathcal S(u).
\]
Thus (1), applied at the initial time of a rescaled smooth solution, would imply
\[
|\mathcal S(u_0)|
\leq \frac{M^2 E(u_0)}{4\nu\lambda^2}
     +\frac{\nu}{2}D(u_0)
\quad\hbox{for every }\lambda>0.
\]
Letting \(\lambda\to\infty\) forces
\[
|\mathcal S(u_0)|\leq \frac{\nu}{2}D(u_0). \tag{2}
\]
But the initial datum can be multiplied by an arbitrary amplitude \(a\): \(\mathcal S(av)=a^3\mathcal S(v)\) while \(D(av)=a^2D(v)\). For any seed with \(\mathcal S(v)\ne0\), choose \(a>\nu D(v)/(2|\mathcal S(v)|)\). Then (2) fails. A smooth local Navier--Stokes solution exists for this smooth compactly supported divergence-free datum; its L3 supremum on a sufficiently short interval is finite. Parabolic rescaling preserves that supremum, so the contradiction applies to the claimed solution estimate, not merely to arbitrary unrelated fields.

Therefore no estimate of the form (1), with a universal constant and only the stated finite L3 supremum, can hold on \(\mathbb R^3\).

## 3. Existence of a nonzero-stretching seed

Such smooth compactly supported divergence-free fields exist. One explicit construction is:

1. Choose a smooth cutoff \(\chi\) equal to one on a long cylinder and set \(u_s=\nabla\times(0,0,xy\chi)\). On that cylinder, \(u_s=(x,-y,0)\), so \(S_s=\operatorname{diag}(1,-1,0)\) and \(\omega_s=0\).
2. Let \(\phi\in C_c^\infty(\mathbb R^2_{x,z})\) have \(\Delta_{x,z}\phi\not\equiv0\), and let \(g_L(y)=g(y/L)\), where \(g\) is smooth, compactly supported, and equals one on \([-1,1]\). Choose the cylinder above to contain the support of \(\psi=\phi(x,z)g_L(y)\).
3. Set \(v=\nabla\times(0,\psi,0)=(-\partial_z\psi,0,\partial_x\psi)\). On its support,
\[
\omega_v=(\phi_xg_L',-\Delta_{x,z}\phi\,g_L,\phi_zg_L').
\]
Consequently
\[
\int\omega_v\cdot S_s\omega_v
=\int\left(\phi_x^2(g_L')^2-(\Delta_{x,z}\phi)^2g_L^2\right)\,dx\,dy\,dz<0
\]
for sufficiently large \(L\), since \(\int(g_L')^2=O(L^{-1})\) while \(\int g_L^2=O(L)\).

For \(u_s+\varepsilon v\), the stretching integral is a polynomial
\(\mathcal S(u_s)+\varepsilon^2 C_2+\varepsilon^3 C_3\), with \(C_2<0\). It is not identically zero, so some \(\varepsilon\) gives a smooth compactly supported divergence-free seed with nonzero stretching.

## 4. Correct estimate available from the stated norms

The exact identity
\[
\int\omega\cdot S\omega
=\int u\cdot(\omega\times\nabla\times\omega)
\]
and Hölder plus Sobolev give
\[
|\mathcal S(u)|
\leq \|u\|_3\|\omega\|_6\|\nabla\omega\|_2
\leq C_{\rm Sob}\|u\|_3D(u).
\]
This is a critical form bound. It yields
\[
\frac12 E'(t)+(\nu-C_{\rm Sob}M)D(t)\leq0.
\]
It closes by absorption under the smallness condition \(C_{\rm Sob}M<\nu\), but it does not yield the claimed arbitrary-M exponential Grönwall estimate.

## 5. Disposition

PR #597 should not be merged with (1) as written. It needs either:
- an explicitly stated smallness hypothesis and the critical form bound above; or
- a genuinely different positive-time smoothing theorem with all time/scale-dependent constants and hypotheses proved.

The exact-rational checker for the Grönwall exponent is not evidence for the stretching estimate. This audit does not disprove the Escauriaza--Seregin--Šverák endpoint regularity theorem; it only rejects this proposed elementary enstrophy route.
