# Next-order degree-three pressure compatibility for the axisymmetric swirl tail

**Date:** 2026-12-05  
**Parent:** `HOMOGENEOUS_PRESSURE_RESONANCE_CANCELLATION.md`  
**Status:** exact next-order necessary condition for a specified homogeneous tail expansion; not a general nonexistence theorem.

## 1. Leading tail and pressure

Let
\[
a=r^{-1}f(\theta)e_\phi,\qquad
f(\theta)=\sin\theta(1+\alpha\cos\theta).
\]
This field is smooth on the sphere and divergence-free. With (c=\cos\theta), the correct leading pressure source is
\[
G_2(c)=2+6\alpha c+(4\alpha^2-4)c^2-10\alpha c^3-6\alpha^2c^4.
\]
The degree-(-2) pressure (q=r^{-2}Q(c)) solves
\[
(\Delta_{S^2}+2)Q=-G_2.
\]
One solution, with the degree-one gauge set to zero, is
\[
Q(c)=-c^2-\alpha c^3+\frac{3\alpha}{5}c-\frac{\alpha^2}{3}c^4.
\]
The leading (l=1) resonance vanishes, as required by the automatic-cancellation theorem.

## 2. Forced degree -3 velocity coefficient

For the backward similarity profile equation, if the leading tail (a) is independent of similarity time and the degree-(-3) coefficient (C(s,n)) is periodic, its equation
\[
\partial_s C-C+(a\cdot\nabla)a=-\nabla q+\Delta a
\]
has the unique periodic solution
\[
C=C_*=(a\cdot\nabla)a+\nabla q-\Delta a.
\]
In the orthonormal spherical frame, write (C_*=r^{-3}(C_r e_r+C_\theta e_\theta+C_\phi e_\phi)). Direct differentiation gives
\[
C_r=-f^2-2Q,\qquad
C_\theta=-f^2\cot\theta+\partial_\theta Q,\qquad
C_\phi=-\left(f''+\cot\theta f'-\frac{f}{\sin^2\theta}\right).
\]
For the stated (f,Q),
\[
C_\phi=2\sin\theta(1+3\alpha c).
\]
Adding the allowed pressure gauge (h c) changes (C_r) by (-2hc) and (C_\theta) by (-h\sin\theta).

## 3. The next pressure source and its l=3 resonance

At the next order, the cross term in (partial_iW_j\partial_jW_i) is
\[
G_4(n)=2\operatorname{tr}(M_A(n)M_C(n)),
\]
where (M_A) is the angular derivative matrix of the degree-(-1) coefficient and (M_C) is the angular derivative matrix of the degree-(-3) coefficient. Substituting the formulas above and simplifying yields
\[
\boxed{
G_4(c)=-8\left(
12\alpha^2c^4-9\alpha^2c^2
+14\alpha c^3-10\alpha c+3c^2-2
\right).
}
\]
The next pressure term (r^{-4}R(c)) must solve
\[
(\Delta_{S^2}+12)R=-G_4.
\]
The kernel is the degree-three spherical harmonics. Axisymmetry eliminates the six (m\ne0) projections; the remaining projection onto (P_3(c)=\tfrac12(5c^3-3c)) is
\[
\boxed{
\int_{S^2}G_4(n)P_3(n_z)\,dS
=2\pi\int_{-1}^{1}G_4(c)P_3(c)\,dc
=-\frac{128\pi}{5}\alpha.
}
\]
Therefore the degree-three Fredholm condition forces
\[
\boxed{\alpha=0.}
\]
The result is independent of the degree-one pressure gauge (h c): its contribution cancels from (G_4).

## 4. Interpretation

This is a genuine next-order obstruction for the one-parameter axisymmetric swirl family. Unlike the leading degree-one resonance, the degree-three resonance is not automatic: the harmonic cubic has a nonzero Hessian, and its tensor-Hessian moment detects the odd angular perturbation.

- If \(\alpha\ne0\), the pure-swirl leading tail cannot be continued through this degree-(-4) pressure equation with the specified periodic degree-(-3) correction.
- If \(\alpha=0\), this particular obstruction vanishes; further angular modes and subsequent profile equations still need to be checked.

This does not rule out profiles with radial/poloidal components, non-axisymmetric corrections, or a different leading angular field. It does not establish nonexistence of the Alpöge–Buckmaster profile or prove global regularity.

## 5. Reproduction

Run `python3 -B research/check_next_order_swirl_pressure_l3.py`. The checker uses exact rational polynomial integration to verify the coefficient (-128\alpha/5) after dividing out \(\pi\).
