# Swirl-dependent cancellation of the first axisymmetric DSS pressure resonance

**Date:** 2026-12-05
**Status:** conditional asymptotic coefficient calculation with exact-rational regression. This is not a profile-existence, stability, or blow-up theorem.
**Purpose:** extend the no-swirl \(r^{-1}\) far-field calculation to an axisymmetric tail with swirl and determine whether swirl changes the first forced logarithmic pressure coefficient.

## 1. Hypotheses and scope

Use the unforced backward-similarity profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+\mathcal LW+\nabla q=0,
\qquad \nabla\cdot W=0,
\qquad
\mathcal L=\tfrac12(y\cdot\nabla+1),
\]
with \(\nu>0\).

Assume a stationary, axisymmetric, homogeneous degree-\(-1\) leading tail and a sufficiently differentiated expansion
\[
W=a+C+o(r^{-3}),
\]
with no \(r^{-2}\) velocity term. The calculation is made for a stationary coefficient expansion: \(\alpha,\sigma,\beta\) are independent of similarity time \(s\). In particular, the harmonic pressure-dipole coefficient \(\beta\) is constant in \(s\). If it varies with \(s\), its derivative contributes at order \(r^{-3}\) and must be included in the profile coefficient equation; that case is not covered here. All omitted terms are assumed differentiable enough for the displayed coefficient matching.

Set
\[
c=\cos\theta,\qquad h=\sin\theta,\qquad \tau=\sigma^2\geq0.
\]
Take
\[
\boxed{
a(r,\theta)=\frac1r\left[
\alpha\left(c\,e_r-\frac12h\,e_\theta\right)
+\sigma h\,e_\phi
\right].
}
\tag{1}
\]
Here \(\alpha\ne0\) is the meridional amplitude and \(\sigma\) is the swirl amplitude. The field is divergence-free:
\[
\nabla\cdot a=0,
\]
and, because it is homogeneous of degree \(-1\),
\[
\mathcal La=0.
\]
The swirl orientation enters the pressure calculation only through \(\tau=\sigma^2\).

This is a far-field coefficient calculation. The \(r^{-1}\) field is not asserted to be a globally finite-energy velocity field, and the expansion is not asserted to describe the actual DSS profile.

## 2. Leading convection and pressure

Direct spherical-component differentiation gives
\[
(a\cdot\nabla)a
=\frac1{r^3}\left(F_0(c)e_r+hG_0(c)e_\theta+hJ_0(c)e_\phi\right),
\]
where
\[
\begin{aligned}
F_0(c)&=\frac{\alpha^2}{4}-\tau
-\left(\frac{5\alpha^2}{4}-\tau\right)c^2,\\
G_0(c)&=\left(\frac{\alpha^2}{4}-\tau\right)c,\\
J_0(c)&=-\alpha\sigma c.
\end{aligned}
\tag{2}
\]
The azimuthal component has zero divergence in the axisymmetric class. The pressure source is
\[
\nabla\cdot((a\cdot\nabla)a)
=\frac1{r^4}\left[
-\frac{\alpha^2}{2}+2\tau
+(2\alpha^2-4\tau)c^2
\right].
\tag{3}
\]

Since
\[
P_2(c)=\frac12(3c^2-1),
\]
a pressure coefficient solving \(-\Delta q_0=\nabla\cdot((a\cdot\nabla)a)\) is
\[
\boxed{
q_0=r^{-2}\left[
-\left(\frac{\alpha^2}{12}+\frac{\tau}{3}\right)
+\left(\frac{\alpha^2}{3}-\frac{2\tau}{3}\right)P_2(c)
+\beta c
\right].
}
\tag{4}
\]
The \(l=1\) term \(\beta r^{-2}c\) is harmonic, since
\(\Delta(r^{-2}P_1(c))=0\). It is therefore not fixed by the pressure Poisson equation.

## 3. The \(r^{-3}\) velocity correction

