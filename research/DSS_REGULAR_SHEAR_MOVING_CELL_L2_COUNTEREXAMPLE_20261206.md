# Exact regular shear example: similarity-cell L2 growth without blow-up

**Date:** 2026-12-06  
**Status:** explicit global smooth solution and exact scaling counterexample; not a singularity construction.

## The solution

On $\mathbb T^3=(\mathbb R/\mathbb Z)^3$, let
\[
u(x,t)=A_0e^{-4\pi^2\nu t}\sin(2\pi x_2)e_1,
\qquad A_0\in\mathbb R,\quad \nu>0.
\]
It is divergence-free. Since it is independent of $x_1$ and has only an $e_1$ component, $(u\cdot\nabla)u=0$. Moreover $\Delta u=-4\pi^2u$, so with constant pressure it solves the unforced Navier–Stokes equations globally and smoothly.

Fix any finite reference time $T_*>0$ (not a singular time), and introduce
\[
\tau=T_*-t,\quad s=-\log\tau,\quad y=x/\sqrt\tau,
\quad W(s,y)=\sqrt\tau\,u(t,\sqrt\tau y).
\]
The similarity cell has side length $e^{s/2}$. Directly,
\[
W(s,y)=A_0e^{-4\pi^2\nu(T_*-e^{-s})}e^{-s/2}
\sin(2\pi e^{-s/2}y_2)e_1.
\]

## Energy behavior

The physical energy is
\[
E_u(t)=\int_{\mathbb T^3}|u|^2dx
=\frac{A_0^2}{2}e^{-8\pi^2\nu t}.
\]
The similarity-cell energy is therefore
\[
\boxed{
E_W(s)=\int_{Q_s}|W|^2dy
=\frac{A_0^2}{2}
e^{-8\pi^2\nu(T_*-e^{-s})}e^{s/2}.}
\]
For $A_0\ne0$, $E_W(s)\to\infty$ as $s\to\infty$, although the physical solution is globally smooth and its physical energy is decreasing. Thus a uniform similarity-cell $L^2$ bound is not a necessary consequence of smoothness or finite physical energy on a periodic domain.

The transformed dissipation is
\[
D_W(s)=\int_{Q_s}|\nabla_yW|^2dy
=4\pi^2e^{-s}E_W(s).
\]
Consequently
\[
E_W'(s)=\tfrac12E_W(s)-2\nu D_W(s),
\]
in agreement with the moving-cell energy identity.

## Relevance and limits

This exact shear solution is a regression example against any argument that silently replaces the expanding similarity cell by a fixed unit torus or assumes uniform similarity-cell $L^2$ energy from physical finite energy. It does not contradict a DSS theorem whose profile hypotheses are posed in a different function space or on a different domain. It does not imply blow-up and does not rule out a profile construction.

The key audit requirement is to track the similarity lattice and the precise norm through every rescaling step. A fixed-cell recurrence estimate cannot be transferred solely by matching the formal differential expression.

## Verification

The companion script checks the divergence-free and nonlinear-term structure symbolically at the ansatz level, the Laplacian eigenvalue, and the exact energy/dissipation scaling identities. It is a finite algebraic regression, not a PDE existence proof; the explicit formula supplies the global solution directly.
