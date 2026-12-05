# L2 pressure-gradient closure for a fixed-physical-radius solenoidal cutoff

**Date:** 2026-12-05
**Classification:** conditional analytic estimate with exact-rational scaling regressions.
**Relation:** completes the nonlocal pressure-gradient estimate left open in the fixed-physical-cutoff note associated with PR #726.

## 1. Setup and a canonical radial-gauge potential

Work on the exterior region \(r=|y|\geq R_0>0\). Let \(W\) be divergence-free and satisfy
\[
|W(y)|\leq M_0 r^{-1},\qquad |\nabla W(y)|\leq M_1 r^{-2}.
\]
Let \(A\) be a vector potential with \(\nabla\times A=W\), and assume
\[
|A(y)|\leq A_0,\qquad |\nabla A(y)|\leq A_1 r^{-1}.
\]
The potential is fixed before cutting off; arbitrary gauge changes are not silently identified.

For an exactly homogeneous tail \(W(\lambda y)=\lambda^{-1}W(y)\), a natural gauge is
\[
\boxed{A(y)=-y\times W(y).}
\]
Indeed, using \(\nabla\cdot W=0\), \(\nabla\cdot y=3\), \((W\cdot\nabla)y=W\), and \((y\cdot\nabla)W=-W\),
\[
\nabla\times(y\times W)
=y\,\nabla\cdot W-W\,\nabla\cdot y+(W\cdot\nabla)y-(y\cdot\nabla)W=-W.
\]
Hence \(\nabla\times A=W\). Also \(y\cdot A=0\) and \(A\) is homogeneous of degree zero. It is the unique degree-zero tangential potential in this radial gauge: the difference of two such potentials is a degree-zero curl-free gradient, and tangentiality forces its degree-one scalar potential to vanish.

## 2. Exact solenoidal cutoff and annular bounds

Choose \(\chi\in C^2([0,\infty))\) with \(\chi=1\) on \([0,1]\), \(\chi=0\) on \([2,\infty)\), and
\[
c_1=\|\chi'\|_\infty,\qquad c_2=\|\chi''\|_\infty.
\]
For \(R\geq R_0\), define
\[
\chi_R(y)=\chi(r/R),\qquad U_R=\nabla\times(\chi_R A).
\]
Then \(\nabla\cdot U_R=0\), \(U_R=W\) for \(r\leq R\), and \(U_R=0\) for \(r\geq2R\). The exact product identity is
\[
\boxed{U_R=\chi_R W+\nabla\chi_R\times A.}
\]
For the homogeneous radial gauge \(A=-y\times W\), this becomes
\[
\boxed{U_R=\chi(r/R)W+\frac rR\chi'(r/R)W_\perp, \qquad
W_\perp=W-(W\cdot e_r)e_r.}
\]
Thus the annular correction is explicit and remains of the same \(R^{-1}\) order as the tail.

On \(R\leq r\leq2R\), set
\[
C_U=M_0+c_1A_0,\qquad
C_{\nabla U}=M_1+c_1M_0+(c_1+c_2)A_0+c_1A_1.
\]
Since \(|\nabla\chi_R|\leq c_1/R\) and
\(|D^2\chi_R|\leq(c_1+c_2)/R^2\), the product rule gives
\[
|U_R|\leq C_U R^{-1},\qquad
|\nabla U_R|\leq C_{\nabla U}R^{-2}.
\]
## 3. The pressure operator is bounded by one derivative of the stress

Let
\[
D_R=U_R\otimes U_R-W\otimes W.
\]
It vanishes on \(r<R\). Define the pressure difference using the same whole-space Leray pressure normalization for both fields:
\[
-\Delta\delta p_R=\partial_i\partial_j(D_R)_{ij}.
\]
For \(\xi\ne0\), with \(e=\xi/|\xi|\),
\[
\widehat{\delta p_R}(\xi)
=-e_i e_j\widehat{(D_R)_{ij}}(\xi),\qquad
\widehat{\nabla\delta p_R}(\xi)
=-i\xi\,e_i e_j\widehat{(D_R)_{ij}}(\xi).
\]
The Frobenius norm of \(e\otimes e\) is one, so Cauchy--Schwarz gives
\[
|e_i e_j\widehat{(D_R)_{ij}}|^2
\leq|\widehat D_R|_F^2.
\]
Consequently, by Plancherel,
\[
\boxed{\|\nabla\delta p_R\|_{L^2(\mathbb R^3)}
\leq\|\nabla D_R\|_{L^2(\mathbb R^3;F)}.}
\tag{1}
\]
The constant one is sharp (equality is attained by a rank-one tensor parallel to \(e\)). This is the key nonlocal step: pressure-gradient control is an order-one Fourier multiplier applied to the stress, and therefore needs only one \(L^2\) derivative of the stress.

