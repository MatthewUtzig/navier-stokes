# Axisymmetric swirl: circulation maximum principle and the near-axis derivative gap

**Date:** 2026-12-06  
**Status:** classical transport-diffusion identity; application to singularity formation remains open.

Let an axisymmetric incompressible velocity field be written
\[
u=u^r(r,z,t)e_r+u^\theta(r,z,t)e_\theta+u^z(r,z,t)e_z,
\qquad \partial_\theta=0,
\]
and define the angular circulation variable
\[
\Gamma(r,z,t)=r u^\theta(r,z,t).
\]

The azimuthal Navier--Stokes equation is
\[
\partial_t u^\theta+u^r\partial_r u^\theta+
u^z\partial_z u^\theta+\frac{u^r}{r}u^\theta
=\nu\left(\partial_r^2+\frac1r\partial_r+
\partial_z^2-\frac1{r^2}\right)u^\theta.
\]
Multiplying by $r$ and using $\Gamma=ru^\theta$ gives the exact equation
\[
\partial_t\Gamma+u^r\partial_r\Gamma+
u^z\partial_z\Gamma
=\nu\left(\partial_r^2-\frac1r\partial_r+
\partial_z^2\right)\Gamma.
\]

## Consequence: circulation is maximum-principle controlled

For smooth solutions with the standard regularity condition at the axis ($\Gamma=O(r^2)$), and suitable decay or periodicity in $z$ and no incoming boundary data at spatial infinity, the scalar maximum principle gives
\[
\|\Gamma(t)\|_{L^\infty_{r,z}}
\le \|\Gamma(0)\|_{L^\infty_{r,z}}.
\]
A rigorous proof on the unbounded half-plane can be obtained by applying the maximum principle on truncated cylinders, retaining the axis boundary condition and sending the outer boundary to infinity under the stated decay assumptions.

This is a useful obstruction: an axisymmetric-swirl blow-up mechanism cannot rely on unbounded growth of $\Gamma$ itself under these hypotheses.

## The near-axis derivative gap

Since
\[
u^\theta=\frac{\Gamma}{r},
\]
the bound on $\|\Gamma\|_\infty$ controls $u^\theta$ uniformly only on regions $r\ge r_0>0$:
\[
\sup_{r\ge r_0}|u^\theta(r,z,t)|
\le r_0^{-1}\|\Gamma(0)\|_\infty.
\]
Near $r=0$, smoothness gives $\Gamma=O(r^2)$ at each fixed time, but a uniform-in-time bound on $\Gamma/r^2$ (or an appropriate derivative estimate) is a separate requirement. The circulation maximum principle alone does not provide that bound.

Thus the exact remaining analytical question for this route is not whether circulation can grow, but whether the coupled radial/axial strain and pressure dynamics can drive a derivative or weighted quotient such as $\Gamma/r^2$ to a singular scale while satisfying the full viscous equations.

## Research implications

1. Reject any proposed axisymmetric-swirl proof that infers control of $u^\theta$ near the axis from $\|\Gamma\|_\infty$ alone.
2. Track a weighted near-axis quantity, for example $\Gamma/r^2$, with all transport, diffusion, and boundary terms explicit.
3. Couple its evolution to the meridional strain and pressure; do not replace those terms by an assumed favorable sign.
4. Keep the distinction between an axisymmetric reduction and the unrestricted three-dimensional problem explicit.

This note is a structural identity and a proof-obligation map. It is not a blow-up theorem or a new singularity construction.
