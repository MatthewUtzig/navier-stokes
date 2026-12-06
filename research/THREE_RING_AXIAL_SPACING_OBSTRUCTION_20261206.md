# Axial-spacing obstruction for the three-ring inward sign balance

**Date:** 2026-12-06  
**Status:** exact instantaneous obstruction in the equal-radius, ideal thin-filament model; not a Navier–Stokes theorem.

## Setup

Take three equal-radius coaxial rings of radius $R>0$ at
\[
z_-=-d,\qquad z_0=0,\qquad z_+=d,\qquad d>0.
\]
For equal-radius rings, define the positive axial mutual-interaction kernel
\[
Z(h)=\frac{R^2}{4\pi}\int_0^{2\pi}
\frac{1-\cos\phi}
{\big(2R^2(1-\cos\phi)+h^2\big)^{3/2}}\,d\phi,
\qquad h>0.
\]
The source circulation multiplies this kernel. The formula follows directly from the axial component of the Biot–Savart cross product.

For every $h>0$, $Z(h)>0$. Moreover, $Z$ is strictly decreasing: if $h_2>h_1>0$, the denominator is strictly larger for every angle with $\cos\phi\ne1$, while the numerator is nonnegative and positive on a set of positive measure. Therefore
\[
0<Z(2d)<Z(d).
\]

## Combine with the inward radial sign balance

Let $K_1=K(d)>0$ and $K_2=K(2d)>0$ be the radial-kernel factors from the preceding three-ring construction. The circulation choice that makes all three total mutual radial velocities inward is
\[
\Gamma_-=1,\qquad \Gamma_+=2,\qquad
\Gamma_0=-3\frac{K_2}{K_1}.
\]
Write $r=K_2/K_1>0$, $Z_1=Z(d)$ and $Z_2=Z(2d)$. The three axial velocities are
\[
\begin{aligned}
V_-&=\Gamma_0Z_1+\Gamma_+Z_2=-3rZ_1+2Z_2,\\
V_0&=(\Gamma_-+\Gamma_+)Z_1=3Z_1,\\
V_+&=\Gamma_-Z_2+\Gamma_0Z_1=Z_2-3rZ_1.
\end{aligned}
\]

For equal spacing to persist instantaneously under a common translation, the two gap derivatives must agree:
\[
V_0-V_-=V_+-V_0,
\]
equivalently $V_-+V_+=2V_0$. Substitution forces
\[
-6rZ_1+3Z_2=6Z_1,
\qquad\text{hence}\qquad
\frac{Z_2}{Z_1}=2+2r>2.
\]
But strict monotonicity gives $0<Z_2/Z_1<1$. This is a contradiction.

## Conclusion

The particular circulation ratio that produces simultaneous inward radial velocities cannot preserve the equally spaced axial geometry even instantaneously, modulo a common axial translation. The previous sign-balance lemma is therefore not a self-similar three-ring collapse construction.

This is a useful model-level obstruction: a viable ring-array mechanism must allow changing axial gaps, non-equal radii, additional rings, or a different circulation relation. Those freedoms must be derived from the full coupled dynamics rather than imposed independently.

## Scope

The calculation concerns only mutual velocities of ideal thin circular filaments. It excludes self-induction and does not include finite-core regularization, viscosity, curvature evolution, or reconnection. It does not establish either collapse or non-collapse for smooth finite-energy solutions of the unforced three-dimensional Navier–Stokes equations.
