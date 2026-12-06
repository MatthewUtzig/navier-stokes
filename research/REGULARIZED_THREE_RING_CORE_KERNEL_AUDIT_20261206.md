# Common-core regularization of the symmetric three-ring interaction

**Date:** 2026-12-06  
**Status:** exact kernel-sign and symmetry calculation for a regularized filament model; not a Navier–Stokes theorem.

## Regularized kernels

Introduce a common core-softening length $a>0$ by replacing the Biot–Savart denominator $|x-y|^3$ with $(|x-y|^2+a^2)^{3/2}$. For source radius $R_s$, target radius $R_t$, and axial separation $h\ne0$, set
\[
A=R_s^2+R_t^2+h^2,\qquad B=2R_sR_t,
\]
\[
K_a(R_t,R_s,h)=\frac{R_s}{4\pi}\int_0^{2\pi}
\frac{\cos\phi}{(A+a^2-B\cos\phi)^{3/2}}\,d\phi.
\]
Since $A+a^2-B=(R_s-R_t)^2+h^2+a^2>0$, angular pairing gives
\[
K_a(R_t,R_s,h)>0.
\]
Indeed, the paired integrand is
\[
\cos\theta\left[
(A+a^2-B\cos\theta)^{-3/2}
-(A+a^2+B\cos\theta)^{-3/2}
\right],
\]
which is strictly positive for $-\pi/2<\theta<\pi/2$.

For equal-radius source and target rings, the axial kernel is
\[
Z_a(R,h)=\frac{R^2}{4\pi}\int_0^{2\pi}
\frac{1-\cos\phi}
{(a^2+h^2+2R^2(1-\cos\phi))^{3/2}}\,d\phi.
\]
It is positive, even in $h$, and strictly decreasing for $h>0$.

## Consequence for the three-ring configuration

For outer/central/outer radii $(R_o,R_c,R_o)$, positions $(-d,0,d)$ and circulations $(-\Gamma,0,+\Gamma)$, the regularized mutual velocities satisfy
\[
\dot R_o=-2\Gamma d K_a(R_o,R_o,2d)<0,
\qquad
\dot R_c=-2\Gamma d K_a(R_c,R_o,d)<0,
\]
and
\[
\dot d=-\Gamma Z_a(R_o,2d)<0.
\]
Thus the inward radial signs and symmetric axial-gap contraction survive this common-core regularization.

## The core changes the collision asymptotics

For fixed $a>0$ and radii bounded away from zero, both $K_a(R_t,R_s,h)$ and $Z_a(R,h)$ remain finite as $h\to0$. In particular, for the equal-radius outer pair,
\[
\dot R_o=O(d),\qquad \dot d\to-\Gamma Z_a(R_o,0)<0.
\]
If $R_o$ stays in a compact positive interval, then $d$ reaches zero in finite time while the outer-radius change over the final interval is only $O(d^2)$. Hence the regularized model's first event is axial core overlap, not radial collapse to zero radius. The singular $h^{-2}$ thin-filament radial kernel is removed by fixed positive softening.

This is a useful warning: a thin-filament ODE can display a strong near-coincidence radial singularity that disappears under a fixed finite-core regularization. A candidate Navier–Stokes mechanism must therefore control how the core scale evolves; it cannot take the zero-core limit before establishing uniform estimates.

## Scope and next obligations

The Rosenhead-type softened kernel is a regularized vortex model, not the exact vorticity evolution of Navier–Stokes. It does not include core deformation, viscous diffusion, stretching, pressure-mediated interactions, or reconnection. The calculation proves neither a finite-energy PDE solution nor blow-up. The next relevant problem is to derive a core-radius evolution and compare its diffusion scale with the geometric contraction rate, with constants uniform in the core parameter.
