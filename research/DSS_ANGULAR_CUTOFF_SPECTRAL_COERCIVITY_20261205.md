# Sharp spectral bounds for the DSS angular cutoff-correction energy

**Date:** 2026-12-05  
**Status:** exact conditional localization estimate; not a blow-up result.  
**Context:** sharpens the explicit angular correction for a degree -1 divergence-free tail.

## 1. Setup

Let a smooth degree -1 solenoidal field on the exterior region be
\[
W_{-1}(r,\omega)=r^{-1}(A_r(\omega)\omega+A_T(\omega)),
\qquad \operatorname{div}_{S^2}A_T=-A_r.
\]
In particular, \(\int_{S^2}A_r=0\). Let \(\psi\) be the mean-zero solution of
\[
\Delta_{S^2}\psi=A_r,
\]
and let \(\chi(s)\) be the quintic transition on \(1<s<2\), with
\[
\int_1^2 s^2|\chi''(s)|^2\,ds=40,
\qquad
\int_1^2 |\chi'(s)|^2\,ds=10/7.
\]
The explicit tangential correction
\[
z_R(r,\omega)=R^{-1}\chi'(r/R)\nabla_{S^2}\psi(\omega)
\]
solves \(\operatorname{div}z_R=\nabla\chi_R\cdot W_{-1}\) on the transition annulus. Its exact energy is
\[
R\|\nabla z_R\|_{L^2(\mathbb R^3)}^2
=40\|\nabla_{S^2}\psi\|_2^2+(10/7)\|A_r\|_2^2.
\]

## 2. Spectral identity

Choose an orthonormal real spherical-harmonic basis \(Y_{\ell m}\), with
\[
-\Delta_{S^2}Y_{\ell m}=\lambda_\ell Y_{\ell m},
\qquad \lambda_\ell=\ell(\ell+1).
\]
Expand the mean-zero coefficient as
\[
A_r=\sum_{\ell\ge1}\sum_{m=-\ell}^{\ell}a_{\ell m}Y_{\ell m}.
\]
Then \(\psi=-\sum a_{\ell m}\lambda_\ell^{-1}Y_{\ell m}\), and Parseval gives
\[
\boxed{
R\|\nabla z_R\|_2^2
=\sum_{\ell\ge1}\sum_m
\left(\frac{40}{\ell(\ell+1)}+\frac{10}{7}\right)|a_{\ell m}|^2.
}
\]
This identity is exact for the stated smooth angular data and the stated cutoff.

## 3. Sharp universal and band-limited bounds

Since \(\lambda_\ell\ge2\),
\[
\boxed{
\frac{10}{7}\|A_r\|_2^2
\le R\|\nabla z_R\|_2^2
\le \frac{150}{7}\|A_r\|_2^2.
}
\]
The upper constant is attained by degree-one data. The lower constant is the sharp infimum over unrestricted smooth mean-zero data, approached by concentrating the harmonic expansion at degrees tending to infinity; it is not attained by a nonzero finite-degree expansion.

If \(A_r\) is band-limited to degrees \(1\le\ell\le N\), then the sharper two-sided estimate is
\[
\boxed{
\left(\frac{10}{7}+\frac{40}{N(N+1)}\right)\|A_r\|_2^2
\le R\|\nabla z_R\|_2^2
\le \frac{150}{7}\|A_r\|_2^2.
}
\]
Both endpoints are sharp: the lower endpoint is attained by pure degree \(N\), and the upper by pure degree one.

## 4. Interpretation

The correction energy is quantitatively controlled by the radial component of the leading homogeneous tail, with no need to assume that this component vanishes pointwise. Higher angular frequencies reduce the inverse-Laplacian contribution, leaving the irreducible radial-cutoff derivative term \((10/7)\|A_r\|_2^2/R\).

This is useful for a profile certificate: once the actual \(A_r\) coefficients (or a certified bandlimit/tail split) are known, the energy cost of the explicit divergence correction can be bounded without solving a new annular Bogovskii problem for the leading mode.

The estimate does **not** establish the profile's existence, its far-field expansion, the faster-decaying remainder bounds, the stability theorem's perturbation threshold, or the resulting Navier–Stokes blow-up. Those remain separate obligations.

## 5. Exact-arithmetic regression

The companion checker verifies the rational spectral coefficients and sharp finite-band bounds for degrees through 500. It checks algebraic inequalities only; it is not a numerical certificate for any Navier–Stokes profile.
