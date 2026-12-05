# Weighted Betchov identity with an explicit tail defect

**Date:** 2026-12-05  
**Status:** exact kinematic identity plus a conditional weighted peak constraint.  
**Purpose:** combine the weighted vorticity-enstrophy balance with a weighted cubic-strain identity for profiles with the critical velocity tail \(W=O(|y|^{-1})\).

## 1. Setup and integrability

Let \(W(s,y)\) be smooth, divergence-free on \(\mathbb T_P\times\mathbb R^3\), and return after period \(P\) up to an orthogonal isometry. Set
\[
A=\nabla W,\quad S=\tfrac12(A+A^T),\quad
\Omega=\nabla\times W.
\]
Assume uniform spatial decay sufficient for the integrations by parts below; a useful model is
\[
|W|\lesssim (1+r)^{-1},\quad
|\nabla W|\lesssim (1+r)^{-2},\quad
|\nabla^2W|\lesssim (1+r)^{-3}.
\]
For \(0<\alpha<1\), use the radial weight
\[
\phi_\alpha(y)=(1+|y|^2)^{\alpha/2}.
\]
Then the weighted enstrophy, weighted strain energy, weighted cubic strain, and weighted vorticity dissipation are finite under the stated decay. The radial weight is invariant under the orthogonal return.

## 2. Exact weighted Betchov identity

For every smooth positive weight \(\phi\) for which the integrals converge,
\[
\boxed{
\int_{\mathbb R^3}\phi\,\operatorname{tr}(S^3)
+\frac34\int_{\mathbb R^3}\phi\,\Omega\cdot S\Omega
=
\int_{\mathbb R^3}\nabla\phi\cdot
\left(\frac12 W\,\operatorname{tr}(A^2)-A^2W\right).
}\tag{1}
\]
Here \(A_{ij}=\partial_jW_i\), and \(A^2W\) is ordinary matrix multiplication.

### Derivation

The pointwise algebraic decomposition is
\[
\operatorname{tr}(A^3)
=\operatorname{tr}(S^3)+\frac34\Omega\cdot S\Omega.
\tag{2}
\]
For divergence-free \(W\),
\[
\operatorname{tr}(A^3)
=\partial_j(W_iA_{jk}A_{ki})
-W_iA_{jk}\partial_jA_{ki}.
\tag{3}
\]
Let
\[
J_\phi=\int\phi W_iA_{jk}\partial_jA_{ki}.
\]
Integrating by parts in \(i\), using \(\partial_iW_i=0\), and then interchanging the dummy indices \(j,k\), gives
\[
J_\phi
=-\int(W\cdot\nabla\phi)\operatorname{tr}(A^2)-J_\phi,
\]
hence
\[
J_\phi=-\frac12\int(W\cdot\nabla\phi)\operatorname{tr}(A^2).
\tag{4}
\]
Multiplying (3) by \(\phi\), integrating, and using (4) yields
\[
\int\phi\operatorname{tr}(A^3)
=\int\nabla\phi\cdot
\left(\frac12W\operatorname{tr}(A^2)-A^2W\right).
\]
Combining with (2) proves (1). For \(\phi\equiv1\), the right side vanishes and the classical Betchov identity is recovered.

## 3. Explicit defect bound for the critical \(1/r\) tail

For \(\phi_\alpha=(1+r^2)^{\alpha/2}\),
\[
\frac{|\nabla\phi_\alpha|}{\phi_\alpha}
=\frac{\alpha r}{1+r^2}.
\]
If
\[
|W(s,y)|\le \frac{C_W}{1+r}
\]
uniformly in \(s\), then
\[
|\nabla\phi_\alpha|\,|W|
\le \alpha C_W\phi_\alpha
\frac{r}{(1+r^2)(1+r)}
\le \alpha C_W\phi_\alpha.
\]
Since
\[
\left|\frac12W\operatorname{tr}(A^2)-A^2W\right|
\le\frac32|W||A|^2,
\qquad |A|^2=|S|^2+\frac12|\Omega|^2,
\]
(1) implies
\[
\boxed{
\left|
\int\phi_\alpha\operatorname{tr}(S^3)
+\frac34\int\phi_\alpha\Omega\cdot S\Omega
\right|
\le
\frac32\alpha C_W
\left(\Sigma_\alpha+\frac12E_\alpha\right),
}\tag{5}
\]
where
\[
E_\alpha=\int\phi_\alpha|\Omega|^2,\qquad
\Sigma_\alpha=\int\phi_\alpha|S|^2.
\]
The defect is explicit and tends to zero linearly with \(\alpha\) when \(C_W\) is fixed.