## 4. Explicit \(R^{-3/2}\) pressure-gradient estimate

On the annulus,
\[
|\nabla D_R|_F
\leq2|U_R||\nabla U_R|_F+2|W||\nabla W|_F
\leq C_D R^{-3},
\quad C_D=2(C_UC_{\nabla U}+M_0M_1).
\]
For \(r\geq2R\), \(D_R=-W\otimes W\), hence
\[
|\nabla D_R|_F\leq2M_0M_1r^{-3}.
\]
The annulus volume and exterior radial integral are
\[
|B_{2R}\setminus B_R|=\frac{28\pi}{3}R^3,\qquad
\int_{2R}^{\infty}r^{-4}\,dr=\frac1{24R^3}.
\]
Therefore
\[
\|\nabla D_R\|_2^2
\leq R^{-3}\left(\frac{28\pi}{3}C_D^2+
\frac{2\pi}{3}M_0^2M_1^2\right).
\]
Combining with (1),
\[
\boxed{
\|\nabla(p[U_R]-p[W])\|_2
\leq
\left(\frac{28\pi}{3}C_D^2+
\frac{2\pi}{3}M_0^2M_1^2\right)^{1/2}R^{-3/2}.
}
\tag{2}
\]
This is the same \(R^{-3/2}\) scale as the local annular \(O(R^{-3})\) residual over a volume \(O(R^3)\). No profile-specific STF coefficient needs to be evaluated to obtain (2).
## 5. Stronger pointwise estimate in the interior core

The stress difference obeys
\[
|D_R(y)|_F\leq C_{D,0}r^{-2}\mathbf 1_{\{r\geq R\}},
\qquad C_{D,0}=4C_U^2+M_0^2.
\]
For \(G(y)=(4\pi|y|)^{-1}\), the third derivative satisfies
\[
\|D^3G(z)\|_{\mathrm{trilinear}}\leq\frac6{\pi}|z|^{-4}.
\]
For a fixed first argument, the remaining symmetric matrix has Frobenius norm at most \(\sqrt3\) times this operator norm. Thus, if \(|x|\leq\theta R\) with \(0\leq\theta<1\),
\[
\begin{aligned}
|\nabla\delta p_R(x)|
&\leq\frac{6\sqrt3}{\pi}C_{D,0}
\int_{|y|\geq R}|x-y|^{-4}|y|^{-2}\,dy\\
&\leq\frac{6\sqrt3}{\pi}C_{D,0}(1-\theta)^{-4}
4\pi\int_R^\infty r^{-4}\,dr.
\end{aligned}
\]
Hence
\[
\boxed{
\sup_{|x|\leq\theta R}|\nabla\delta p_R(x)|
\leq8\sqrt3\,C_{D,0}(1-\theta)^{-4}R^{-3}.
}
\tag{3}
\]
The pressure correction is therefore pointwise small in every fixed-fraction interior core, not merely small in global \(L^2\).

## 6. Consequence, scope, and remaining obligations

For the fixed-physical-radius construction \(R(s)=Le^{s/2}\), the similarity-drift cancellation from the companion cutoff identity is unchanged. Equations (2)--(3) supply the previously missing pressure-gradient estimate, conditional on the stated tail and potential bounds. In particular, the nonlocal pressure term is not larger than the local cutoff residual in the global \(L^2\) norm.

If one additionally assumes the corresponding second-derivative tail bounds on \(W\) and a \(C^3\) potential/cutoff, then the diffusion and nonlinear stress defects also have \(L^2\) size \(O(R^{-3/2})\). With the same pressure normalization and an exterior profile solving its stationary similarity equation, this gives an \(O(R^{-3/2})\) exterior profile-equation residual. It is still only an approximate-profile estimate.

This does **not** construct the exterior profile, regularize a possible singular inner core, prove a stability/perturbation theorem, produce smooth finite-energy initial data, or establish blow-up. The far-field pressure multipole coefficients remain meaningful matching data in other norms; the result here is specifically a pressure-gradient residual bound.

## 7. Reproducibility

Run:

    python3 -B research/check_dss_fixed_cutoff_pressure_gradient_l2.py
    python3 -B research/test_dss_fixed_cutoff_pressure_gradient_l2.py

The checker verifies the cutoff endpoint algebra, exact annulus/tail factors, pressure-multiplier contraction on rational test tensors, and the \(R^{-3/2}\)/\(R^{-3}\) exponents. The universal Fourier multiplier inequality and the analytic estimates are proved above; finite tests are regression checks, not substitutes for those proofs.
