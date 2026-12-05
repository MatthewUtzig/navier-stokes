# Degree -3 divergence obstruction for the pressure-compatible pure swirl tail

**Date:** 2026-12-05  
**Parent:** `SPHERICAL_PRESSURE_FREDHOLM_COMPATIBILITY.md` and `SPHERICAL_PRESSURE_SWIRL_FREDHOLM_EXAMPLE.md`  
**Status:** exact second-gate failure for the alpha=0 member of the explicit swirl family; not a theorem about general profiles.

## 1. Correct pressure sign

The pressure Poisson equation is
\[
-\Delta q=\partial_i a_j\,\partial_j a_i=r^{-4}G_A.
\]
For (q=r^{-2}Q(n)), the homogeneous Laplacian formula gives
\[
(\Delta_{S^2}+2)Q=-G_A.
\]
For the alpha=0 swirl, (G_A=-2), so (Q=1) is a pressure coefficient and (q=r^{-2}). (The sign in the earlier draft equation was incorrect; the parent and swirl-family notes have been corrected.)

## 2. Compute the forced degree -3 correction

The alpha=0 velocity tail is
\[
a(y)=r^{-1}\sin\theta e_\phi
=\frac{1}{r^2}(-y,x,0).
\]
The compatible pressure is (q=r^{-2}). Direct differentiation gives
\[
(a\cdot\nabla)a=-\frac{\rho}{r^4}e_\rho,\qquad
\nabla q=-\frac{2}{r^3}e_r,\qquad
\Delta a=-\frac{2}{r^2}a,
\]
where (ho=(x^2+y^2)^{1/2}). The steady degree -3 coefficient forced by the similarity equation is
\[
C_*=(a\cdot\nabla)a+\nabla q-\Delta a
=\frac{-3\rho e_\rho-2z e_z+2\rho e_\phi}{r^4}.
\]
Equivalently, in Cartesian coordinates,
\[
C_*(x,y,z)=\frac{1}{r^4}(-3x-2y,\,-3y+2x,\,-2z).
\]

## 3. Divergence is not zero

Differentiating the Cartesian expression,
\[
\boxed{\nabla\cdot C_*=
\frac{4(x^2+y^2)}{r^6}
=\frac{4\sin^2\theta}{r^4}.}
\]
But a degree -3 coefficient in a divergence-free expansion (W=a+r^{-3}C+o(r^{-3})), with divergence control strong enough to differentiate the expansion, must satisfy
\[
\nabla\cdot(r^{-3}C)=0
\quad\Longleftrightarrow\quad
\operatorname{div}_{S^2}C_T-C_r=0
\]
if (C) denotes the angular coefficient of (r^{-3}). Equivalently, for the homogeneous vector field (C_*(y)) itself, its Euclidean divergence must vanish at order (r^{-4}). The computed nonzero value violates this requirement.

**Conclusion:** the alpha=0 pure-swirl leading tail passes the degree-one pressure Fredholm test, but its forced steady degree -3 correction fails the divergence constraint. Thus this simple homogeneous tail cannot be extended to the stated divergence-free asymptotic expansion with that correction.

## 4. Scope and next step

This rejects only this explicit pure-swirl tail under the stated differentiated asymptotic expansion and steady/periodic correction equation. It does not rule out more general angular fields with radial/poloidal components, a nontrivial degree-one pressure gauge, or a different asymptotic hierarchy. The next useful calculation is to include the degree-one pressure gauge and the most general axisymmetric divergence-free (A=A_r e_r+A_\theta e_\theta+A_\phi e_\phi), then solve the coupled pressure and correction-divergence constraints.

Reproduce with `python3 -B research/check_spherical_pressure_swirl_correction.py`.
