# Sharp spherical coarea constant in the DSS weighted-vorticity tail estimate

**Date:** 2026-12-05  
**Status:** sharp geometric inequality plus a conditional necessary profile bound. Not a blow-up construction.  
**Related work:** the weighted vorticity/enstrophy programme in [PR #195](https://github.com/MatthewUtzig/navier-stokes/pull/195). This note restates the needed identity so it is independently readable.

## 1. Sharp mean-zero Sobolev-Poincare inequality on the unit sphere

For every \(f\in W^{1,1}(\mathbb S^2)\), with \(\bar f=(4\pi)^{-1}\int_{\mathbb S^2}f\,d\sigma\),
\[
\boxed{\quad
\|f-\bar f\|_{L^2(\mathbb S^2)}
\leq \frac{1}{2\sqrt\pi}
\|\nabla_{\mathbb S^2}f\|_{L^1(\mathbb S^2)}.
\quad}
\tag{1}
\]
The constant is optimal.

**Proof.** For a finite-perimeter set \(E\subset\mathbb S^2\), write \(a=|E|\). Spherical isoperimetry gives
\[
P(E)^2\geq a(4\pi-a).
\]
A direct calculation gives
\[
\left\|\mathbf1_E-\frac{a}{4\pi}\right\|_2^2
=\frac{a(4\pi-a)}{4\pi},
\]
so
\[
\left\|\mathbf1_E-\frac{a}{4\pi}\right\|_2
\leq\frac{P(E)}{2\sqrt\pi}.
\tag{2}
\]
For \(E_t=\{f>t\}\), the centered layer-cake identity is
\[
f-\bar f=\int_{-\infty}^{\infty}
\left(\mathbf1_{E_t}-\frac{|E_t|}{4\pi}\right)\,dt.
\]
Minkowski's integral inequality, (2), and coarea yield
\[
\begin{aligned}
\|f-\bar f\|_2
&\leq\int_{-\infty}^{\infty}
\left\|\mathbf1_{E_t}-\frac{|E_t|}{4\pi}\right\|_2\,dt\\
&\leq\frac1{2\sqrt\pi}\int_{-\infty}^{\infty}P(E_t)\,dt
=\frac1{2\sqrt\pi}\|\nabla_{\mathbb S^2}f\|_1.
\end{aligned}
\]
Approximation extends the result to \(W^{1,1}\). Geodesic-cap indicators attain equality in the BV limit, proving optimality. \(\square\)

## 2. Angular-flux cancellation

Let \(W(s,y)\) be a smooth divergence-free backward discretely self-similar profile, \(\Omega=\nabla\times W\), \(S=(\nabla W+\nabla W^\top)/2\), and
\[
C_W=\sup_{s,y}|y|\,|W(s,y)|<\infty.
\]
For every radius \(r>0\), incompressibility implies
\[
\int_{\mathbb S^2}W_r(s,r,\theta)\,d\sigma=0.
\]
Hence, with \(f=|\Omega|^2\),
\[
\int_{\mathbb S^2}W_r|\Omega|^2\,d\sigma
=\int_{\mathbb S^2}W_r(f-\bar f)\,d\sigma.
\]
Using (1), Cauchy-Schwarz, \(\|W_r\|_2\leq2\sqrt\pi C_W/r\), and
\[
\|\nabla_{\mathbb S^2}|\Omega|^2\|_1
\leq2\|\Omega\|_2\|\nabla_{\mathbb S^2}\Omega\|_2
\leq2r\|\Omega\|_2\|\nabla\Omega\|_2,
\]
gives
\[
\left|\int_{\mathbb S^2}W_r|\Omega|^2\,d\sigma\right|
\leq2C_W\|\Omega\|_2\|\nabla\Omega\|_2.
\tag{3}
\]
The factors \(r^{-1}\) and \(r\) cancel.

## 3. Weighted enstrophy identity and improved tail constant

For \(0<\alpha<1\), set \(w_\alpha=|y|^{-\alpha}\), and define period-averaged moments
\[
\begin{aligned}
\mathcal T_\alpha&=\overline{\int w_\alpha\,\Omega\cdot S\Omega\,dy},&
\mathcal B_\alpha&=\overline{\int w_\alpha|\Omega|^2\,dy},\\
\mathcal A_\alpha&=\overline{\int w_\alpha|\nabla\Omega|^2\,dy},&
\mathcal E_\alpha&=\overline{\int w_\alpha|y|^{-2}|\Omega|^2\,dy},\\
\mathcal J_\alpha&=\overline{\int w_\alpha
\frac{y\cdot W}{|y|^2}|\Omega|^2\,dy}.
\end{aligned}
\]
Under the smoothness, decay, integrability and vanishing-boundary-flux assumptions required for the weighted vorticity integration by parts, the exact profile identity is
\[
\mathcal T_\alpha
=\frac{1+\alpha}{4}\mathcal B_\alpha
+\nu\mathcal A_\alpha
+\frac{\nu\alpha(1-\alpha)}2\mathcal E_\alpha
+\frac{\alpha}{2}\mathcal J_\alpha.
\tag{4}
\]
Applying (3), then radial and period Cauchy-Schwarz, gives
\[
|\mathcal J_\alpha|
\leq2C_W\sqrt{\mathcal E_\alpha\mathcal A_\alpha}.
\tag{5}
\]
Thus
\[
\mathcal T_\alpha\geq
\frac{1+\alpha}{4}\mathcal B_\alpha
+\nu\mathcal A_\alpha
+\frac{\nu\alpha(1-\alpha)}2\mathcal E_\alpha
-\alpha C_W\sqrt{\mathcal A_\alpha\mathcal E_\alpha}.
\]
The last three terms are a nonnegative quadratic form whenever
\[
C_W^2\leq2\nu^2\frac{1-\alpha}{\alpha}.
\]
For any finite \(C_W>0\), choose
\[
\alpha_*=\frac{2\nu^2}{2\nu^2+C_W^2}.
\]
Since \(\mathcal T_{\alpha_*}\leq G_S\mathcal B_{\alpha_*}\), where
\(G_S=\sup_{s,y}\|S(s,y)\|_{\rm op}\), we obtain
\[
\boxed{\quad
G_S\geq\frac14+\frac{\nu^2}{4\nu^2+2C_W^2}.
\quad}
\tag{6}
\]
Equivalently, if \(1/4<G_S<1/2\),
\[
\boxed{\quad
C_W^2\geq2\nu^2
\frac{1/2-G_S}{G_S-1/4}.
\quad}
\tag{7}
\]

## 4. Improvement and use in certificate auditing

The previous conservative sphere estimate \(C_{\mathbb S^2}\leq1/\sqrt{2\pi}\) gave \(K_{\mathbb S^2}\leq2\sqrt2\) and the weaker correction
\[
G_S\geq\frac14+\frac{\nu^2}{4(\nu^2+C_W^2)}.
\]
The sharp coarea constant gives \(K_{\mathbb S^2}=2\), hence (6), whose correction is strictly larger for every \(C_W>0\).

For a candidate profile, suppose rigorous global upper bounds \(G_S\leq G_S^+\) and \(C_W\leq C_W^+\) have been certified over the full similarity period and spatial domain, including the far-field tail. The candidate is excluded if
\[
G_S^+<
\frac14+\frac{\nu^2}{4\nu^2+2(C_W^+)^2}.
\]
Finite-grid maxima without validated interpolation and tail bounds are insufficient.

## 5. Scope and verification

The sharp sphere inequality is unconditional. The Navier-Stokes consequence is conditional on the profile class and the exact weighted enstrophy identity (4). It is a necessary condition, not a profile construction, not a verification of the Alpöge–Buckmaster certificate, and not a blow-up theorem.

The accompanying checker uses exact rational arithmetic to verify the constant propagation, optimized \(\alpha_*\), the inverse inequality, and strict improvement over the previous conservative bound. It does not prove spherical isoperimetry, coarea, or the PDE identity.