# Weighted Korn identities and a closed tail-aware Betchov peak inequality

**Date:** 2026-12-05  
**Status:** exact weighted identities and a conditional scalar necessary inequality.  
**Parent:** WEIGHTED_BETCHOV_IDENTITY_TAIL_DEFECT.md.

## 1. Tail assumptions and notation

Let \(W(s,y)\) be smooth, divergence-free, and return after period \(P\) up to an orthogonal isometry. Put
\[
A=\nabla W,\quad S=\tfrac12(A+A^T),\quad \Omega=\nabla\times W,
\quad \phi_\alpha=(1+|y|^2)^{\alpha/2},\quad 0<\alpha<1.
\]
Assume the uniform tail bounds
\[
|W(s,y)|\le \frac{C_W}{1+r},\qquad
|\nabla W(s,y)|\le \frac{C_1}{1+r^2}.
\tag{1}
\]
Assume enough additional derivative decay to justify the integrations by parts. Define
\[
E_\alpha=\int\phi_\alpha|\Omega|^2,\quad
\Sigma_\alpha=\int\phi_\alpha|S|^2,\quad
D_\alpha=\int\phi_\alpha|\nabla\Omega|^2,\quad
D_{S,\alpha}=\int\phi_\alpha|\nabla S|^2.
\]
All integrals below are over \(\mathbb R^3\) at fixed similarity time unless specified.

## 2. Exact weighted Korn identity

For every smooth divergence-free vector field \(V\) and admissible smooth weight \(\phi\),
\[
\boxed{
\int\phi\,|\operatorname{sym}\nabla V|^2
-\frac12\int\phi\,|\nabla\times V|^2
=
\int V\otimes V:\nabla^2\phi.
}\tag{2}
\]
Indeed, pointwise
\[
|\operatorname{sym}A|^2-\frac12|\operatorname{curl}V|^2
=\operatorname{tr}(A^2),\qquad A=\nabla V,
\]
and integration by parts twice gives
\[
\int\phi\,\partial_jV_i\,\partial_iV_j
=\int V_iV_j\,\partial_{ij}\phi.
\]
Applying (2) to \(V=W\) and then to each \(V=\partial_kW\), which is also divergence-free, gives
\[
\boxed{
\Sigma_\alpha-\frac12E_\alpha
=K_{0,\alpha}:=\int W\otimes W:\nabla^2\phi_\alpha,
}\tag{3}
\]
\[
\boxed{
D_{S,\alpha}-\frac12D_\alpha
=K_{1,\alpha}:=
\sum_{k=1}^3\int
\partial_kW\otimes\partial_kW:\nabla^2\phi_\alpha.
}\tag{4}
\]

## 3. Explicit beta-function tail remainders

The tangential and radial eigenvalues of \(\nabla^2\phi_\alpha\) show
\[
\|\nabla^2\phi_\alpha(y)\|_{\rm op}
\le \frac{\alpha\phi_\alpha(y)}{1+r^2}.
\tag{5}
\]
For the radial eigenvalue, the only extra factor is
\(\left|1-(1-\alpha)r^2\right|/(1+r^2)\le1\).

Using \((1+r)^2\ge1+r^2\), (1) and (5) imply
\[
|K_{0,\alpha}|
\le \alpha C_W^2\int_{\mathbb R^3}(1+r^2)^{\alpha/2-2}\,dy
=:\kappa_{0,\alpha},
\]
\[
\boxed{
\kappa_{0,\alpha}
=2\pi\alpha C_W^2
B\!\left(\frac32,\frac{1-\alpha}{2}\right).
}\tag{6}
\]
Likewise,
\[
|K_{1,\alpha}|
\le \alpha C_1^2\int_{\mathbb R^3}(1+r^2)^{\alpha/2-3}\,dy
=:\kappa_{1,\alpha},
\]
\[
\boxed{
\kappa_{1,\alpha}
=2\pi\alpha C_1^2
B\!\left(\frac32,\frac{3-\alpha}{2}\right).
}\tag{7}
\]
Consequently,
\[
\Sigma_\alpha\le\frac12E_\alpha+\kappa_{0,\alpha},
\qquad
D_{S,\alpha}\le\frac12D_\alpha+\kappa_{1,\alpha}.
\tag{8}
\]
The beta integrals must be enclosed with outward-rounded arithmetic in a computer-assisted proof.

## 4. Close the weighted Talenti inequality

Set
\[
Z_\alpha=\int|\nabla(\sqrt{\phi_\alpha}S)|^2,\qquad
L_\alpha=\int\phi_\alpha|S|^3.
\]
The sharp three-dimensional Sobolev constant
\[
C_T=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}
\]
and Kato's inequality give
\[
L_\alpha\le C_T^{3/2}\Sigma_\alpha^{3/4}Z_\alpha^{3/4}.
\tag{9}
\]
Since
\[
|\nabla\log\phi_\alpha|^2
=\frac{\alpha^2r^2}{(1+r^2)^2}\le\frac{\alpha^2}{4},
\]
\[
Z_\alpha\le2D_{S,\alpha}+\frac{\alpha^2}{8}\Sigma_\alpha.
\]
Using (8),
\[
\boxed{
L_\alpha\le C_T^{3/2}
\left(\frac12E_\alpha+\kappa_{0,\alpha}\right)^{3/4}
\left(
D_\alpha+2\kappa_{1,\alpha}
+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_{0,\alpha}
\right)^{3/4}.
}\tag{10}
\]

