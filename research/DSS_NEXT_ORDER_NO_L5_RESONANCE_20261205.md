# No forced \(l=5\) pressure resonance at the next axisymmetric DSS order

**Date:** 2026-12-05
**Status:** conditional selection-rule result with exact-rational polynomial regression.
**Purpose:** determine whether the next pressure equation after the \(r^{-4}\) pressure correction forces a second logarithmic resonance.

## 1. Setup and scope

Use the unforced backward-similarity profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+\mathcal LW+\nabla q=0,
\qquad \nabla\cdot W=0,
\qquad
\mathcal L=\tfrac12(y\cdot\nabla+1).
\]
Assume the stationary, axisymmetric, differentiated expansion
\[
W=a+C+D+\cdots,
\]
where \(a\) is homogeneous of degree \(-1\), \(C\) of degree \(-3\), and \(D\) of degree \(-5\). Use the swirl-inclusive leading tail and first correction from AXISYMMETRIC_SWIRL_PRESSURE_RESONANCE_20261205.md.

The earlier pressure-dipole parameter \(\beta\) is taken constant in similarity time in that stationary coefficient calculation. If \(\beta\) varies, its time derivative enters the \(r^{-3}\) profile equation and must be included separately.

Write \(c=\cos\theta\), \(h=\sin\theta\), and use the spherical-component polynomial representation
\[
\begin{aligned}
a&=r^{-1}\left(A(c)e_r+hB(c)e_\theta+hK(c)e_\phi\right),\\
C&=r^{-3}\left(F(c)e_r+hG(c)e_\theta+hJ(c)e_\phi\right),\\
D&=r^{-5}\left(P(c)e_r+hQ(c)e_\theta+hR(c)e_\phi\right).
\end{aligned}
\tag{1}
\]
For the leading swirl tail, \(A=\alpha c\), \(B=-\alpha/2\), and \(K=\sigma\).

The first correction has
\[
\deg F\leq2,\qquad \deg G\leq1,\qquad \deg J\leq1.
\tag{2}
\]
At the next order, the \(r^{-4}\) pressure source has angular degree at most three. Its particular solution, its possible logarithmic \(l=3\) term, and its free harmonic \(r^{-4}P_3\) addition have gradients with
\[
\deg P\leq3,\qquad \deg Q\leq2,\qquad \deg R\leq2.
\tag{3}
\]
The \(r^{-5}\) correction \(D\) therefore lies in this polynomial class. The free \(l=3\) pressure mode is included, not discarded.

## 2. The pressure source at radial order \(r^{-8}\)

Because \(C\) and \(D\) are divergence-free, the divergence of the viscous and time-derivative terms vanishes. The pressure source at this order is therefore
\[
\mathcal S_2
=\nabla\cdot\left((a\cdot\nabla)D+(D\cdot\nabla)a+(C\cdot\nabla)C\right).
\tag{4}
\]
It has radial decay \(r^{-8}\). We show that its angular polynomial degree is at most four.

## 3. Cross-interaction of \(a\) and \(D\)

For
\[
D=r^{-5}(Pe_r+hQe_\theta+hRe_\phi),
\]
direct spherical-coordinate differentiation gives
\[
(a\cdot\nabla)D+(D\cdot\nabla)a
=r^{-7}\left(B_{aD}e_r+hH_{aD}e_\theta+\text{azimuthal component}\right),
\]
where
\[
\boxed{
\begin{aligned}
B_{aD}&=-6\alpha cP
+\frac{\alpha}{2}(1-c^2)P'
-2\sigma(1-c^2)R,\\
H_{aD}&=-5\alpha cQ
+\frac{\alpha}{2}(1-c^2)Q'
-2\sigma cR.
\end{aligned}
}
\tag{5}
\]
The divergence is
\[
r^{-8}\left[-5B_{aD}
-\partial_c((1-c^2)H_{aD})\right].
\tag{6}
\]
From (3), \(B_{aD}\) has degree at most four and \(H_{aD}\) degree at most three. Thus (6) has degree at most four.

