# Local-plus-tail pressure decomposition for DSS Caccioppoli/BKM transfer

**Date:** 2026-12-05

**Status:** conditional local-pressure lemma with an explicit far-field kernel bound.

**Target:** unforced three-dimensional incompressible Navier–Stokes.

## 1. Objective

The global L6 pressure estimate is convenient but may be stronger than
necessary. A local-plus-tail decomposition controls the pressure term in the
localized relative-energy identity using:

- local L6 tracking on B_(4R),
- a pointwise r^{-2} envelope for the quadratic stress difference outside
  B_(4R),
- the standard whole-space pressure kernel.

This is designed to accommodate a 1/r velocity tail without requiring
global L6 control of every comparison field.

## 2. Pressure kernel and far-field estimate

Let
\[
F=U\otimes U-W\otimes W=E\otimes U+W\otimes E,
\qquad E=U-W.
\]
In the canonical whole-space Riesz gauge, the pressure difference is
\[
\Pi=\mathcal P(F)=\sum_{i,j}R_iR_jF_{ij}.
\]
For z != 0, the off-diagonal kernel has the form
\[
K_{ij}(z)=\frac{1}{4\pi}
\frac{3z_i z_j-|z|^2\delta_{ij}}{|z|^5},
\]
up to an irrelevant overall sign convention. Its local delta contribution
does not act between disjoint near and far supports.

Since
\[
|3\widehat z_i\widehat z_j-\delta_{ij}|\leq2,
\qquad
\sum_{i,j}|F_{ij}|\leq3|F|_{\rm F},
\]
we have
\[
\sum_{i,j}|K_{ij}(z)F_{ij}|
\leq\frac{3}{2\pi}|z|^{-3}|F|_{\rm F}.
\]
For x in B_(2R) and |y|>4R, |x-y|>|y|/2. Since pi>3,
\[
|\Pi_{\rm far}(x)|
\leq\frac{12}{\pi}\int_{|y|>4R}|y|^{-3}|F(y)|\,dy
\leq4\int_{|y|>4R}|y|^{-3}|F(y)|\,dy.
\tag{2.1}
\]

Assume the uniform far-field stress receipt
\[
|F(s,y)|_{\rm F}\leq C_F|y|^{-2},
\qquad s\in I_n,\quad |y|>4R.
\tag{2.2}
\]
Then
\[
\begin{aligned}
\int_{|y|>4R}|y|^{-3}|F(s,y)|\,dy
&\leq4\pi C_F\int_{4R}^{\infty}r^{-3}\,dr\\
&=\frac{\pi C_F}{8R^2}
<\frac{11C_F}{28R^2},
\end{aligned}
\]
using pi<22/7. Combining with (2.1),
\[
\|\Pi_{\rm far}(s)\|_{L^\infty(B_{2R})}
<\frac{11C_F}{7R^2}.
\tag{2.3}
\]

This is an absolute off-diagonal kernel estimate; it does not discard the
pressure or assume a local harmonic remainder.

## 3. Near-field pressure estimate

Split F into F_near=1_(B_(4R))F and F_far=1_(B_(4R)^c)F. If U,W,E are
locally in L6, then
\[
\|F_{\rm near}(s)\|_3
\leq\|E(s)\|_{L^6(B_{4R})}
\big(\|U(s)\|_{L^6(B_{4R})}+\|W(s)\|_{L^6(B_{4R})}\big).
\]
Calderón–Zygmund boundedness on L3 gives
\[
\|\Pi_{\rm near}(s)\|_3
\leq C_{P,3}\|F_{\rm near}(s)\|_3.
\]
For a cutoff annulus A_phi contained in B_(2R),
\[
\|\Pi_{\rm near}\|_{L^{3/2}(A_\phi)}
\|E\|_{L^3(A_\phi)}
\leq |B_{2R}|^{1/2}C_{P,3}M_{6,\rm loc}e_n^2.
\tag{3.1}
\]
Here
\[
e_n=\sup_{s\in I_n}\|E(s)\|_{L^6(B_{4R})},
\quad
M_{6,\rm loc}=\sup_{n,s\in I_n}
(\|U(s)\|_{L^6(B_{4R})}+\|W(s)\|_{L^6(B_{4R})}).
\]

## 4. Far-field pressure flux in the local energy identity

The pressure contribution is an integral, so use (2.3) directly:
\[
\begin{aligned}
\int_{I_n}\int_{A_\phi}|\Pi_{\rm far}||E|\,dy\,ds
&\leq\frac{11C_F}{7R^2}
P|A_\phi|^{5/6}e_n\\
&\leq\frac{352}{7}PC_FR e_n.
\end{aligned}
\tag{4.1}
\]
The last step uses
\[
|B_{2R}|<\frac{704}{21}R^3<64R^3,
\quad
|A_\phi|^{5/6}\leq|B_{2R}|^{5/6}
<32R^{5/2}\leq32R^3
\]
for integer R>=1.

The coefficient 352/7 is a rational conservative receipt. The local
Caccioppoli budget uses the pressure term with its factor 2 C_phi.

## 5. Complete periodwise Caccioppoli budget

Let P be the similarity period, and let
\[
\Gamma_W=\sup\|\nabla W\|_{L^\infty(B_{2R})},
\quad
M_W^{\rm loc}=\sup\|W\|_{L^\infty(A_\phi)},
\]
and
\[
\rho_n=\int_{I_n}\|R_W(s)\|_{L^2(B_{2R})}\,ds.
\]
For an exact profile rho_n=0. The finite-volume bounds from local L6 tracking
are
\[
\|E\|_{L^2(B_{2R})}^2,\ \|E\|_{L^2(A_\phi)}^2
\leq16R^2e_n^2,
\]
\[
\|E\|_{L^3(A_\phi)}^3\leq6R^2e_n^3,
\qquad
\|E\|_{L^2(B_{2R})}\leq4Re_n.
\]
Combining near and far pressure estimates gives
\[
\begin{aligned}
\mathcal B_n\leq{}&
16PR^2
\left(\frac14+\Gamma_W+
2C_\phi^2+C_\phi M_W^{\rm loc}+\frac12D_\phi\right)e_n^2\\
&+6PC_\phi R^2e_n^3\\
&+2PC_\phi\left(
6R^2C_{P,3}M_{6,\rm loc}e_n^2
+\frac{352}{7}C_FR e_n
\right)\\
&+4Re_n\rho_n.
\end{aligned}
\tag{5.1}
\]
The localized gradient receipt obeys
\[
G_n^2\leq16R^2e_n^2+2\mathcal B_n.
\tag{5.2}
\]
For fixed R, bounded profile coefficients, bounded M_(6,loc), and finite
C_F, the right side tends to zero if e_n->0 and e_n rho_n->0.

The existing local BKM transfer then applies if the profile has a uniform
positive local enstrophy-mass receipt A_R and global gradient receipt C_G:
\[
G_n<\frac{A_R}{\sqrt{6PC_G}}
\]
on all sufficiently late periods, forcing divergence of the physical-time
BKM integral.

## 6. What remains to be proved

The new assumption is the far-field stress envelope (2.2), not merely a
velocity bound. It must be verified for the actual perturbation and profile,
uniformly over similarity periods. A sufficient but not necessary route is
to prove compatible pointwise 1/r bounds for U, W, and E.

The local L6 tracking e_n->0 and the uniform local M_(6,loc) bound must also
be established for the actual unforced solution. The profile residual must
satisfy e_n rho_n->0.

This note proves a conditional pressure decomposition and an explicit
rational far-field constant. It does not establish the tail envelope, the
DSS profile, or blowup.