The vector Laplacian is
\[
\Delta a=-\frac1{r^3}
\left(2\alpha c\,e_r+\alpha h\,e_\theta+2\sigma h\,e_\phi\right).
\tag{5}
\]
The stationary \(r^{-3}\) coefficient equation is solved by
\[
C=-\nu\Delta a+(a\cdot\nabla)a+\nabla q_0.
\]
Writing
\[
C=\frac1{r^3}\left(F(c)e_r+hG(c)e_\theta+hJ(c)e_\phi\right),
\]
one obtains
\[
\boxed{
\begin{aligned}
F(c)&=\frac{3\alpha^2}{4}-\tau
+2(\nu\alpha-\beta)c
+\left(-\frac{9\alpha^2}{4}+3\tau\right)c^2,\\
G(c)&=\nu\alpha-\beta
+\left(-\frac{3\alpha^2}{4}+\tau\right)c,\\
J(c)&=\sigma(2\nu-\alpha c).
\end{aligned}
}
\tag{6}
\]
The radial and polar coefficients satisfy
\[
-F(c)-\partial_c\!\left((1-c^2)G(c)\right)=0,
\]
so \(C\) is divergence-free. The arbitrary pressure dipole affects only the \(l=1\) part of this correction.

## 4. The next cross-interaction

Let
\[
N_1=(a\cdot\nabla)C+(C\cdot\nabla)a.
\]
Its radial and polar components have the form
\[
N_1=\frac1{r^5}\left(B(c)e_r+hH(c)e_\theta+\text{azimuthal component}\right),
\]
where
\[
\begin{aligned}
B(c)&=-4\alpha cF
+\frac{\alpha}{2}(1-c^2)F'
-2\sigma(1-c^2)J,\\
H(c)&=-3\alpha cG
+\frac{\alpha}{2}(1-c^2)G'
-2\sigma cJ.
\end{aligned}
\tag{7}
\]
The last terms in both expressions are the centrifugal/swirl contributions. They are essential: omitting them incorrectly recovers the no-swirl coefficient for nonzero swirl.

Axisymmetry gives
\[
\nabla\cdot N_1
=\frac1{r^6}\left[-3B(c)
-\partial_c\!\left((1-c^2)H(c)\right)\right].
\]
Substituting (6) and collecting powers of \(c\) yields
\[
\boxed{
\begin{aligned}
\nabla\cdot N_1=\frac1{r^6}\bigg[
&16\nu\tau
+\left(\frac{39}{4}\alpha^3-23\alpha\tau\right)c\\
&+\left(18\alpha^2\nu-18\alpha\beta-24\nu\tau\right)c^2\\
&+\left(-\frac{93}{4}\alpha^3+45\alpha\tau\right)c^3
\bigg].
\end{aligned}
}
\tag{8}
\]
This coefficient identity is checked by the standard-library exact-rational companion script over 240 parameter tuples.

## 5. Swirl-dependent \(l=3\) resonance

Using
\[
P_3(c)=\frac12(5c^3-3c),
\qquad
c^3=\frac25P_3(c)+\frac35c,
\]
the degree-three spherical-harmonic component of (8) is
\[
\boxed{
S_3=-\frac{93}{10}\alpha^3+18\alpha\tau.
}
\tag{9}
\]
In particular, this coefficient is independent of both viscosity \(\nu\) and the harmonic pressure-dipole parameter \(\beta\).

For a spherical harmonic \(Y_l\),
\[
\Delta(r^kY_l)
=\big(k(k+1)-l(l+1)\big)r^{k-2}Y_l.
\]
At \(k=-4\), \(l=3\), the coefficient vanishes:
\[
(-4)(-3)-3(4)=0.
\]
Thus \(r^{-4}P_3\) is harmonic. The logarithmic identity is
\[
\Delta(r^{-4}\log r\,P_3)=-7r^{-6}P_3.
\]
Consequently the resonant pressure term is
\[
q_1^{\log}=L_3r^{-4}\log r\,P_3(c),
\]
with
\[
\boxed{
L_3=\frac{S_3}{7}
=\frac{3\alpha}{70}\left(60\tau-31\alpha^2\right).
}
\tag{10}
\]

For the no-swirl case \(\tau=0\), this recovers
\(L_3=-93\alpha^3/70\), the coefficient in the earlier calculation.

For nonzero swirl, however, the first forced \(l=3\) logarithmic pressure term cancels exactly when
\[
\boxed{
\tau=\sigma^2=\frac{31}{60}\alpha^2.
}
\tag{11}
\]
Below this ratio the coefficient has the no-swirl sign (for \(\alpha>0\)); above it the sign reverses. At the threshold the \(l=3\) source is zero. The remaining \(l=0,1,2\) source components are nonresonant at radial pressure degree \(-4\) and can be solved by pure-power terms at this order.

