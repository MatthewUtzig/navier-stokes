# NS-07-S15: one-sided compressive-strain budget for Leray–Hopf DSS shadowing

**Date:** 2026-12-06  
**Status:** conditional relative-energy refinement; evidence level R1.  
**Related work:** NS-07-S13 physical forcing residual; NS-07-S14 energy-shadowing window (open PR #956 at the time of this note).

## 1. Setup and hypotheses

Let \(U_p(s,y)\) be a smooth, divergence-free comparison field in similarity variables, and let \(v(s,y)\) be the difference between an unforced Leray–Hopf solution and \(U_p\). Assume the standard relative-energy inequality is valid for this smooth comparison field. Assume the similarity perturbation equation has residual \(F_p=F_{2,p}+F_{-1,p}\), with
\[
F_{2,p}(s)\in L^2(\mathbb R^3),\qquad
F_{-1,p}(s)\in \dot H^{-1}(\mathbb R^3).
\]
Write
\[
Y_p(s)=\|v(s)\|_2^2,\qquad
D_p(s)=\|\nabla v(s)\|_2^2.
\]
For the displayed zero-initial-error shadowing bound below, assume \(v(0)=0\), equivalently \(Y_p(0)=0\). For nonzero initial error, the integrating-factor estimates retain the corresponding \(e^{A_p(S)}Y_p(0)\) contribution.
The comparison field is divergence-free, so its strain
\[
S_p(s,y)=\frac{\nabla U_p(s,y)+\nabla U_p(s,y)^\top}{2}
\]
is symmetric and trace-free.

This note refines the full-gradient estimate used in the NS-07-S14 shadowing calculation. It does not assume uniqueness of arbitrary three-dimensional weak solutions.

## 2. Exact strain reduction and the correct sign

The similarity perturbation equation contains the terms
\[
\frac12(v+y\cdot\nabla v),\quad
U_p\cdot\nabla v,\quad
v\cdot\nabla U_p,\quad
v\cdot\nabla v.
\]
In the \(L^2\) pairing with \(v\), the \(U_p\)-transport and self-transport terms vanish by incompressibility. The similarity drift contributes
\[
\int v\cdot\frac12(v+y\cdot\nabla v)\,dy
=-\frac14\|v\|_2^2.
\]
Moreover, pointwise,
\[
v^\top(\nabla U_p)v=v^\top S_pv,
\]
because the antisymmetric part of \(\nabla U_p\) has zero quadratic form.

The dangerous contribution on the right side of the energy inequality is therefore
\[
-\int_{\mathbb R^3}v^\top S_pv\,dy.
\]
It is controlled by the largest *compressive* eigenvalue magnitude, not by the largest extensional eigenvalue. Define
\[
\Lambda_-(s)=
\operatorname*{ess\,sup}_{y\in\mathbb R^3}
\bigl(-\lambda_{\min}(S_p(s,y))\bigr)_+.
\]
Then
\[
-\int v^\top S_pv\,dy
\le \Lambda_-(s)\|v\|_2^2.
\]
Consequently, for every \(\varepsilon>0\), the relative-energy inequality and Young's inequality give
\[
\frac12Y_p'(s)+\frac{\nu}{2}D_p(s)
\le
\left(\frac14+\Lambda_-(s)+\varepsilon\right)Y_p(s)
+\frac{1}{4\varepsilon}\|F_{2,p}(s)\|_2^2
+\frac{1}{2\nu}\|F_{-1,p}(s)\|_{\dot H^{-1}}^2.
\tag{1}
\]
Equivalently,
\[
Y_p'(s)+\nu D_p(s)
\le a_p(s)Y_p(s)+g_p(s),
\tag{2}
\]
where
\[
a_p(s)=\frac12+2\Lambda_-(s)+2\varepsilon,
\qquad
g_p(s)=\frac{1}{2\varepsilon}\|F_{2,p}(s)\|_2^2
+\frac1\nu\|F_{-1,p}(s)\|_{\dot H^{-1}}^2.
\]

## 3. Sharp trace-free strain bound

For every symmetric trace-free \(3\times3\) matrix \(S\),
\[
\boxed{
-\lambda_{\min}(S)\le\sqrt{\frac23}\,\|S\|_F.
}
\tag{3}
\]
To prove this, write the eigenvalues as \((-b,\lambda_2,\lambda_3)\), where \(b\ge0\) and \(\lambda_2+\lambda_3=b\). Then
\[
\lambda_2^2+\lambda_3^2\ge\frac{(\lambda_2+\lambda_3)^2}{2}
=\frac{b^2}{2},
\]
so \(\|S\|_F^2\ge3b^2/2\). Equality holds exactly when the other two eigenvalues are both \(b/2\). Since symmetrization is an orthogonal projection in Frobenius norm,
\[
\Lambda_-(s)
\le\sqrt{\frac23}\,\|S_p(s)\|_{L^\infty_F}
\le\sqrt{\frac23}\,\|\nabla U_p(s)\|_{L^\infty_F}.
\tag{4}
\]
Thus, if the gradient bound in the S14 setup is understood in Frobenius norm, its coefficient can be sharpened by the sharp factor \(\sqrt{2/3}\). If a different matrix norm is used, (2) with the exact \(\Lambda_-\) remains the norm-independent statement; no factor improvement should be claimed without fixing that convention.

### 3.1 Finite-\(q\) compressive-strain alternative

The \(L^\infty\) coefficient is not necessary when the compressive strain is controlled in a finite \(L^q\) space. Let \(3/2<q<\infty\), set
\[
\theta=\frac{3}{2q}\in(0,1),\qquad r=\frac{2q}{q-1},
\]
and write \(\sigma_-(s,y)=(-\lambda_{\min}(S_p(s,y)))_+\). Since
\[
\frac1r=\frac{1-\theta}{2}+\frac{\theta}{6},
\]
Hölder, interpolation, and Sobolev give
\[
-\int v^\top S_pv
\le \|\sigma_-(s)\|_q\|v\|_r^2
\le C_S^{2\theta}\|\sigma_-(s)\|_qY_p^{1-\theta}D_p^\theta,
\]
where \(\|v\|_6\le C_S\|\nabla v\|_2\). Weighted Young, reserving \(\nu/4\) of the diffusion for this term, yields
\[
C_S^{2\theta}\|\sigma_-\|_qY_p^{1-\theta}D_p^\theta
\le \frac{\nu}{4}D_p+
C_q\nu^{-3/(2q-3)}
\|\sigma_-\|_q^{2q/(2q-3)}Y_p,
\]
with
\[
C_q=(1-\theta)(4\theta)^{\theta/(1-\theta)}
C_S^{2\theta/(1-\theta)}.
\]
Absorbing the \(F_{-1,p}\) pairing with a second \(\nu/4\) diffusion budget gives the alternative estimate
\[
\frac12Y_p'+\frac{\nu}{2}D_p
\le \left(\frac14+\varepsilon+
C_q\nu^{-3/(2q-3)}\|\sigma_-\|_q^{2q/(2q-3)}\right)Y_p
+\frac{1}{4\varepsilon}\|F_{2,p}\|_2^2
+\frac1\nu\|F_{-1,p}\|_{\dot H^{-1}}^2.
\tag{4a}
\]
Equivalently, use
\[
a_{p,q}(s)=\frac12+2\varepsilon+
2C_q\nu^{-3/(2q-3)}\|\sigma_-(s)\|_q^{2q/(2q-3)},
\quad
g_{p,q}(s)=\frac{1}{2\varepsilon}\|F_{2,p}\|_2^2+
\frac2\nu\|F_{-1,p}\|_{\dot H^{-1}}^2
\]
in (2) and the subsequent Gronwall/physical-energy arguments.

For \(q=2\), \(\theta=3/4\), \(r=4\), and the growth term is \(C_2\nu^{-3}\|\sigma_-\|_2^4Y_p\). The sharp trace-free estimate (3) implies
\[
\|\sigma_-\|_2\le\sqrt{\frac23}\|S_p\|_{L^2_F}
\le\sqrt{\frac23}\|\nabla U_p\|_{L^2_F},
\]
so finite enstrophy of the comparison field suffices for this coefficient to be finite; no \(L^\infty\) strain assumption is needed. At the critical endpoint \(q=3/2\), interpolation has \(\theta=1\) and gives
\[
-\int v^\top S_pv\le C_S^2\|\sigma_-\|_{3/2}D_p.
\]
Thus \(C_S^2\|\sigma_-\|_{3/2}\le\nu/4\) is a sufficient critical smallness condition for direct absorption. The \(q=\infty\) endpoint is the original \(\Lambda_-\) estimate. These are alternative conditional estimates; no profile-specific \(L^q\) bound or critical smallness is asserted.

## 4. Time-dependent Gronwall estimate

Let
\[
A_p(s)=\int_0^s a_p(\sigma)\,d\sigma.
\]
Multiplying (2) by \(e^{-A_p(s)}\) and integrating from \(0\) to \(S\), with \(Y_p(0)=0\), yields
\[
e^{-A_p(S)}Y_p(S)
+\nu\int_0^S e^{-A_p(s)}D_p(s)\,ds
\le
\int_0^S e^{-A_p(s)}g_p(s)\,ds.
\tag{5}
\]
Because \(a_p(s)>0\), this implies
\[
Y_p(S)+\nu\int_0^S D_p(s)\,ds
\le
e^{A_p(S)}G_p,
\qquad
G_p:=\int_0^\infty g_p(s)\,ds,
\tag{6}
\]
whenever \(G_p<\infty\).

For the S13/S14 forcing budget, \(G_p=O(R_p^{-1})\). Hence any similarity-time window \(S_p\) satisfying, for some \(\alpha>0\),
\[
A_p(S_p)\le(1-\alpha)\log(R_p/r_0)+O(1)
\tag{7}
\]
gives
\[
\sup_{0\le s\le S_p}Y_p(s)
+\nu\int_0^{S_p}D_p(s)\,ds
=O(R_p^{-\alpha}).
\tag{8}
\]
This is the time-dependent compressive-strain version of the S14 logarithmic shadowing window. It can be strictly sharper than replacing \(\Lambda_-(s)\) by a global supremum, because it retains the actual accumulated compression along the comparison profile.

If \(\Lambda_-(s)\le K_-\) uniformly, then
\[
A_p(s)\le\left(\frac12+2K_-+2\varepsilon\right)s,
\]
and the S14 window is recovered with \(K_-\) in place of the full-gradient bound \(K\).

## 5. Physical-energy reweighting

The similarity \(L^2\) norm contains a universal scaling drift. With \(\tau=T-t=Te^{-s}\), \(y=x/\sqrt{\tau}\), \(t(S)=T(1-e^{-S})\), and physical perturbation
\[
w(t,x)=\tau^{-1/2}v\!\left(s,\frac{x}{\sqrt{\tau}}\right),
\]
the physical energy and dissipation satisfy the exact identities
\[
\|w(t)\|_{L^2_x}^2=T^{1/2}e^{-s/2}Y_p(s),
\qquad
\int_0^{t(S)}\|\nabla_x w(t)\|_{L^2_x}^2\,dt
=T^{1/2}\int_0^S e^{-s/2}D_p(s)\,ds.
\]
Set \(Z_p(s)=e^{-s/2}Y_p(s)\), so the physical energy is \(T^{1/2}Z_p(s)\). Subtracting the similarity drift from (2) gives
\[
Z_p'(s)+\nu e^{-s/2}D_p(s)
\le \widetilde a_p(s)Z_p(s)+e^{-s/2}g_p(s),
\qquad
\widetilde a_p(s)=2\Lambda_-(s)+2\varepsilon.
\tag{9}
\]
Let
\[
\widetilde A_p(s)=\int_0^s\widetilde a_p(\sigma)\,d\sigma,
\qquad
\widetilde G_p=\int_0^\infty e^{-\sigma/2}g_p(\sigma)\,d\sigma
\le G_p.
\]
The same integrating-factor argument yields the physical-energy estimate
\[
Z_p(S)+\nu\int_0^S e^{-s/2}D_p(s)\,ds
\le e^{\widetilde A_p(S)}\widetilde G_p.
\tag{10}
\]
Thus condition (7) can be replaced, for physical \(L^2\) shadowing, by
\[
\widetilde A_p(S_p)\le(1-\alpha)\log(R_p/r_0)+O(1).
\tag{11}
\]
This removes the universal \(1/2\) similarity-drift contribution from the growth exponent. Under a uniform compressive-strain bound \(\Lambda_-\le K_-\), the physical-energy exponent is \(2K_-+2\varepsilon\), rather than \(1/2+2K_-+2\varepsilon\). The actual compressive strain remains; this reweighting does not remove instability caused by the comparison profile.

## 6. Sign check: why the minimum eigenvalue matters

Take
\[
S=\operatorname{diag}(-2,1,1),\qquad v=(1,0,0).
\]
Then
\[
-v^\top Sv=2,\qquad \lambda_{\max}(S)=1,\qquad
-\lambda_{\min}(S)=2.
\]
A bound using \(\lambda_{\max}(S)\) would therefore be false by a factor of two. The correct one-sided coefficient is the magnitude of the most negative strain eigenvalue. The exact-rational checker includes this witness.

## 7. What this result does not prove

This is a conditional relative-energy estimate. It assumes the smooth comparison-field relative-energy inequality and the stated forcing decomposition. The estimate does not establish a profile-specific bound on the accumulated compressive strain \(A_p(S_p)\), does not control \(s\to\infty\), and does not construct an exact unforced solution with a singularity. Even with \(G_p\to0\), a linearly growing \(A_p\) yields only a finite, logarithmically expanding shadowing window.

The next missing implication is a profile-specific estimate on the accumulated compressive strain, or a spectral/stable-manifold estimate that controls the unstable perturbation directions beyond the elementary energy inequality. No blow-up theorem is claimed.
