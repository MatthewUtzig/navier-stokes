# Axisymmetric poloidal–swirl family: next-order pressure resonance surface

**Date:** 2026-12-05  
**Parent:** `NEXT_ORDER_SWIRL_PRESSURE_L3_OBSTRUCTION.md`  
**Status:** exact algebraic necessary condition for a two-parameter axisymmetric homogeneous family; not a profile construction.

## 1. A larger divergence-free leading family

Let
\[
A_r=-2b\cos\theta,\qquad
A_\theta=b\sin\theta,\qquad
A_\phi=g\sin\theta(1+\alpha\cos\theta),
\]
and (a=r^{-1}(A_r e_r+A_\theta e_\theta+A_\phi e_\phi)). The identity
\[
A_r+\frac1{\sin\theta}\partial_\theta(\sin\theta A_\theta)=0
\]
shows that (a) is divergence-free. The angular components are smooth at both poles.

With (c=\cos\theta), the leading pressure source (G_2=\operatorname{tr}(M_A^2)) is
\[
G_2=2\left[
-3\alpha^2g^2c^4+2\alpha^2g^2c^2
-5\alpha g^2c^3+3\alpha g^2c
+4b^2c^2-b^2-2g^2c^2+g^2
\right].
\]
Its degree-one projection vanishes. One solution of ((\Delta_{S^2}+2)Q=-G_2) is
\[
Q(c)=-b^2+(2b^2-g^2)c^2-\alpha g^2c^3
-\frac{\alpha^2g^2}{3}c^4+h c,
\]
where (h) is the degree-one pressure gauge.

## 2. Forced degree -3 correction

For a stationary leading coefficient and a similarity-time-periodic correction, the degree-(-3) coefficient is uniquely forced:
\[
C=(a\cdot\nabla)a+\nabla(r^{-2}Q)-\Delta a.
\]
Write (C=r^{-3}(C_r e_r+C_\theta e_\theta+C_\phi e_\phi)). Direct spherical-coordinate calculation gives
\[
\begin{aligned}
C_r={}&3b^2-g^2+(-4b-2h-2\alpha g^2)c
+(-\alpha^2g^2-9b^2+3g^2)c^2\\
&+4\alpha g^2c^3+\frac53\alpha^2g^2c^4,\\
C_\theta={}&\sin\theta\left[
-2b-h+(-3b^2+g^2)c
+\alpha g^2c^2+\frac13\alpha^2g^2c^3
\right],\\
C_\phi={}&\sin\theta\,g\left[
2-\alpha b+(6\alpha+2b)c+3\alpha b c^2
\right].
\end{aligned}
\]
These components satisfy the degree-(-3) divergence constraint exactly.

## 3. Degree-three pressure compatibility at the next order

The cross source in the next pressure equation is
\[
G_4=2\operatorname{tr}(M_A M_C).
\]
After substituting the leading field and its forced correction, the axisymmetric degree-three projection is
\[
\boxed{
\int_{S^2}G_4(n)P_3(n_z)\,dS
=\frac{16\pi}{105}
\left(
279b^3-135bg^2-168\alpha g^2-25\alpha^2bg^2
\right).
}
\]
The degree-one pressure gauge (h) cancels from this projection.

With the swirl amplitude normalized to g=1, the condition is quadratic in alpha:

25 b alpha^2 + 168 alpha + 135 b - 279 b^3 = 0.

For every nonzero b, its discriminant is D(b)=27900 b^4 - 13500 b^2 + 28224 > 0, since this quadratic in b^2 has positive leading coefficient and negative discriminant. Thus two real alpha values pass this one pressure condition for every nonzero b. At b=0 it reduces to alpha=0. This shows the pure-swirl obstruction is removed by a suitable poloidal component; it is a compatibility surface, not a no-go theorem.

The degree-(-4) pressure equation has kernel at (l=3), so a necessary compatibility condition is
\[
\boxed{
279b^3-135bg^2-168\alpha g^2-25\alpha^2bg^2=0.
}
\]

Consequences:
- Pure swirl ((b=0,g\ne0)) forces (alpha=0), recovering the previous special case.
- Pure poloidal flow ((g=0)) forces (b=0) within this ansatz.
- Mixed poloidal–swirl profiles can satisfy the condition on a nontrivial algebraic parameter surface; the pure-swirl obstruction does not rule them out.
- The condition is independent of the degree-one pressure gauge.

## 4. What remains

This is only one of seven degree-three harmonic conditions; axisymmetry makes the other six vanish for this ansatz. Passing this pressure condition does not solve the degree-(-5) vector profile equation, prove periodicity/stability, or control the remainder. It also does not establish that the actual numerical profile has this angular form.

The next step is to impose the full next-order vector equation and its far-field matching on the parameter surface above, then extend beyond this finite-dimensional axisymmetric family.

## 5. Reproduction

Run `python3 -B research/check_axisymmetric_poloidal_swirl_l3.py`. It verifies the leading pressure equation, the degree-(-3) divergence identity, and the exact degree-three projection using rational polynomial arithmetic.
