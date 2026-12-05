# Selection rules for the first DSS pressure resonance

**Date:** 2026-12-05

**Classification:** representation-theoretic necessary conditions; not a profile certificate or blow-up result.

## 1. Purpose

The first resonant pressure correction has angular degree \(L=3\), because
\[
\Delta(r^{-4}P_L)=\big(12-L(L+1)\big)r^{-6}P_L,
\qquad
-\Delta(r^{-4}P_L)=\big(L(L+1)-12\big)r^{-6}P_L.
\]
The coefficient of \(-\Delta\) vanishes exactly at \(L=3\). Its logarithmic companion has the positive normalization
\[
-\Delta(r^{-4}\log r\,P_3)=7r^{-6}P_3.
\]

Before computing a large spectral convolution for a discretely self-similar (DSS) profile, we can discard mode combinations that are forbidden by parity, angular-momentum coupling, or discrete rotational symmetry.

These are **necessary selection rules**, not sufficient conditions: a permitted coupling may still have zero coefficient because of the detailed differential operator or tensor contraction.

## 2. Parity of divergence-free poloidal modes

For a scalar spherical harmonic \(Y_{\ell m}\), define the degree-\(-1\) divergence-free poloidal vector harmonic
\[
\mathbf A_{\ell m}(x)=r^{-1}\left(
Y_{\ell m}(\widehat x)\,\widehat r+
\frac{1}{\ell(\ell+1)}\nabla_{S^2}Y_{\ell m}(\widehat x)
\right).
\tag{1}
\]
Since \(\Delta_{S^2}Y_{\ell m}=-\ell(\ell+1)Y_{\ell m}\), direct divergence calculation gives \(\nabla\cdot\mathbf A_{\ell m}=0\).

Under spatial inversion \(x\mapsto-x\),
\[
Y_{\ell m}(-\widehat x)=(-1)^\ell Y_{\ell m}(\widehat x),
\quad
\widehat r\mapsto-\widehat r,
\quad
\nabla_{S^2}Y_{\ell m}(-\widehat x)
=(-1)^{\ell+1}\nabla_{S^2}Y_{\ell m}(\widehat x).
\]
Consequently,
\[
\mathbf A_{\ell m}(-x)=(-1)^{\ell+1}\mathbf A_{\ell m}(x).
\tag{2}
\]

If vector fields \(u,v\) have inversion parities \(p_u,p_v\), then
\[
((u\cdot\nabla)v)(-x)=-p_up_v\,((u\cdot\nabla)v)(x),
\]
and taking divergence reverses parity once more. Applying this to (2) yields:

| Contribution to pressure source | Scalar parity | Necessary condition for \(L=3\) |
|---|---|---|
| Viscous cross term from velocity modes \(\ell_i,\ell_j\) | \((-1)^{\ell_i+\ell_j}\) | \(\ell_i+\ell_j\) odd |
| Cubic nonlinear triad \(\ell_i,\ell_j,\ell_k\) | \((-1)^{\ell_i+\ell_j+\ell_k}\) | \(\ell_i+\ell_j+\ell_k\) odd |
| Cross term with a harmonic pressure mode of degree \(L_h\) and velocity mode \(\ell_i\) | \((-1)^{\ell_i+L_h}\) | \(\ell_i+L_h\) odd |

The pressure source at \(L=3\) is odd under inversion, which gives the final column.

For the pressure dipole \(L_h=1\), the last rule requires an even velocity degree. Combining parity with the triangle rule below gives \(\ell_i=2\) or \(4\) as the only poloidal degrees that can couple with a dipole into \(L=3\).

## 3. Rotational and azimuthal selection

An SO(3)-equivariant bilinear map from degrees \(\ell_i,\ell_j\) into scalar degree \(L\) can be nonzero only if
\[
|\ell_i-\ell_j|\le L\le\ell_i+\ell_j,
\qquad
m_i+m_j=M.
\tag{3}
\]
For a scalar pressure output of the pair map, the parity condition is equivalently
\[
\ell_i+\ell_j+L\quad\text{even}.
\tag{4}
\]

For a cubic triad, there must be an intermediate degree \(J\) satisfying
\[
|\ell_i-\ell_j|\le J\le\ell_i+\ell_j,\qquad
\ell_i+\ell_j+J\ \text{even},
\]
\[
|J-\ell_k|\le L\le J+\ell_k,\qquad
J+\ell_k+L\ \text{even},
\tag{5}
\]
with the intermediate azimuthal index
\[
m_J=m_i+m_j,\qquad |m_J|\le J,\qquad m_J+m_k=M.
\tag{6}
\]
Equations (5) imply the total parity condition
\(\ell_i+\ell_j+\ell_k+L\) even.

