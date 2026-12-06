# Exact next-order audit of the rotational DSS tangent mode

**Date:** 2026-12-06
**Status:** exact exclusion of one candidate as a stationary full profile; not an exclusion of nonstationary DSS profiles or a blow-up theorem.

## 1. Motivation

The translated-annulus compactness argument admits the nonzero leading-order mode
\[
Z_\infty(s,\rho,\theta)=a\times\theta,
\]
which is bounded, tangential, divergence-free on the sphere, and solves
\(\partial_s Z_\infty+\tfrac12\partial_\rho Z_\infty=0\).
It is important not to mistake this leading-order transport solution for a solution of the full viscous backward-profile equation.

## 2. The corresponding homogeneous velocity

The mode corresponds to
\[
W(y)=\frac{a\times y}{|y|^2}
=\frac{|a|\sin\vartheta}{r}\,e_\varphi,
\]
after choosing the polar axis parallel to \(a\). It is smooth on every annulus \(r>0\), divergence-free, axisymmetric, and homogeneous of degree \(-1\).

Consequently,
\[
\frac12 W+\frac12(y\cdot\nabla)W=0.
\]
The field is stationary, so its similarity-time derivative also vanishes.

## 3. Azimuthal component of the full profile equation

For an axisymmetric purely azimuthal field, the convective acceleration is meridional:
\[
(W\cdot\nabla)W
=-\frac{W_\varphi^2}{r\sin\vartheta}\,e_\varrho,
\]
where \(e_\varrho\) is the cylindrical radial direction. It has no azimuthal component. An axisymmetric pressure likewise has \(\partial_\varphi q=0\).

The vector Laplacian azimuthal component is
\[
(\Delta W)_\varphi
=\left(\partial_r^2+\frac2r\partial_r
+\frac1{r^2}\partial_\vartheta^2
+\frac{\cot\vartheta}{r^2}\partial_\vartheta
-\frac1{r^2\sin^2\vartheta}\right)
\frac{|a|\sin\vartheta}{r}
=-\frac{2|a|\sin\vartheta}{r^3}.
\]
Thus the azimuthal component of the stationary backward-profile equation
\[
\frac12W+\frac12(y\cdot\nabla)W
+(W\cdot\nabla)W+\nabla q=\nu\Delta W
\]
would require
\[
0=-\frac{2\nu|a|\sin\vartheta}{r^3},
\]
which is impossible for \(\nu>0\), \(|a|>0\), and \(0<\vartheta<\pi\).

## 4. What this does and does not establish

**Established:** the explicit rotational tangent mode is not itself a stationary solution of the full viscous backward-profile equation with axisymmetric pressure. The leading-order translated transport and solenoidal constraints omit a nonzero next-order viscous term.

**Not established:** this does not rule out a DSS profile having this mode as a far-field tangent. A correction to the leading mode, nonstationary dependence, or a different angular structure could balance the viscous term. Nor does this calculation contradict the claimed unforced construction.

## 5. Next proof obligation

For a genuine profile with
\[
Z(s,\rho,\theta)=a\times\theta+o(1),
\]
derive a next-order expansion with quantitative remainder control and project the full profile equation onto the azimuthal vector spherical harmonic. Determine whether the required correction is compatible with the uniform derivative envelope, pressure estimates, relative periodicity, and finite-part energy identity. The projection must retain the \(e^{-2\rho}\) diffusion term rather than discard it in the leading-order limit.

The accompanying exact checker verifies the homogeneity cancellation and the azimuthal vector-Laplacian residual only. It is not a PDE existence or nonexistence certificate.
