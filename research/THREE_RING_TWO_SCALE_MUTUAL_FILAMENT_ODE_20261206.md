# Coupled two-scale ODE for the symmetric three-ring mutual-filament model

**Date:** 2026-12-06  
**Status:** exact reduction of ideal thin-filament mutual velocities under symmetry; self-induction excluded. Not a Navier–Stokes blow-up result.

## Geometry and circulations

Consider three coaxial rings with outer radii $R_o(t)>0$, central radius $R_c(t)>0$, axial positions
\[
z_-(t)=-d(t),\qquad z_0(t)=0,\qquad z_+(t)=d(t),
\]
and fixed circulations
\[
\Gamma_-=-\Gamma,\qquad \Gamma_0=0,\qquad \Gamma_+=\Gamma,
\qquad \Gamma>0.
\]
The two outer rings have equal radii by reflection symmetry. The middle ring has zero circulation, so it is a passive target ring advected by the two outer rings.

For target radius $R_t$, source radius $R_s$, and nonzero axial separation $h$, define
\[
A=R_t^2+R_s^2+h^2,\quad B=2R_tR_s,
\]
\[
K(R_t,R_s,h)=\frac{R_s}{4\pi}
\int_0^{2\pi}\frac{\cos\phi}{(A-B\cos\phi)^{3/2}}\,d\phi.
\]
The radial sign lemma gives $K>0$ for $R_t,R_s>0$ and $h\ne0$. Define the axial kernel
\[
Z(R_t,R_s,h)=\frac{R_s}{4\pi}
\int_0^{2\pi}\frac{R_s-R_t\cos\phi}
{(A-B\cos\phi)^{3/2}}\,d\phi.
\]

## Symmetry-reduced equations

The radial velocity from source $j$ is $\Gamma_j hK(R_t,R_s,h)$. Therefore
\[
\boxed{
\dot R_o=-2\Gamma d\,K(R_o,R_o,2d),\qquad
\dot R_c=-2\Gamma d\,K(R_c,R_o,d).}
\]
Both radii decrease strictly while $d>0$.

For the axial velocity, the central ring receives equal-magnitude, opposite-sign contributions from the two outer rings, hence $\dot z_0=0$. The bottom outer ring receives only the top ring's nonzero mutual contribution, and the top receives the reflected opposite contribution:
\[
\dot z_- = \Gamma Z(R_o,R_o,2d),\qquad
\dot z_+ = -\Gamma Z(R_o,R_o,2d).
\]
Thus
\[
\boxed{\dot d=-\Gamma Z(R_o,R_o,2d).}
\]
The equal axial gaps remain equal under the symmetric evolution. The system is a coupled two-radial-scale, one-gap ODE:
\[
\boxed{
\begin{cases}
\dot R_o=-2\Gamma dK(R_o,R_o,2d),\\
\dot R_c=-2\Gamma dK(R_c,R_o,d),\\
\dot d=-\Gamma Z(R_o,R_o,2d).
\end{cases}}
\]

## What this reduction establishes

- All three ring radii have inward mutual radial velocity.
- The outer radii remain equal by symmetry.
- Both axial gaps contract at the same rate.
- A single common radial scale is generally not invariant: the central and outer radial rates involve different kernel evaluations.
- The correct reduced state therefore has at least two radial degrees of freedom.

## What it does not establish

This ODE omits each ring's self-induced velocity, finite-core structure, viscous diffusion, vorticity stretching inside the cores, curvature changes, and reconnection. The kernels become singular in the thin-filament near-coincidence regime; their behavior cannot be used as a substitute for a uniform finite-core estimate.

Even if this finite-dimensional ODE reaches zero radius or gap in finite time, that would be a singularity of the ideal filament model, not a singularity of a smooth finite-energy solution of unforced 3D Navier–Stokes. A PDE result would require a regularized vortex-tube construction, a controlled error estimate over the full approach, and a proof that the unforced PDE preserves the required geometry and transfer mechanism.
