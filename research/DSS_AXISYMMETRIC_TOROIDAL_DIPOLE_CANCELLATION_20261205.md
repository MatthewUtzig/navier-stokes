# Axisymmetric toroidal–pressure-dipole cancellation at the L=3 resonance

**Date:** 2026-12-05
**Classification:** exact structural cancellation in the stationary axisymmetric cross term; not a global profile result.

## 1. Motivation

The toroidal parity note identifies \(T_3\) as parity- and triangle-permitted to interact with a pressure dipole \(q_h=\beta r^{-2}P_1(\cos\theta)\) in the first \(L=3\) pressure source. “Permitted” is only a necessary representation-theoretic condition. In the axisymmetric \(m=0\) channel, the actual differential cross term is purely toroidal and has identically zero divergence. Thus this particular candidate coupling contributes no scalar pressure source.

This is especially relevant when a profile has \(C_N\) rotational symmetry with \(N\ge4\): the \(L=3\) pressure output must have \(M=0\), and the pressure dipole is also \(M_h=0\). A toroidal mode paired with that dipole must therefore have \(m=0\), precisely the channel covered below.

## 2. Exact calculation for any axisymmetric toroidal mode

Let \(c=\cos\theta\), \(s=\sin\theta\), and take an axisymmetric toroidal velocity mode
\[
a=a_\phi e_\phi,\qquad a_\phi=r^{-1}F(c),
\]
where \(F\) is any smooth angular profile. Let
\[
q_h=\beta r^{-2}c,\qquad
C_h=\nabla q_h=r^{-3}(-2\beta c\,e_r-\beta s\,e_\theta).
\tag{1}
\]

For axisymmetric spherical basis vectors,
\[
\partial_\phi e_r=s e_\phi,\qquad
\partial_\phi e_\theta=c e_\phi,\qquad
\partial_\theta e_\phi=0.
\]
The first cross term is
\[
(a\cdot\nabla)C_h
=\frac{a_\phi}{rs}\partial_\phi C_h
=-3\beta r^{-5}cF(c)e_\phi.
\tag{2}
\]
The second is
\[
(C_h\cdot\nabla)a
=\left(C_{h,r}\partial_r a_\phi+
\frac{C_{h,\theta}}{r}\partial_\theta a_\phi\right)e_\phi
=\beta r^{-5}\big(2cF(c)+s^2F'(c)\big)e_\phi.
\tag{3}
\]
Adding (2) and (3),
\[
\boxed{
(a\cdot\nabla)C_h+(C_h\cdot\nabla)a
=\beta r^{-5}\big(-cF(c)+s^2F'(c)\big)e_\phi.
}
\tag{4}
\]

The result is purely azimuthal and axisymmetric. Its divergence is therefore
\[
\nabla\cdot\left(f(r,\theta)e_\phi\right)
=\frac{1}{r\sin\theta}\partial_\phi f(r,\theta)=0.
\tag{5}
\]
So the pressure-Poisson source from this cross term vanishes identically, for every smooth axisymmetric toroidal profile \(F\), not just for \(T_3\).

## 3. Explicit \(T_3\) expression

For the standard axisymmetric toroidal harmonic,
\[
F(c)=\partial_\theta P_3(c)=-sP_3'(c),
\qquad P_3(c)=\frac{5c^3-3c}{2}.
\]
Using \(F' = cP_3'/s-sP_3''\), equation (4) becomes
\[
\beta r^{-5}s\left(2cP_3'(c)-s^2P_3''(c)\right)e_\phi.
\]
Since \(P_3'=(15c^2-3)/2\) and \(P_3''=15c\),
\[
\boxed{
(a\cdot\nabla)C_h+(C_h\cdot\nabla)a
=6\beta r^{-5}s\,c(5c^2-3)e_\phi,
\qquad
\nabla\cdot(\cdots)=0.
}
\tag{6}
\]
The cross term is generally nonzero as a velocity correction, but it cannot generate any pressure harmonic because it is divergence-free.

## 4. Consequence for the selection-rule audit

The parity/triangle filter correctly marks \(T_{30}\) paired with the axisymmetric pressure dipole as *not forbidden*. Equation (5) shows that the exact scalar pressure coupling nevertheless vanishes. Thus:

- do not count this \(T_{30}\)-dipole channel as a nonzero \(L=3\) pressure forcing;
- for \(C_N\), \(N\ge4\), the \(L=3,M=0\) dipole interaction with toroidal velocity is forced into this axisymmetric channel and vanishes;
- toroidal modes can still contribute through other viscous pairs, nonlinear triads, non-axisymmetric outputs when symmetry allows them, or higher-order terms.

This is a concrete example of why parity and Clebsch–Gordan rules are only pruning conditions. Surviving channels must be evaluated with the actual differential operator.

## 5. Reproducibility and scope

The companion checker builds Legendre polynomials with exact rational coefficients and verifies the \(T_3\) angular expression in (6). The zero-divergence step follows analytically from (5). The result is local to the stationary cross term (4). It does not determine the profile's pressure dipole, prove the existence of a DSS profile, or establish blow-up.