## 4. Combine with the weighted enstrophy identity

Consider the approximate backward-profile equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla W+W)+\nabla q=\mathcal R.
\]
Let
\[
D_\alpha=\int\phi_\alpha|\nabla\Omega|^2,\qquad
r_\alpha(s)=\int\phi_\alpha(\nabla\times\mathcal R)\cdot\Omega.
\]
The weighted vorticity-enstrophy identity is
\[
\frac12E_\alpha'
+\nu D_\alpha
+\frac14\int(\phi_\alpha-y\cdot\nabla\phi_\alpha)|\Omega|^2
-\frac{\nu}{2}\int\Delta\phi_\alpha|\Omega|^2
=
\int\phi_\alpha\Omega\cdot S\Omega
+\frac12\int(W\cdot\nabla\phi_\alpha)|\Omega|^2
+r_\alpha.
\tag{6}
\]
For \(0<\alpha<1\),
\[
\phi_\alpha-y\cdot\nabla\phi_\alpha
\ge(1-\alpha)\phi_\alpha,\qquad
\frac{\Delta\phi_\alpha}{\phi_\alpha}\le3\alpha,\qquad
|W\cdot\nabla\phi_\alpha|\le\alpha C_W\phi_\alpha.
\]
At a maximum \(s_*\) of the periodic \(E_\alpha(s)\), \(E_\alpha'(s_*)=0\). Thus
\[
\int\phi_\alpha\Omega\cdot S\Omega
\ge
\nu D_\alpha+\gamma_\alpha E_\alpha-|r_\alpha|,
\tag{7}
\]
with
\[
\boxed{
\gamma_\alpha=\frac{1-\alpha}{4}
-\frac{3\nu\alpha}{2}
-\frac{C_W\alpha}{2}.
}\tag{8}
\]
The coefficient is positive precisely when
\[
0<\alpha<\frac{1}{1+6\nu+2C_W}.
\tag{9}
\]

## 5. Weighted peak cubic-strain constraint

Define
\[
L_\alpha=\int\phi_\alpha|S|^3,\qquad
\rho_\alpha=\frac{|r_\alpha(s_*)|}{E_\alpha(s_*)}
\]
when \(E_\alpha(s_*)>0\). The trace-free symmetric \(3\times3\) inequality
\[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|^3
\]
and (5)–(7) imply the necessary condition
\[
\boxed{
\frac34\left[
\nu D_\alpha+
(\gamma_\alpha-\rho_\alpha)E_\alpha
\right]
\le
\frac1{\sqrt6}L_\alpha
+\frac32\alpha C_W
\left(\Sigma_\alpha+\frac12E_\alpha\right)
}\tag{10}
\]
at \(s_*\). For an exact profile, \(\rho_\alpha=0\). For an approximate profile, a certified residual pairing with \(\rho_\alpha<\gamma_\alpha\) leaves a positive weighted enstrophy/dissipation contribution.

This is a weighted, tail-aware replacement for applying the unweighted Betchov identity directly to a profile whose velocity is not in \(L^2(\mathbb R^3)\).

## 6. Optional weighted Talenti closure

Set
\[
Z_\alpha=\int\left|\nabla(\sqrt{\phi_\alpha}S)\right|^2.
\]
The sharp three-dimensional Sobolev inequality and Kato's inequality give
\[
L_\alpha
\le C_T^{3/2}\Sigma_\alpha^{3/4}Z_\alpha^{3/4},
\qquad
C_T=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Moreover,
\[
Z_\alpha
\le2\int\phi_\alpha|\nabla S|^2
+\frac{\alpha^2}{8}\Sigma_\alpha,
\]
because \(|\nabla\log\phi_\alpha|^2\le\alpha^2/4\). This converts (10) into a testable necessary inequality involving weighted strain energy and its gradient. It does not by itself close those quantities.

## 7. Scope and open gap

- Identity (1) is exact and kinematic; it does not assume the Navier–Stokes profile equation.
- The weighted peak constraint (10) additionally uses the approximate backward-profile equation, the weighted enstrophy identity, and a uniform \(1/r\) velocity bound.
- The weight handles the critical velocity tail while keeping weighted enstrophy finite for \(0<\alpha<1\).
- The explicit defect is controlled by the tail amplitude \(C_W\); if \(C_W\) is large, the admissible \(\alpha\) interval becomes small.
- No scale-independent low-frequency spectral gap follows from this identity alone.
- A remaining task is to obtain independent bounds on \(\Sigma_\alpha\), \(D_\alpha\), and the weighted residual pairing for a concrete candidate profile.
- This is not a profile construction or a finite-time blow-up proof.
