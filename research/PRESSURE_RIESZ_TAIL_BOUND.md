# Canonical Riesz pressure tail from critical velocity decay

**Date:** 2026-12-05  
**Status:** conditional whole-space Calderón–Zygmund estimate; not a profile-existence or blow-up theorem  
**Purpose:** remove the separate pointwise pressure-decay hypothesis in the radial local-energy closure, provided the pressure uses the canonical whole-space normalization.

## 1. Assumptions and pressure equation

Let \(W(s,y)\) be a smooth divergence-free profile on \(\mathbb R^3\). Uniformly over the similarity-time interval under consideration, assume
\[
|W(s,y)|\leq \frac{A}{1+|y|},\qquad
|\nabla W(s,y)|\leq \frac{B}{(1+|y|)^2}.
\tag{1}
\]
Set \(F_{ij}=W_iW_j\). Then
\[
|F(y)|\leq A^2(1+|y|)^{-2},\qquad
|\nabla F(y)|\leq 2AB(1+|y|)^{-3}.
\tag{2}
\]
In particular, \(F\in L^2(\mathbb R^3)\): its squared radial tail is bounded by a constant times
\[
\int_1^\infty r^2(1+r)^{-4}\,dr
\leq \int_1^\infty r^{-2}\,dr<\infty.
\]

Taking the divergence of the unforced profile equation and using \(\nabla\cdot W=0\) gives
\[
-\Delta q=\partial_i\partial_j(W_iW_j)=\partial_i\partial_jF_{ij}.
\tag{3}
\]
Define the canonical pressure
\[
q_R=\sum_{i,j=1}^3 R_iR_jF_{ij},
\qquad
\widehat{R_iR_jF_{ij}}(\xi)
=-\frac{\xi_i\xi_j}{|\xi|^2}\widehat{F_{ij}}(\xi)
\quad(\xi\ne0).
\tag{4}
\]
The \(L^2\)-boundedness of the Riesz transforms gives \(q_R\in L^2\), and (4) solves (3).

## 2. Kernel structure and cancellation

For \(z\ne0\), the distribution kernel of \(R_iR_j\) has the form
\[
c_0\delta_{ij}\delta_0+
\operatorname{p.v.}K_{ij}(z),\qquad
K_{ij}(z)=c_1\frac{3z_i z_j-|z|^2\delta_{ij}}{|z|^5},
\tag{5}
\]
with dimensional constants \(c_0,c_1\). The exact constants are not needed here. The kernel satisfies
\[
|K_{ij}(z)|\leq C|z|^{-3},\qquad
\int_{\mathbb S^2}K_{ij}(\rho\theta)\,d\theta=0
\quad(\rho>0),
\tag{6}
\]
because \(\int_{\mathbb S^2}\theta_i\theta_j\,d\theta=(4\pi/3)\delta_{ij}\).

Fix \(x\) with \(r=|x|\geq4\). Split the principal-value integral into \(|z|<r/2\) and \(|z|\geq r/2\).

## 3. Local part

The spherical cancellation in (6) permits subtraction of \(F_{ij}(x)\) on the ball:
\[
I_{\rm loc}(x)=
\sum_{i,j}\int_{|z|<r/2}
K_{ij}(z)\big(F_{ij}(x-z)-F_{ij}(x)\big)\,dz.
\tag{7}
\]
For \(|z|<r/2\), every point on the segment from \(x\) to \(x-z\) has magnitude at least \(r/2\). By (2),
\[
|F(x-z)-F(x)|\leq C AB\,r^{-3}|z|.
\]
Consequently,
\[
|I_{\rm loc}(x)|
\leq C AB\,r^{-3}\int_0^{r/2}\rho^{-3}\rho\,\rho^2\,d\rho
\leq C AB\,r^{-2}.
\tag{8}
\]
The distributional local term in (5) is bounded by \(C|F(x)|\leq CA^2r^{-2}\).

## 4. Far part

Changing variables \(y=x-z\), (2) and (6) give
\[
|I_{\rm far}(x)|
\leq CA^2
\int_{|x-y|\geq r/2}
|x-y|^{-3}(1+|y|)^{-2}\,dy.
\tag{9}
\]
Split the integral into \(|y|\leq2r\) and \(|y|>2r\).

On the first region, \(|x-y|^{-3}\leq8r^{-3}\), while
\[
\int_{|y|\leq2r}(1+|y|)^{-2}\,dy
=4\pi\int_0^{2r}\frac{\rho^2}{(1+\rho)^2}\,d\rho
\leq8\pi r.
\]
This contribution is \(O(A^2r^{-2})\).

On the second region, \(|x-y|\geq |y|-r>|y|/2\), so
\[
\int_{|y|>2r}|x-y|^{-3}(1+|y|)^{-2}\,dy
\leq C\int_{2r}^\infty \rho^{-3}\,d\rho
\leq Cr^{-2}.
\tag{10}
\]
Combining (8)–(10) and the local distribution term proves
\[
\boxed{\ |q_R(s,x)|\leq C(A^2+AB)|x|^{-2},\qquad |x|\geq4.\ }
\tag{11}
\]
The constant is dimensional and uniform in \(s\) when the constants in (1) are uniform.

## 5. Pressure normalization and harmonic obstruction

If \(q\) is the \(L^2\) pressure representative (after fixing the spatially constant pressure gauge), then \(q-q_R\) is an entire harmonic \(L^2\) function. It must vanish, so \(q=q_R\) and (11) applies to the profile pressure.

More generally, if \(q-q_R\) is bounded and harmonic on all of \(\mathbb R^3\), it is spatially constant by Liouville's theorem and can be removed by the usual time-dependent pressure gauge.

Without such a normalization, a nonconstant harmonic pressure component is not excluded by the Poisson equation alone. The \(O(r^{-2})\) conclusion must not be asserted in that case. This is the same whole-space harmonic-mode issue identified in PRESSURE_RECONSTRUCTION_AND_HARMONIC_MODE_AUDIT.md.

## 6. Consequence for the radial local-energy closure

Under (1) and the canonical pressure normalization, (11) supplies the pressure decay \(q=O(r^{-2})\). Thus each non-drift radial flux term in
\[
K(s,r)=r^2\int_{\mathbb S^2}
\left[\tfrac12|W|^2(W\cdot\theta)
+q(W\cdot\theta)-\nu W\cdot\partial_rW\right]d\theta
\]
is \(O(r^{-3})\) before multiplication by \(r^2\), and hence
\[
K(s,r)=O(r^{-1}).
\]
Likewise, \(r^2\int_{\mathbb S^2}|\nabla W|^2\,d\theta=O(r^{-2})\). These are precisely the pressure and first-derivative decay inputs used by the radial shell argument in WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md; no pointwise \(\nabla q\) or \(\nabla^2W\) bound is needed for this scalar closure.

This is a conditional pressure-tail lemma. It does not establish the weighted velocity bounds, the canonical pressure normalization for a proposed profile, profile existence, stability, or finite-time blow-up.

## 7. Reproducibility

Run python3 -B research/check_pressure_riesz_tail_bound.py. The checker validates the exact radial scaling factors, kernel angular cancellation coefficient, and \(L^2\) tail exponent. The analytic singular-integral estimate is proved above; the checker is not a substitute for that proof.
