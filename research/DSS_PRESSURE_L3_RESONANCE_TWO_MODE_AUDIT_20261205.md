# Two-mode axisymmetric pressure resonance audit

**Date:** 2026-12-05
**Classification:** exact formal-asymptotic coefficient calculation with rational regression; not a profile certificate or blow-up result.

## 1. Main finding

The nonzero \(r^{-4}\log r\,P_3\) pressure coefficient found for a pure \(l=1\) leading tail is **not universal** across axisymmetric no-swirl \(r^{-1}\) tails. Add a quadrupole \(l=2\) component and the first \(l=3\) resonant source becomes
\[
\boxed{
g_3=-\frac{279a_1^3+307a_1a_2^2-1296\nu a_1a_2+180\beta a_2}{30}.
}
\tag{1}
\]
Here \(\beta\) is the coefficient of a decaying harmonic pressure dipole in the outer pressure expansion. It is not the ordinary additive-constant pressure gauge; its value must be fixed by global pressure matching.

The resonant pressure correction is
\[
q_{1,\mathrm{res}}=L_3r^{-4}\log r\,P_3(\cos\theta),
\qquad
L_3=\frac{g_3}{7}.
\tag{2}
\]
Thus a no-\(l=3\)-log expansion at this order requires
\[
279a_1^3+307a_1a_2^2-1296\nu a_1a_2+180\beta a_2=0.
\tag{3}
\]

The pure dipole result is recovered when \(a_2=0\):
\(g_3=-93a_1^3/10\), independent of \(\beta\). But for a pure quadrupole \(a_1=0\), the \(l=3\) resonance vanishes when \(\beta=0\). For mixed modes, viscosity and the pressure dipole enter the compatibility condition. The actual DSS tail must therefore be extracted before claiming that the \(l=3\) logarithm is forced.

## 2. Two-mode divergence-free leading tail

Put \(c=\cos\theta\), \(s=\sin\theta=\sqrt{1-c^2}\), and
\[
P_1(c)=c,\qquad P_2(c)=\frac{3c^2-1}{2}.
\]
Consider the stationary axisymmetric no-swirl homogeneous field
\[
a(r,\theta)=r^{-1}\left(A(c)e_r+sB(c)e_\theta\right),
\]
with
\[
A(c)=a_1P_1(c)+a_2P_2(c),\qquad
B(c)=-\frac{a_1}{2}-\frac{a_2c}{2}.
\tag{4}
\]
The relation \(A-\partial_c[(1-c^2)B]=0\) verifies \(\nabla\cdot a=0\). The tangential coefficient is the poloidal vector-spherical-harmonic coefficient \(a_\ell/[\,\ell(\ell+1)\,]\partial_\theta P_\ell\) for each mode.

All coefficients \(a_1,a_2,\nu,\beta\) are treated as constants in this calculation. A time-dependent leading mode or pressure dipole introduces additional similarity-time derivative terms and is not covered by (1).

## 3. Leading convection and pressure

