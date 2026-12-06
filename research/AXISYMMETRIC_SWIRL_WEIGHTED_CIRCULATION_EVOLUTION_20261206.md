# Weighted circulation equation: the near-axis strain amplification channel

**Date:** 2026-12-06  
**Status:** exact reduction derived and symbolically checked; blow-up application remains open.

Let $\Gamma=ru^\theta$ and introduce the axis-regular weighted swirl
\[
q(r,z,t)=\frac{\Gamma}{r^2}=\frac{u^\theta}{r}.
\]
For smooth axisymmetric velocity fields, $q$ has a finite axis trace. The circulation equation is
\[
\partial_t\Gamma+u^r\partial_r\Gamma+u^z\partial_z\Gamma
=\nu\left(\partial_r^2-\frac1r\partial_r+\partial_z^2\right)\Gamma.
\]
Substitute $\Gamma=r^2q$. Direct differentiation gives
\[
\begin{aligned}
\left(\partial_r^2-\frac1r\partial_r+\partial_z^2\right)(r^2q)
&=r^2q_{rr}+3rq_r+r^2q_{zz}.
\end{aligned}
\]
After division by $r^2$, the exact weighted equation is
\[
\boxed{
\partial_t q+u^r\partial_rq+u^z\partial_zq
=\nu\left(q_{rr}+\frac3r q_r+q_{zz}\right)
-2\frac{u^r}{r}q.
}
\]

## Interpretation

The diffusion operator $q_{rr}+3r^{-1}q_r+q_{zz}$ is the radial Laplacian in four auxiliary radial dimensions, plus the axial second derivative. The only explicit zeroth-order amplification term is
\[
-2\frac{u^r}{r}q.
\]
Inward radial strain ($u^r/r<0$) produces positive amplification; outward radial strain damps this scalar channel.

Under suitable smoothness, decay/boundary conditions and a scalar maximum-principle argument, this yields
\[
\|q(t)\|_\infty
\le \|q(0)\|_\infty
\exp\!\left(
2\int_0^t
\left\|\left(\frac{u^r}{r}\right)^-\right\|_\infty ds
\right),
\]
where $a^- = \max\{-a,0\}$. This estimate should be stated first on truncated cylinders and passed to the axis and far-field limits with the regularity assumptions made explicit.

At the axis, the axial vorticity satisfies
\[
\omega^z=\frac1r\partial_r(ru^\theta)
=2q+rq_r,
\qquad
\omega^z(0,z,t)=2q(0,z,t).
\]
Thus a divergence of the axis trace of $q$ would force vorticity blow-up. Conversely, a uniform bound on the time-integrated inward radial strain controls this particular near-axis swirl channel.

## Exact proof obligations

1. Derive the weighted equation from the full azimuthal equation, including all cylindrical-coordinate terms.
2. Justify the maximum principle at $r=0$ and at spatial infinity (or on the periodic axial domain).
3. Establish whether the coupled meridional dynamics can make $\int_0^T\|(u^r/r)^-\|_\infty dt$ diverge.
4. Track the pressure and incompressibility constraints governing $u^r/r$; it cannot be prescribed independently.
5. Determine whether a lower bound on this integrated compression can coexist with finite energy and viscous dissipation.

This identifies a concrete scalar channel for the axisymmetric-swirl branch. It is not a singularity construction: the strain integral has not been shown to diverge for an admissible smooth unforced solution.
