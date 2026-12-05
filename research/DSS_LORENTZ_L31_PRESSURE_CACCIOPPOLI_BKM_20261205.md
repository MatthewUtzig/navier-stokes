# Critical Lorentz L3,1 tracking for a weak-L3 DSS profile

**Date:** 2026-12-05

**Status:** conditional critical-space pressure/Caccioppoli/BKM criterion.

**Target:** unforced three-dimensional incompressible Navier–Stokes.

## 1. Why the Lorentz endpoint is natural

A backward discretely self-similar profile with velocity decay of order
|y|^{-1} is naturally in weak L3, denoted L^{3,infinity}, and need not be in
strong L3. A perturbation in L^{3,1} is the natural Lorentz predual for
multiplication against such a weak-L3 profile:
\[
L^{3,1}\cdot L^{3,\infty}\subset L^{3/2,1}.
\]
The L^{3,1} norm is scale-invariant for three-dimensional Navier–Stokes.
This gives a critical-space alternative to the subcritical global L6
tracking criterion.

The theorem below is conditional on convergence in L^{3,1}; it does not
establish that convergence for the candidate DSS profile.

## 2. Pressure difference in Lorentz spaces

Let U and W be divergence-free and set E=U-W. Assume
\[
\sup_{s\in I_n}
\big(\|U(s)\|_{L^{3,\infty}}+\|W(s)\|_{L^{3,\infty}}\big)
\leq M_{3,\infty},
\]
and define
\[
e_n=\sup_{s\in I_n}\|E(s)\|_{L^{3,1}}.
\]
Use the canonical whole-space Riesz pressure gauge. The pressure difference
is the pressure operator applied to
\[
U\otimes U-W\otimes W=E\otimes U+W\otimes E.
\]
Lorentz Hölder gives
\[
\|E\otimes U+W\otimes E\|_{L^{3/2,1}}
\leq C_{\rm prod}e_n M_{3,\infty}.
\]
Calderón–Zygmund operators are bounded on L^{p,q} for 1<p<infinity and
1<=q<=infinity, so
\[
\|\Pi(s)\|_{L^{3/2,1}}
\leq C_{\rm CZ}C_{\rm prod}e_n M_{3,\infty}.
\tag{2.1}
\]
Let C_{3,1->3} be an upper bound for the embedding
L^{3,1}->L^3 and C_{3/2,1->3/2} an upper bound for
L^{3/2,1}->L^{3/2}. On the cutoff annulus A_phi,
\[
\begin{aligned}
\|\Pi\|_{L^{3/2}(A_\phi)}\|E\|_{L^3(A_\phi)}
\leq{}&
C_{3/2,1->3/2}C_{3,1->3}
C_{\rm CZ}C_{\rm prod}\\
&\qquad\cdot M_{3,\infty}e_n^2.
\end{aligned}
\tag{2.2}
\]
Define C_{P,L} as an upper bound for the product of these four constants.
It is finite by Lorentz Hölder, Lorentz embedding, and
Calderón–Zygmund boundedness.

This controls the nonlocal pressure interaction without assuming U or W
belongs to strong L3 and without introducing a separate pressure-tail
receipt. The pressure gauge is fixed by the whole-space Riesz representation;
a spatially constant pressure offset contributes zero to the localized
identity because div E=0.

## 3. Periodwise Caccioppoli estimate

Fix R>=1, a cutoff phi supported in B_{2R} and equal to one on B_R, and a
similarity period I_n of length P. Assume
\[
e_n=\sup_{s\in I_n}\|E(s)\|_{L^{3,1}}\to0,
\]
and that the profile coefficients
\[
\Gamma_W=\sup_{n,s\in I_n}\|\nabla W(s)\|_{L^\infty(B_{2R})},
\quad
M_W^{\rm loc}=\sup_{n,s\in I_n}\|W(s)\|_{L^\infty(A_\phi)}
\]
are finite. Let C_{3,1->3} be as above and set
\[
\rho_n=\int_{I_n}\|R_W(s)\|_{L^2(B_{2R})}\,ds.
\]
For an exact profile rho_n=0.

