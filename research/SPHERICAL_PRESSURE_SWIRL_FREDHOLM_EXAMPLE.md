# Explicit axisymmetric test of the spherical pressure Fredholm gate

**Date:** 2026-12-05  
**Parent:** `SPHERICAL_PRESSURE_FREDHOLM_COMPATIBILITY.md`  
**Status:** exact evaluation on a smooth divergence-free homogeneous tail; this is a compatibility test, not a profile construction.

## 1. A smooth swirl family

Let (r=|y|), (n=y/r), and use spherical coordinates ((r,\theta,\phi)). Consider
\[
a(y)=r^{-1}A(n),\qquad
A(n)=f(\theta)e_\phi,\qquad
f(\theta)=\sin\theta(1+\alpha\cos\theta),
\]
with real parameter \(\alpha\). This is smooth as a vector field on the sphere: the factor \(\sin\theta e_\phi\) is the smooth azimuthal rotation field, and the remaining factor is smooth. It is divergence-free because it is axisymmetric, purely azimuthal, and independent of \(\phi\).

In the orthonormal spherical frame, the derivative matrix (M_A) from the parent note has columns
\[
M_A e_r=-f e_\phi,\quad
M_A e_\theta=f' e_\phi,\quad
M_A e_\phi=-f e_r-f\cot\theta e_\theta.
\]
Therefore
\[
G_A=\operatorname{tr}(M_A^2)
=-2f(f+\cot\theta f').
\]
Writing (c=\cos\theta) and substituting the chosen (f) gives
\[
f+\cot\theta f'=\frac{1+\alpha c^3}{\sin\theta},
\qquad
\boxed{G_A(c)=-2(1+\alpha c)(1+\alpha c^3).}
\]

## 2. Exact degree-one projection

The only possibly nonzero dipole is the axial one, by rotational symmetry:
\[
\int_{S^2}G_A n_x\,dS=
\int_{S^2}G_A n_y\,dS=0.
\]
Using (dS=2\pi\,dc) after azimuthal integration,
\[
\begin{aligned}
\int_{S^2}G_A n_z\,dS
&=-4\pi\int_{-1}^{1}(1+\alpha c)(1+\alpha c^3)c\,dc\\
&=-4\pi\left(\frac{2\alpha}{3}+\frac{2\alpha}{5}\right)\\
&=\boxed{-\frac{64\pi}{15}\alpha}.
\end{aligned}
\]
Thus the Fredholm condition for ((\Delta_{S^2}+2)Q=-G_A) holds in this family if and only if \(\alpha=0\).

- For \(\alpha\ne0\), no smooth degree-(-2) homogeneous pressure coefficient (Q) solves the leading pressure Poisson equation for this velocity tail.
- For \(\alpha=0\), (G_A=-2) is constant, so the correctly signed equation has (Q=1) as one solution; the degree-one gauge freedom remains and later profile/correction equations still need checking.

## 3. Interpretation

This gives an explicit smooth, divergence-free, axisymmetric swirl family for which the pressure Fredholm obstruction is nontrivial. It verifies concretely that divergence-free structure alone does not force the three degree-one projections to vanish. The parameter \(\alpha\) measures an odd-in-(c) perturbation that creates a nonzero axial dipole in the quadratic pressure source.

This does **not** establish that the actual Alpöge–Buckmaster profile has this asymptotic tail, nor that the \(\alpha=0\) member extends to a full solution. The next decisive task is to extract the actual leading angular coefficient from the profile/certificate and evaluate its three projections, then impose the degree-(-3) correction-divergence condition.

## 4. Reproduction

Run:
`python3 -B research/check_spherical_pressure_swirl_family.py`.

The checker uses exact rational polynomial integration for the angular factor and verifies the coefficient (-64\alpha/15) after dividing out \(\pi\).