## 6. The associated logarithmic velocity coefficient

The logarithmic pressure gradient is
\[
\nabla q_1^{\log}
=L_3r^{-5}\log r
\left(-4P_3e_r+\nabla_{S^2}P_3\right)
+\text{nonlogarithmic terms}.
\]
For a stationary vector coefficient \(E\),
\[
\mathcal L(r^{-5}\log r\,E)
=r^{-5}\left(-2\log r\,E+\frac12E\right).
\]
The leading logarithmic drift/pressure balance therefore forces
\[
\boxed{
E=\frac{L_3}{2}
\left(-4P_3e_r+\nabla_{S^2}P_3\right).
}
\tag{12}
\]
The Legendre equation
\[
\partial_c((1-c^2)P_3')=-12P_3
\]
also gives \(\nabla\cdot(r^{-5}\log r\,E)=0\). The companion checker verifies this divergence identity and the radial and polar drift/pressure cancellations exactly.

At the tuned swirl ratio (11), \(L_3=0\), so this particular logarithmic velocity coefficient vanishes as well.

## 7. Interpretation and limitations

1. The no-swirl \(l=3\) resonance is not universal among axisymmetric \(r^{-1}\) tails. A swirl amplitude satisfying (11) cancels it at this order.
2. The cancellation threshold is independent of viscosity and of the harmonic \(l=1\) pressure ambiguity.
3. The sign of the swirl does not matter at this order; only \(\sigma^2\) enters.
4. This does **not** prove that the actual discretely self-similar profile has an axisymmetric \(r^{-1}\) tail, has this swirl ratio, or admits the assumed differentiated expansion.
5. This does **not** rule out higher-order logarithms or other angular resonances. It only removes the first \(r^{-4}\log r\,P_3\) coefficient under the stated hypotheses.
6. This does **not** establish a finite-energy solution or finite-time blow-up.

## 8. Next mathematical tasks

- Extract the actual far-field meridional and swirl coefficients from the profile/certificate, if the underlying data become available, and test the ratio \(\sigma^2/\alpha^2=31/60\).
- The next pressure order has no forced l=5 resonance under the polynomial-tail hypotheses; extend the selection rule to higher orders and track free harmonic modes (see DSS_NEXT_ORDER_NO_L5_RESONANCE_20261205.md).
- Extend the calculation to time-periodic or rotating leading coefficients.
- Test compatibility with the profile's vorticity, pressure, and weak-\(L^3\) tails.
- Generalize beyond axisymmetry.

## 9. Reproducibility

From the repository root, run:

    python3 -B research/check_axisymmetric_swirl_pressure_resonance.py
    python3 -B research/test_axisymmetric_swirl_pressure_resonance.py

The checker uses only Python's standard library and exact fractions. It checks 240 parameter tuples; the unit suite contains 17 tests. These are algebraic regression checks for the displayed asymptotic calculation, not verification of a numerical profile or of the blow-up theorem.


## 2026-12-05 exact first-correction audit

The first viscous correction has now been derived directly from the backward self-similar profile equation. With \(K=3\alpha^2/4-\sigma^2\) and \(A=\nu\alpha-\beta\),
\[
F_1=2Ac-2KP_2(c),\qquad G_1=A-Kc,\qquad J_1=\sigma(2\nu-\alpha c).
\]
Using the full cross-convective radial/polar coefficients gives the order-one pressure source's \(P_3\) coefficient
\[
\frac{2\alpha}{5}\left(45\sigma^2-\frac{93}{4}\alpha^2\right).
\]
For \(\alpha\ne0\), the first \(l=3\) resonance cancellation is therefore \(\sigma^2=31\alpha^2/60\). This coefficient is independent of \(\nu\) and the free \(P_1\) pressure parameter \(\beta\).

Important: \(J_1\) contains the even term \(2\nu\sigma\), so the previously considered alternating-parity class is not satisfied for nonzero viscosity and nonzero swirl. The conditional parity filter cannot be used to discard the actual rank-five \(P_5\) global moment. See `DSS_FIRST_CORRECTION_L3_RESONANCE_AUDIT_20261205.md` and its exact-rational checker. This correction supersedes any earlier first-resonance coefficient or unconditional parity interpretation in this note.