Write
\[
(a\cdot\nabla)a
=r^{-3}\left(N_{0,r}(c)e_r+sH_0(c)e_\theta\right).
\]
Direct spherical-component differentiation gives
\[
N_{0,r}=-A^2-(1-c^2)(BA'+B^2),
\qquad
H_0=cB^2-(1-c^2)BB'.
\tag{5}
\]
The pressure source is
\[
-\Delta q_0=\nabla\cdot((a\cdot\nabla)a)=r^{-4}S_0(c),
\qquad
S_0=-N_{0,r}-\partial_c[(1-c^2)H_0].
\]
For (4), exact expansion gives
\[
S_0=
a_1^2\left(2c^2-\frac12\right)
+a_1a_2\left(\frac{15}{2}c^3-\frac92c\right)
+a_2^2\left(6c^4-5c^2+\frac12\right).
\tag{6}
\]
Its Legendre coefficients are
\[
S_0=
\frac{5a_1^2+a_2^2}{30}P_0
+\frac{2(14a_1^2+a_2^2)}{21}P_2
+3a_1a_2P_3
+\frac{48a_2^2}{35}P_4.
\tag{7}
\]
In particular, the \(P_1\) coefficient vanishes, so the leading pressure equation has no \(l=1\) obstruction at radial order \(r^{-4}\).

Writing \(q_0=r^{-2}Q(c)\), the operator is
\[
-\Delta(r^{-2}Q)=r^{-4}(-2Q-\Delta_{S^2}Q).
\]
A particular solution, including the decaying harmonic dipole, is
\[
Q=
-\frac{5a_1^2+a_2^2}{60}P_0
+\frac{14a_1^2+a_2^2}{42}P_2
+\frac{3a_1a_2}{10}P_3
+\frac{8a_2^2}{105}P_4
+\beta P_1.
\tag{8}
\]
The \(P_1\) term is harmonic because \((\Delta_{S^2}+2)P_1=0\).

## 4. The first velocity correction

For the poloidal modes in (4), direct vector-Laplacian calculation gives
\[
\Delta a=r^{-3}\left[
(-2a_1P_1-6a_2P_2)e_r
+s(-a_1-3a_2c)e_\theta
\right].
\tag{9}
\]
One way to check (9) is to convert to cylindrical components
\[
a_\rho=r^{-1}s(A+cB),\qquad
a_z=r^{-1}\big(cA-(1-c^2)B\big),
\]
apply
\[
\Delta a_\rho=
\left(\partial_{\rho\rho}+\rho^{-1}\partial_\rho+
\partial_{zz}-\rho^{-2}\right)a_\rho,\quad
\Delta a_z=
\left(\partial_{\rho\rho}+\rho^{-1}\partial_\rho+
\partial_{zz}\right)a_z,
\]
and transform back to \((e_r,e_\theta)\).

Let the stationary \(r^{-3}\) correction be
\[
C=r^{-3}(C_r(c)e_r+sG(c)e_\theta)
=-\nu\Delta a+(a\cdot\nabla)a+\nabla q_0.
\]
Equations (5), (8), and (9) give
\[
C_r=-\nu(-2a_1P_1-6a_2P_2)+N_{0,r}-2Q,
\qquad
G=\nu(a_1+3a_2c)+H_0-Q'.
\tag{10}
\]
The harmonic dipole contributes \(C_{r,h}=-2\beta c\) and \(G_h=-\beta\). Direct substitution verifies \(\nabla\cdot C=0\).

The coefficient \(C\) is fixed by the backward similarity-profile equation, not by a steady physical-space expansion. With
\[
\partial_s W+\frac12(y\cdot\nabla)W+\frac12W+(W\cdot\nabla)W
=-\nabla P+\nu\Delta W,
\]
the dilation operator \(\frac12(y\cdot\nabla+1)\) acts on a homogeneous \(r^{-k}\) term by the scalar \((1-k)/2\). It vanishes on \(a r^{-1}\), equals \(-1\) on \(C r^{-3}\), and equals \(-2\) on the next coefficient \(D r^{-5}\). Thus the \(r^{-3}\) equation is
\[
-C+(a\cdot\nabla)a+\nabla q_0-\nu\Delta a=0,
\]
which gives (10).

For the stationary formal expansion
\[
W=a r^{-1}+C r^{-3}+D r^{-5}+\cdots,\qquad
P=q_0 r^{-2}+q_1 r^{-4}+\cdots,
\]
the \(r^{-5}\) equation is
\[
-2D+(a\cdot\nabla)C+(C\cdot\nabla)a+\nabla q_1-\nu\Delta C=0.
\]
Because \(D\) and \(C\) are divergence-free, taking divergence yields
\[
-\Delta q_1=\nabla\cdot\big((a\cdot\nabla)C+(C\cdot\nabla)a\big).
\]
This explains why the cross-interaction in Section 5 determines the next pressure source without requiring the explicit coefficient \(D\). A similarity-time-dependent leading coefficient adds \(\partial_s a\) and \(\partial_s C\) terms at their respective orders; those terms are excluded by the stationary-coefficient hypothesis here.

## 5. Cross-interaction and resonant projection

The next quadratic cross-interaction is
\[
(a\cdot\nabla)C+(C\cdot\nabla)a
=r^{-5}(B_r(c)e_r+sH(c)e_\theta),
\]
where
\[
B_r=-4AC_r-(1-c^2)(BC_r'+GA'+2BG),
\]
\[
H=-2AG+2cBG-(1-c^2)(BG'+GB').
\tag{11}
\]
As an independent check of (11), convert both fields to cylindrical components:
\[
a_\rho=r^{-1}s(A+cB),\quad a_z=r^{-1}(cA-(1-c^2)B),
\]
\[
C_\rho=r^{-3}s(C_r+cG),\quad C_z=r^{-3}(cC_r-(1-c^2)G).
\]
For axisymmetric no-swirl fields the cylindrical directional derivative has components
\((a\cdot\nabla C)_\rho=a_\rho\partial_\rho C_\rho+a_z\partial_z C_\rho\) and
\((a\cdot\nabla C)_z=a_\rho\partial_\rho C_z+a_z\partial_z C_z\), with the analogous expressions after swapping \(a,C\). There are no azimuthal basis-rotation terms because both azimuthal components vanish. Transforming the sum back to \((e_r,e_\theta)\) reproduces (11).

Its divergence is
\[
\nabla\cdot\big((a\cdot\nabla)C+(C\cdot\nabla)a\big)
=r^{-6}G_1(c),
\qquad
G_1=-3B_r-\partial_c[(1-c^2)H].
\tag{12}
\]
Projecting onto \(P_3\) with
\[
[g]_{P_3}=\frac72\int_{-1}^{1}g(c)P_3(c)\,dc
\]
and using (4), (8), and (10) yields exactly (1). The companion checker evaluates every polynomial operation and the Legendre projection using only **fractions.Fraction**; no floating-point arithmetic or external package is used.

At radial exponent \(-4\),
\[
-\Delta(r^{-4}\log r\,P_3)=7r^{-6}P_3,
\]
because \(4\cdot3=3\cdot4\). Therefore the resonant pressure coefficient is (2). All other spherical-harmonic degrees at this radial order are nonresonant for the scalar Laplacian.

## 6. Exact cancellation cases

1. **Pure \(l=1\):** \(a_2=0\) gives \(g_3=-93a_1^3/10\), recovering the previous one-mode calculation.
2. **Pure \(l=2\):** \(a_1=0,\ \beta=0\) gives \(g_3=0\). The first \(P_3\) pressure logarithm is not forced at this order.
3. **Mixed nonzero modes:** with \(\beta=0,\ a_1=\nu,\ a_2=\kappa\nu\), condition (3) reduces to
   \[
   307\kappa^2-1296\kappa+279=0.
   \]
   Its discriminant is \(1{,}337{,}004>0\), and both roots
   \[
   \kappa_\pm=\frac{1296\pm\sqrt{1{,}337{,}004}}{614}
   \]
   are positive. Thus even with \(a_1,a_2\ne0\), the \(P_3\) resonance can cancel algebraically for positive \(\nu\) in this two-mode ansatz.

These are coefficient-matching examples, not assertions that the full profile realizes any one of these tails. In particular, \(\beta\) is fixed by global pressure matching and cannot be chosen freely unless the global problem leaves that coefficient free.

## 7. Consequence for the DSS profile audit

The pure-\(l=1\) coefficient \(-93/70\,a_1^3\) is a correct special case, but it is not a universal obstruction for all axisymmetric no-swirl tails. A profile-specific pressure-resonance argument must:

1. extract at least the \(l=1\) and \(l=2\) leading tail coefficients;
2. determine the harmonic pressure-dipole coefficient from the global pressure normalization/matching;
3. evaluate the compatibility polynomial (3);
4. if it vanishes, continue to the next radial order and all remaining resonant harmonics;
5. include similarity-time derivatives if any leading coefficient is time-dependent.

This calculation therefore narrows, rather than closes, the pressure-resonance question. It prevents the one-mode logarithm from being promoted to a universal no-go theorem without an angular-tail hypothesis.

## 8. Scope

The calculation is conditional on the stationary two-mode outer ansatz and the stated pressure expansion. It does not establish that the Alpöge–Buckmaster profile has this form, determine its coefficients, prove that a logarithmic correction is absent at all orders, or construct a Navier–Stokes solution. It is an exact formal-asymptotic compatibility test.

**Reproducibility:** run **python3 -B research/check_dss_pressure_l3_resonance_two_mode.py** from the repository root. The checker uses only the Python standard library and exact rational coefficients.


## 9. Independent cylindrical-coordinate regression

A second checker, check_dss_pressure_l3_resonance_cylindrical.py, reconstructs the first velocity correction's vector Laplacian from the cylindrical component operators and independently computes the quadratic cross-interaction using direct (rho,z) directional derivatives. It then transforms the result back to spherical components and compares the radial and tangential polynomials with (11).

The checker uses exact fractions.Fraction arithmetic and tests 226 deterministic rational parameter choices, including signed l=1 and l=2 amplitudes, positive viscosities, and nonzero harmonic pressure dipoles. It verifies agreement of the cylindrical and spherical vector-Laplacian/cross-interaction coefficients and recovers the stated P3 resonance polynomial in every case.

This is an independent coordinate-level algebra regression, not a symbolic proof for all parameter values, not a profile certificate, and not a blow-up result. Run it with:

    python3 -B research/check_dss_pressure_l3_resonance_cylindrical.py
