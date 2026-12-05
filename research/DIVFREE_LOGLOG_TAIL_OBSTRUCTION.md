# Divergence-free obstruction to the two-term little-o tail criterion

**Date:** 2026-12-05  
**Status:** explicit kinematic counterexample; not a Navier–Stokes profile or solution.

The implication
\[
W=r^{-1}A(\theta)+r^{-2}B(\theta)+o(r^{-2})
\quad\Longrightarrow\quad
\text{bounded renormalized cutoff energy}
\]
is false even if the remainder and leading terms are chosen divergence-free.

Use spherical coordinates and the smooth tangent vector field
\[
A(\theta,\phi)=\sin\theta\,e_\phi
=\left(-\frac{y}{r},\frac{x}{r},0\right).
\]
It is smooth on the unit sphere, tangent to each sphere, axisymmetric, and has zero surface divergence. For \(r>r_0>1\), set
\[
W(r,\theta,\phi)
=\left(\frac1r+\frac1{r^2\log r}\right)A(\theta,\phi).
\]
A smooth radial cutoff can extend this field through the origin without changing its far-field expansion; multiplication by a radial scalar preserves the toroidal divergence-free property. In spherical coordinates the divergence of a purely azimuthal, axisymmetric field is zero. Hence \(\nabla\cdot W=0\).

This has the two-term expansion with \(B=0\) and
\[
q=r^{-2}(\log r)^{-1}A=o(r^{-2}).
\]
But the angularly integrated renormalized density is exactly
\[
G(r)=r^2\int_{S^2}
\left(|W|^2-r^{-2}|A|^2\right)d\theta
=\frac{2C_A}{r\log r}
+\frac{C_A}{r^2(\log r)^2},
\qquad C_A=\int_{S^2}|A|^2d\theta=\frac{8\pi}{3}.
\]
Therefore
\[
\int_{r_0}^{R}G(r)\,dr
=2C_A\bigl(\log\log R-\log\log r_0\bigr)+O(1),
\]
which diverges as \(2C_A\log\log R\).

**Conclusion.** Incompressibility alone does not repair the failure of the pointwise \(o(r^{-2})\) hypothesis to control renormalized energy. The \(L^1\) condition on the full angularly averaged density, or a stronger quantitative remainder estimate, is genuinely needed. This is only a divergence-free kinematic field: it is not asserted to satisfy the stationary similarity-profile PDE, its pressure equation, or any Navier–Stokes evolution.

## Reproduction

Run `python3 -B research/check_divfree_loglog_tail_obstruction.py`. The checker verifies the spherical divergence identity, angular coefficient, and exact radial antiderivative.