## 5. Closed peak inequality

For the approximate backward-profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla W+W)+\nabla q=\mathcal R,
\]
let \(s_*\) maximize the periodic weighted enstrophy \(E_\alpha(s)\), and define
\[
r_\alpha(s_*)=\int\phi_\alpha
(\nabla\times\mathcal R)\cdot\Omega,\qquad
\rho_\alpha=\frac{|r_\alpha(s_*)|}{E_\alpha(s_*)}.
\]
The weighted enstrophy identity gives
\[
\int\phi_\alpha\Omega\cdot S\Omega
\ge\nu D_\alpha+(\gamma_\alpha-\rho_\alpha)E_\alpha,
\]
where
\[
\gamma_\alpha=\frac{1-\alpha}{4}
-\frac{3\nu\alpha}{2}-\frac{C_W\alpha}{2}.
\]
Combine this with the weighted Betchov identity and its defect bound from
WEIGHTED_BETCHOV_IDENTITY_TAIL_DEFECT.md, then use (8) and (10). At \(s_*\), every such profile must satisfy
\[
\boxed{
\begin{aligned}
\frac34\left[\nu D_\alpha+
(\gamma_\alpha-\rho_\alpha)E_\alpha\right]
\le{}&
C_*
\left(\frac12E_\alpha+\kappa_{0,\alpha}\right)^{3/4}\\
&\times
\left(D_\alpha+2\kappa_{1,\alpha}
+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_{0,\alpha}\right)^{3/4}\\
&+\frac32\alpha C_W(E_\alpha+\kappa_{0,\alpha}),
\end{aligned}
}\tag{11}
\]
with
\[
C_*=\frac{C_T^{3/2}}{\sqrt6}
=\frac{\sqrt2}{3^{5/4}\pi}.
\]
This is now a closed scalar necessary inequality in weighted enstrophy,
weighted vorticity dissipation, the two tail constants, viscosity, weight
exponent, and residual pairing. It eliminates the separate weighted strain
energy and weighted strain-gradient unknowns.

For exact profiles, \(\rho_\alpha=0\). A simple sufficient condition for
\(\gamma_\alpha>0\) is
\[
0<\alpha<\frac{1}{1+6\nu+2C_W}.
\]
The stronger condition \(\gamma_\alpha-\rho_\alpha>2\alpha C_W\) makes the
coefficient of \(E_\alpha\) remain positive after moving the Betchov defect
term to the left.

## 6. Optional elimination of the dissipation variable

Write
\[
A_0=\frac12E_\alpha+\kappa_{0,\alpha},\quad
B_0=2\kappa_{1,\alpha}+\frac{\alpha^2}{16}E_\alpha
+\frac{\alpha^2}{8}\kappa_{0,\alpha},
\]
\[
K_0=\frac32\alpha C_W(E_\alpha+\kappa_{0,\alpha})
-\frac34(\gamma_\alpha-\rho_\alpha)E_\alpha.
\]
Then (11) is equivalent to
\[
F(D_\alpha):=
C_*A_0^{3/4}(D_\alpha+B_0)^{3/4}
-\frac34\nu D_\alpha+K_0\ge0.
\tag{12}
\]
The function is concave on \(D_\alpha\ge0\). Its unconstrained stationary
point is
\[
D_{\rm stat}=Q-B_0,\qquad
Q=\frac{C_*^4A_0^3}{\nu^4}
=\frac{4A_0^3}{243\pi^4\nu^4}.
\]
Thus its maximum over \(D_\alpha\ge0\) is
\[
\boxed{
F_{\max}=
\begin{cases}
C_*A_0^{3/4}B_0^{3/4}+K_0,&Q\le B_0,\\[2mm]
\frac14\nu Q+\frac34\nu B_0+K_0,&Q>B_0.
\end{cases}
}\tag{13}
\]
A necessary condition is \(F_{\max}\ge0\). If a validated interval
calculation gives \(F_{\max}<0\), the candidate profile is excluded without
needing a separate value of \(D_\alpha\).

## 7. Scope and next proof obligations

- (2)–(4) are exact identities for smooth divergence-free fields.
- (6)–(8) require the additional uniform tail constants \(C_W,C_1\).
  The profile theorem must actually provide these bounds; smoothness and
  \(W=O(1/r)\) alone do not imply the derivative tail bound.
- (11)–(13) are necessary conditions, not sufficient conditions and not a
  blow-up construction.
- The beta functions, residual pairing, spatial tails, and time-periodic
  maximum must be certified with outward-rounded bounds.
- The next concrete target is to evaluate (13) on an independently
  reconstructed profile or certificate enclosure. No scale-independent
  low-frequency spectral gap is claimed here.
