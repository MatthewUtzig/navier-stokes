# Symmetric three-ring inward kinematics with preserved axial spacing

**Date:** 2026-12-06  
**Status:** exact instantaneous identity in the equal-radius ideal thin-filament mutual-interaction model; not a collapse theorem.

## Configuration

Take three equal-radius coaxial rings of radius $R>0$ at
\[
z_-=-d,\qquad z_0=0,\qquad z_+=d,\qquad d>0,
\]
with circulations
\[
\Gamma_-=-\Gamma,\qquad \Gamma_0=0,\qquad \Gamma_+=\Gamma,
\qquad \Gamma>0.
\]
Let $K_1=K(d)>0$, $K_2=K(2d)>0$ be the positive radial mutual-kernel factors and $Z_1=Z(d)>0$, $Z_2=Z(2d)>0$ the positive axial mutual-kernel factors.

## Radial velocities

Using $\dot R_i^{(j)}=\Gamma_j(z_i-z_j)K(|z_i-z_j|)$:
\[
\begin{aligned}
\dot R_-&=\Gamma_+( -2d)K_2=-2\Gamma dK_2<0,\\
\dot R_0&=\Gamma_-(d)K_1+\Gamma_+(-d)K_1
=-2\Gamma dK_1<0,\\
\dot R_+&=\Gamma_-(2d)K_2=-2\Gamma dK_2<0.
\end{aligned}
\]
All three rings have strictly inward instantaneous mutual radial velocity for every positive $K_1,K_2$.

## Axial velocities and gap preservation

For equal-radius coaxial rings, the axial kernel $Z(h)$ is positive and even in the signed axial separation; the source circulation supplies the sign. Thus
\[
V_-=\Gamma Z_2,\qquad V_0=0,\qquad V_+=-\Gamma Z_2.
\]
The two gap derivatives agree:
\[
\frac{d}{dt}(z_0-z_-)=V_0-V_-=-\Gamma Z_2,
\]
\[
\frac{d}{dt}(z_+-z_0)=V_+-V_0=-\Gamma Z_2.
\]
Consequently the equal-spacing relation is preserved to first order, modulo the symmetric axial contraction. This differs from the earlier circulation vector $(1,-3K_2/K_1,2)$, whose equal-spacing condition was incompatible with the monotonicity of $Z$.

## Important limitation: equal radii are not preserved in general

The outer and middle radial rates are
\[
\dot R_{\rm outer}=-2\Gamma dK_2,
\qquad
\dot R_{\rm middle}=-2\Gamma dK_1.
\]
Unless $K_1=K_2$, the three radii immediately separate. Therefore this is not a one-scale self-similar ring collapse. A genuine evolving ansatz must permit at least two radial scales (or prove a different kernel identity), then rederive both radial and axial dynamics with the unequal radii.

## Research value and remaining obligations

This identifies a better kinematic starting point: alternating outer circulations with a zero-circulation central ring give inward mutual radial motion and symmetric axial-gap contraction simultaneously. The next problem is to close the coupled unequal-radius ODE, determine whether its shape ratios remain controlled, and then quantify finite-core and viscous errors.

The ideal-filament model omits self-induction, finite-core structure, viscosity, curvature evolution and reconnection. No smooth finite-energy 3D Navier–Stokes solution is constructed, and no blow-up is proved.
