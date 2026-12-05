# Harmonic-mode lower bound for the critical radial-cutoff defect

**Date:** 2026-12-05
**Parent:** `DSS_RADIAL_LEADING_TAIL_BOGOVSKII_OBSTRUCTION_20261205.md`
**Status:** exact mode-by-mode calculation; not a Navier–Stokes profile or blow-up result.

## Proposition

Let \(\phi\) be a nonzero spherical harmonic of degree \(\ell\geq1\), so
\[
\Delta_{S^2}\phi=-\lambda_\ell\phi,
\qquad \lambda_\ell=\ell(\ell+1).
\]
Define
\[
A_r=\lambda_\ell\phi,
\qquad A_T=\nabla_{S^2}\phi,
\qquad W(r,\omega)=r^{-1}(A_r\omega+A_T).
\]
Then \(W\) is exactly divergence-free on \(r>0\), has zero total flux through every sphere, and has a nonzero pointwise radial component.

For a radial cutoff \(\chi_R(r)=\chi(r/R)\), the divergence defect on its transition annulus is
\[
g_R=\nabla\chi_R\cdot W
=R^{-2}\lambda_\ell s^{-1}\chi'(s)\phi(\omega),
\qquad s=r/R.
\]
Consequently, with the full spherical transition annulus,
\[
\boxed{
\|g_R\|_{L^{3/2}}=
\lambda_\ell
\left(\int |\chi'(s)|^{3/2}s^{1/2}\,ds\right)^{2/3}
\left(\int_{S^2}|\phi|^{3/2}\,d\omega\right)^{2/3}.
}
\]
The expression is independent of \(R\) and strictly positive whenever \(\chi'\not\equiv0\). The mean-zero compatibility condition holds because \(\int_{S^2}\phi=0\) for \(\ell\geq1\).

## Proof

The spherical divergence formula gives
\[
\nabla\cdot W=r^{-2}(A_r+\operatorname{div}_{S^2}A_T)
=r^{-2}(\lambda_\ell\phi+\Delta_{S^2}\phi)=0.
\]
The flux is
\[
\int_{|x|=r}W\cdot\omega\,dS
=r\int_{S^2}A_r\,d\omega
=r\lambda_\ell\int_{S^2}\phi\,d\omega=0.
\]
Since \(\nabla\chi_R=R^{-1}\chi'(s)\omega\) and \(W\cdot\omega=r^{-1}\lambda_\ell\phi\), the stated defect formula follows. In spherical coordinates, \(dx=R^3s^2ds\,d\omega\), so the \(3/2\)-power integral has radial factor \(R^{-3}R^3=1\) and angular/radial factors as displayed. Taking the power \(2/3\) proves the identity.

## Explicit degree-one constant

For \(\phi(\omega)=\omega_3=\cos\theta\), \(\lambda_1=2\) and
\[
\int_{S^2}|\phi|^{3/2}\,d\omega=\frac{8\pi}{5}.
\]
Thus
\[
\|g_R\|_{3/2}
=2\left(\frac{8\pi}{5}
\int |\chi'(s)|^{3/2}s^{1/2}\,ds\right)^{2/3}>0.
\]
This supplies an explicit positive obstruction constant, not merely an exponent count.

## Interpretation and limits

1. The zero-mean condition required by the annular Bogovskii inverse can hold exactly while the critical \(L^{3/2}\) defect remains bounded away from zero.
2. Increasing the cutoff radius does not make this radial-cutoff correction small in critical \(L^3\), under the scale-uniform Bogovskii/Sobolev estimate.
3. This does not rule out a different solenoidal localization, angularly adapted cutoff, cancellation in the full residual, or a stability theorem whose topology tolerates an order-one correction.
4. It does not assert that any particular DSS profile has this leading harmonic mode. The actual profile coefficient and the exact stability norm must still be extracted from the primary construction.

## Reproducibility

Run:
```sh
python3 -B -W error research/check_dss_harmonic_mode_cutoff_constant.py
```
