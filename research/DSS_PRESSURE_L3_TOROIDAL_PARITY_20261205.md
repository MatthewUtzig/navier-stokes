# Toroidal parity in the DSS pressure L=3 resonance

**Date:** 2026-12-05
**Classification:** exact inversion-parity selection rules for poloidal and toroidal vector harmonics; necessary conditions only.

## 1. Why this extension matters

The preceding L=3 selection-rule note treats divergence-free poloidal modes. A general three-dimensional incompressible profile can also contain toroidal modes (including swirl). Their inversion parity differs by one sign from the poloidal family, so applying poloidal-only degree-parity rules to a general profile can incorrectly discard permitted couplings.

This note extends the first \(r^{-6}P_3\) pressure-source parity filter to both vector-harmonic families.

## 2. Vector-harmonic parities

Let \(Y_{\ell m}\) be a scalar spherical harmonic. Define
\[
\mathbf P_{\ell m}
=r^{-1}\left(
Y_{\ell m}\widehat r+
\frac{1}{\ell(\ell+1)}\nabla_{S^2}Y_{\ell m}
\right),
\qquad
\mathbf T_{\ell m}
=r^{-1}\widehat r\times\nabla_{S^2}Y_{\ell m}.
\tag{1}
\]
The poloidal field \(\mathbf P_{\ell m}\) and toroidal field \(\mathbf T_{\ell m}\) are both divergence-free. Under inversion,
\[
Y_{\ell m}(-\widehat x)=(-1)^\ell Y_{\ell m}(\widehat x),
\quad
\widehat r(-x)=-\widehat r(x),
\quad
\nabla_{S^2}Y_{\ell m}(-\widehat x)
=(-1)^{\ell+1}\nabla_{S^2}Y_{\ell m}(\widehat x).
\]
Therefore
\[
\boxed{
p(\mathbf P_{\ell m})=(-1)^{\ell+1},
\qquad
p(\mathbf T_{\ell m})=(-1)^\ell.
}
\tag{2}
\]
Here \(p(V)\) means \(V(-x)=p(V)V(x)\).

A scalar pressure harmonic of degree \(L_h\) has parity \(p(q_{L_h})=(-1)^{L_h}\).

## 3. General parity conditions for the L=3 pressure source

For any vector fields \(u,v\) with inversion parities \(p_u,p_v\),
\[
p((u\cdot\nabla)v)=-p_up_v,\qquad
p(\nabla\cdot F)=-p_F,\qquad
p(\Delta u)=p_u.
\]
The \(L=3\) scalar pressure component has odd parity, \((-1)^3=-1\). Thus the following contributions can survive the parity filter only under these conditions:

| Contribution | Pressure-source parity | L=3 condition |
|---|---|---|
| Viscous cross term from velocity modes \(i,j\) | \(p_i p_j\) | \(p_i p_j=-1\) |
| Cubic nonlinear triad \(i,j,k\) | \(-p_i p_j p_k\) | \(p_i p_j p_k=+1\) |
| Cross term with a harmonic pressure mode \(L_h\) and velocity mode \(i\) | \(-p_i(-1)^{L_h}\) | \(p_i(-1)^{L_h}=+1\) |

These rules are independent of whether each velocity mode is poloidal or toroidal. Combine them with the SO(3) triangle conditions and azimuthal-index sums from the preceding selection-rule note.

## 4. Useful specializations

### Viscous pair

- \(P_{\ell_i}\) with \(P_{\ell_j}\): allowed by parity iff \(\ell_i+\ell_j\) is odd.
- \(T_{\ell_i}\) with \(T_{\ell_j}\): allowed by parity iff \(\ell_i+\ell_j\) is odd.
- \(P_{\ell_i}\) with \(T_{\ell_j}\): allowed by parity iff \(\ell_i+\ell_j\) is even.

The triangle and azimuthal conditions may still rule out any of these.

### Cubic triad

The mode-family signs matter in addition to the degrees:

- \(P_iP_jP_k\): allowed by parity iff \(i+j+k\) is odd.
- \(P_iP_jT_k\): allowed by parity iff \(i+j+k\) is even.
- \(P_iT_jT_k\): allowed by parity iff \(i+j+k\) is odd.
- \(T_iT_jT_k\): allowed by parity iff \(i+j+k\) is even.

The order of the modes is immaterial to the parity test.

### Harmonic pressure dipole

For \(L_h=1\), the condition is \(p_i=-1\). Hence the velocity modes that can couple with a pressure dipole into \(L=3\) are:

- poloidal modes of even degree (\(P_2,P_4,\ldots\));
- toroidal modes of odd degree (\(T_1,T_3,\ldots\)).

The triangle rule \(|\ell_i-1|\le3\le\ell_i+1\) narrows the parity-and-triangle survivors to \(P_2,P_4,T_3\). This is only a necessary filter: the companion axisymmetric cancellation note proves that the \(T_{30}\)-dipole cross term is purely toroidal and has zero divergence. Under \(C_N\), \(N\ge4\), the \(L=3\) output and pressure dipole are both axisymmetric, so this particular toroidal dipole channel vanishes. The poloidal \(P_2,P_4\) channels still require actual coefficient evaluation.

## 5. Examples checked by the companion integer-only program

- \(P_2\) paired with \(T_2\) can pass the L=3 parity and triangle tests; \(P_2\) paired with \(P_2\) cannot.
- The cubic triad \(P_2,T_2,T_1\) passes the L=3 parity and triangle tests; \(P_2,P_2,P_2\) does not.
- A pressure dipole passes the L=3 parity/triangle tests with \(P_2,P_4,T_3\), but not with \(T_2\) or \(P_3\). The axisymmetric \(T_{30}\) cross term is nevertheless divergence-free and gives no pressure source; see `DSS_AXISYMMETRIC_TOROIDAL_DIPOLE_CANCELLATION_20261205.md`.

“Passes” means only that parity and representation theory do not force the coefficient to vanish. The actual differential coupling coefficient may still be zero.

## 6. Consequence for a full DSS spectral audit

A full profile audit that permits swirl should:

1. tag every velocity coefficient as poloidal or toroidal;
2. assign its parity from (2);
3. apply the pair, triad, and harmonic-pressure parity conditions above;
4. apply SO(3) triangle and azimuthal selection rules;
5. compute exact differential/Gaunt coefficients only for surviving combinations.

This avoids incorrectly using the poloidal-only degree rules in a profile with toroidal components. It also identifies additional possible dipole couplings that are absent from the axisymmetric no-swirl two-mode calculation.

## 7. Scope

This note gives necessary parity conditions for the first scalar \(L=3\), \(r^{-6}\) pressure source. It does not calculate the profile's poloidal/toroidal coefficients, establish that a particular DSS profile contains any listed mode, prove a surviving coefficient is nonzero, or establish blow-up. Higher resonant orders and time-dependent profile coefficients require separate analysis.