Finite-volume Hölder and the Lorentz embedding yield
\[
\begin{aligned}
\|E\|_{L^2(B_{2R})}^2,\ \|E\|_{L^2(A_\phi)}^2
&\leq |B_{2R}|^{1/3}C_{3,1->3}^2e_n^2,\\
\|E\|_{L^3(A_\phi)}^3
&\leq C_{3,1->3}^3e_n^3,\\
\|\Pi\|_{L^{3/2}(A_\phi)}\|E\|_{L^3(A_\phi)}
&\leq C_{P,L}M_{3,\infty}e_n^2,\\
\|\phi E(s_n)\|_2^2
&\leq |B_{2R}|^{1/3}C_{3,1->3}^2e_n^2,\\
\mathcal R_n
&\leq |B_{2R}|^{1/6}C_{3,1->3}e_n\rho_n.
\end{aligned}
\tag{3.1}
\]

Substitution into the local relative-energy budget gives
\[
\begin{aligned}
\mathcal B_n\leq{}&
P|B_{2R}|^{1/3}C_{3,1->3}^2
\left(\frac14+\Gamma_W+
2C_\phi^2+C_\phi M_W^{\rm loc}+\frac12D_\phi\right)e_n^2\\
&+P C_\phi C_{3,1->3}^3e_n^3
+2P C_\phi C_{P,L}M_{3,\infty}e_n^2\\
&+|B_{2R}|^{1/6}C_{3,1->3}e_n\rho_n.
\end{aligned}
\tag{3.2}
\]
The localized energy estimate therefore yields
\[
G_n^2\leq
|B_{2R}|^{1/3}C_{3,1->3}^2e_n^2+2\mathcal B_n.
\tag{3.3}
\]
If e_n->0 and e_n rho_n->0, then G_n->0.

## 4. BKM consequence

Suppose the profile has a uniform positive local enstrophy-mass receipt
A_R and a global weak-profile gradient receipt C_G:
\[
A_R\leq\int_{I_n}\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\,ds,
\qquad
\int_{\mathbb R^3}|\nabla W(s)|_{\rm op}^2\,dy\leq C_G.
\]
The global homogeneous Hodge identity and divergence-free condition imply
\[
\|\operatorname{curl}W(s)\|_{L^2(B_R)}^2\leq3C_G.
\]
Thus the local BKM transfer threshold is
\[
G_n<\frac{A_R}{\sqrt{6PC_G}}.
\]
Equation (3.3) clears this threshold on every sufficiently late period if
e_n->0 and e_n rho_n->0. Each late period then contributes a uniform
positive amount to the similarity-time BKM integral, forcing divergence of
the physical-time BKM integral at the finite similarity blowup time.

## 5. Conservative rational geometry

For integer R>=1,
\[
|B_{2R}|<\frac{704}{21}R^3<64R^3.
\]
Therefore
\[
|B_{2R}|^{1/3}<4R,\qquad |B_{2R}|^{1/6}<2R.
\]
The exact-rational checker uses these bounds, rational upper receipts for
C_{3,1->3} and C_{P,L}, and outward square-root rounding to test the BKM
margin. It does not numerically derive the Lorentz or
Calderón–Zygmund operator constants.

## 6. Exact remaining research gap

The central unresolved stability obligation is to prove
\[
\sup_{s\in I_n}\|U(s)-W(s)\|_{L^{3,1}}\longrightarrow0
\]
for an actual smooth unforced Navier–Stokes solution and the proposed weak-L3
DSS profile. Existing H1-to-L6 Sobolev control does not by itself supply this
Lorentz endpoint receipt. One must prove it separately or find a weaker
duality-compatible stability space.

This result explains why L^{3,1} is a natural critical perturbation space
around a weak-L3 profile and shows that such tracking would close the local
pressure/cubic-flux budget. It is a conditional criterion, not a proof of
profile existence or unforced blowup.