This bound includes arbitrary coefficients in \(P,Q,R\), including the contribution of a free \(l=3\) harmonic pressure term and a logarithmic \(l=3\) velocity coefficient.

## 4. Self-interaction of \(C\)

For
\[
C=r^{-3}(Fe_r+hGe_\theta+hJe_\phi),
\]
the self-interaction has radial and polar components
\[
(C\cdot\nabla)C
=r^{-7}\left(B_{CC}e_r+hH_{CC}e_\theta+\text{azimuthal component}\right),
\]
with
\[
\boxed{
\begin{aligned}
B_{CC}&=-3F^2-(1-c^2)GF'-(1-c^2)(G^2+J^2),\\
H_{CC}&=-2FG+cG^2-(1-c^2)GG'-cJ^2.
\end{aligned}
}
\tag{7}
\]
By (2), \(B_{CC}\) has degree at most four and \(H_{CC}\) degree at most three. Hence
\[
\nabla\cdot((C\cdot\nabla)C)
=r^{-8}\left[-5B_{CC}
-\partial_c((1-c^2)H_{CC})\right]
\tag{8}
\]
also has degree at most four.

Combining (6) and (8),
\[
\boxed{\deg_c\mathcal S_2\leq4.}
\tag{9}
\]
This is an algebraic degree bound, not a numerical observation.

## 5. Consequence for the next pressure resonance

The next pressure coefficient has radial degree \(-6\). For a spherical harmonic \(P_l\),
\[
-\Delta(r^{-6}P_l)
=\big(l(l+1)-30\big)r^{-8}P_l.
\tag{10}
\]
The only resonant angular degree is \(l=5\), since
\[
5(5+1)=30.
\]
But (9) says that the source has no spherical harmonics above degree four. In particular, its \(l=5\) projection vanishes.

Therefore:

\[
\boxed{
\text{No }r^{-6}\log r\,P_5
\text{ pressure term is forced at this order.}
}
\tag{11}
\]

This conclusion holds whether the first \(l=3\) logarithmic coefficient is nonzero or is cancelled by the swirl ratio \(\sigma^2/\alpha^2=31/60\). Logarithmic radial factors do not change the angular degree bounds.

## 6. Important qualification: free harmonic modes

Equation (11) does **not** exclude adding a homogeneous harmonic pressure term proportional to \(r^{-6}P_5\). The local pressure Poisson equation does not determine that coefficient. Its value, if any, must be fixed by global matching, boundary conditions, or the full profile construction.

Nor does this result exclude resonances at higher orders, where free harmonic modes may interact with other angular components.

## 7. Research implications

1. The first \(l=3\) pressure resonance is special: the next pressure source has no \(l=5\) component under the stated polynomial-tail assumptions.
2. This remains true with nonzero swirl, with a free \(l=3\) pressure mode at the preceding order, and with a logarithmic \(l=3\) velocity coefficient.
3. The swirl cancellation is not required for this next-order selection rule.
4. The result narrows the asymptotic expansion but does not establish existence of the DSS profile, smooth finite-energy initial data, or blow-up.

## 8. Next tasks

- Determine whether global matching fixes the free \(r^{-6}P_5\) pressure coefficient to zero or to a nonzero value.
- Continue the angular selection analysis at the next orders, explicitly tracking free harmonic modes.
- Check whether non-axisymmetric modes can introduce resonant angular degrees absent in the axisymmetric class.
- Extract actual far-field coefficients from the profile certificate when the required numerical data are available.

## 9. Reproducibility

From the repository root, run:

    python3 -B research/check_dss_next_order_no_l5_resonance.py
    python3 -B research/test_dss_next_order_no_l5_resonance.py

The checker uses exact fractions and 256 deterministic polynomial samples. The unit suite additionally checks every monomial basis interaction for the bilinear cross term and the polarized quadratic self-interaction. The unit suite contains 19 tests. These are algebraic regression checks supporting the degree argument, not a numerical-profile verification or a blow-up proof.