These conditions apply to the poloidal vector harmonics because the Navier–Stokes operators are rotationally equivariant: derivatives and tensor contractions do not break the SO(3) representation selection rules.

## 4. Consequence of discrete rotational symmetry

Suppose the profile is invariant under rotation by \(2\pi/N\) about an axis. Its allowed azimuthal indices satisfy
\[
m\equiv0\pmod N.
\]
The pressure resonance has \(L=3\), so \(|M|\le3\). If \(N\ge4\), the only allowed output is therefore
\[
M=0.
\tag{7}
\]
Thus the resonant \(L=3\) pressure component is axisymmetric even when the velocity profile itself is not axisymmetric. Non-axisymmetric velocity modes can still contribute when their azimuthal indices cancel.

Examples for \(N=38\):

- A pair \((\ell,m)=(38,38)\) and \((39,-38)\) can couple to \((L,M)=(3,0)\): the triangle and parity conditions both hold.
- A pair \((38,38)\) and \((38,-38)\) cannot couple to \(L=3\): the triangle condition holds, but parity fails.
- A cubic triad \((38,38),(38,-38),(3,0)\) passes the necessary selection rules for \(L=3,M=0\).
- Replacing the final \((3,0)\) mode by \((2,0)\) fails the total parity condition.

This is a crucial warning against truncating to low-degree axisymmetric velocity modes: high-degree non-axisymmetric modes can feed low-degree axisymmetric pressure through azimuthal cancellation.

## 5. Connection with the two-mode calculation

For the stationary axisymmetric \(l=1+l=2\) tail, the exact coefficient obtained in the companion audit is
\[
g_3=-\frac{
279a_1^3+307a_1a_2^2-1296\nu a_1a_2+180\beta a_2
}{30}.
\]
Every monomial obeys the selection rules:

- \(a_1^3\): \(1+1+1=3\) is odd;
- \(a_1a_2^2\): \(1+2+2=5\) is odd;
- \(\nu a_1a_2\): \(1+2=3\) is odd;
- \(\beta a_2\): \(1+2=3\) is odd, with the pressure dipole carrying \(L_h=1\).

Terms with even total degree, such as \(a_1^2a_2\) or \(a_2^3\), are forbidden in the \(L=3\) projection. The absence of a pure-\(l=2\), zero-dipole \(L=3\) resonance is therefore a parity consequence, not an accidental cancellation.

## 6. Practical mode-pruning algorithm

Before evaluating any Clebsch–Gordan/Gaunt coefficients for the \(L=3\) pressure source:

1. Keep only velocity modes with azimuthal indices allowed by the profile's discrete symmetry.
2. Require the azimuthal indices of each pair/triad to sum to \(M=0\) when \(N\ge4\).
3. Apply the pair triangle rule (3) or the intermediate-degree test (5).
4. Apply the odd-total-degree condition for the relevant viscous, cubic, or harmonic-pressure contribution.
5. Compute actual tensor/differential coefficients only for surviving combinations.
6. Treat a surviving combination as merely permitted until its coefficient is explicitly evaluated.

The companion integer-only checker enumerates these necessary conditions and includes the \(N=38\) examples above.

## 7. Scope and limitations

This note concerns poloidal vector spherical harmonics and the first \(L=3\), \(r^{-6}\) scalar pressure source. It does not compute any Navier–Stokes profile coefficients, establish that a particular profile has \(C_{38}\) symmetry, prove that a permitted coefficient is nonzero, or settle the existence of a singularity. If toroidal modes are present, their inversion parity and coupling channels must be included separately before applying the same pruning procedure.


## Candidate-specific C19/D19 correction

The (N=38) examples above are illustrative for a different, stronger cyclic rotational symmetry. The Alpöge–Buckmaster profile has pure spatial rotational subgroup (C_{19}), together with a perpendicular half-turn generating (D_{19}); its half-period rotation by (pi/19) is a space-time screw symmetry, not a pure (C_{38}) spatial symmetry. In logarithmic radius it imposes (nequiv jpmod2) on modes (m=19j). Combining this with (D_{19}) shows that the (L=3) pressure harmonic is forbidden and that the first possible zero-frequency odd pressure resonance is (ell=39, |m|=38). See `DSS_D19_SPATIOTEMPORAL_PRESSURE_RESONANCE_GAP_20261205.md`; the generic finite-group statements above remain unchanged.
