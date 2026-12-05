# Finite-radius certificate for the positive DSS tail coefficient

**Date:** 2026-12-05  
**Status:** quantitative certificate lemma conditional on the corrected spherical-trace estimate.

## 1. Objective

The corrected trace law is
\[
|\Sigma(R)-L|\le \frac{C_\Sigma}{R^2},
\qquad
C_\Sigma=6\nu C_G+\frac32 C_{\mathcal R},
\]
where
\[
\Sigma(R)=\int_0^{\mathcal P}\int_{\partial B_R}|W(s,y)|^2\,dS\,ds,
\qquad
L=\lim_{R\to\infty}\Sigma(R).
\]

The strong-profile argument in DSS_L2_TAIL_EXCLUSION_VIA_ESS_20261205.md shows \(L>0\) for a nonzero profile under its stated hypotheses. The goal here is to turn that qualitative positivity into a finite, interval-checkable lower bound.

## 2. Finite-radius lower bound

Suppose a validated computation encloses the exact profile's period-integrated spherical trace at one radius \(R_0\ge1\):
\[
\Sigma(R_0)\ge \underline\Sigma_0.
\]
Suppose the certificate also supplies an upper bound
\[
C_\Sigma\le\overline C_\Sigma.
\]

The trace law immediately gives
\[
L\ge \Sigma(R_0)-\frac{C_\Sigma}{R_0^2}
\ge \underline\Sigma_0-\frac{\overline C_\Sigma}{R_0^2}.
\]

Define
\[
L_0:=\underline\Sigma_0-\frac{\overline C_\Sigma}{R_0^2}.
\]
If \(L_0>0\), then the certificate has proved a quantitative positive tail coefficient:
\[
\boxed{L\ge L_0>0.}
\]

This is a finite computation: one radius, one interval lower bound for the exact-profile trace, and certified upper bounds for the exterior-gradient and remainder constants.

## 3. Uniform large-radius spherical lower bound

For every \(R\ge1\),
\[
\Sigma(R)\ge L-\frac{C_\Sigma}{R^2}
\ge L_0-\frac{\overline C_\Sigma}{R^2}.
\]
Therefore, whenever
\[
R^2\ge \frac{2\overline C_\Sigma}{L_0},
\]
we obtain
\[
\boxed{\Sigma(R)\ge L_0/2.}
\]

A certificate can thus publish the explicit radius
\[
R_*=\max\left(1,\sqrt{\frac{2\overline C_\Sigma}{L_0}}\right)
\]
beyond which every sphere has a strictly positive period-integrated \(L^2\) trace.

## 4. What must be enclosed rigorously

The finite-radius quantity must belong to the **exact corrected profile**, not merely the Newton approximate profile.

The certificate must include:

1. A rigorous interval enclosure of \(W\) on \([0,\mathcal P]\times\partial B_{R_0}\), or a rigorous trace-stability estimate transferring the approximate-profile enclosure to the exact profile.
2. The period integration and spherical quadrature error.
3. The profile-correction error in the trace norm.
4. A rigorous upper bound for \(C_G\), including the full exterior tail.
5. A rigorous upper bound for \(C_{\mathcal R}\), including convective, pressure and viscous boundary fluxes.
6. The exact viscosity normalization and pressure gauge.
7. The radius \(R_0\), mesh/cell coverage and all input hashes.

A floating-point sample of the approximate profile is not sufficient. The lower bound \(\underline\Sigma_0\) must remain valid after all profile-correction and quadrature errors are subtracted.

## 5. Optional leading angular tail representation

If the stronger asymptotic expansion
\[
W(s,r\omega)=r^{-1}A(s,\omega)+O(r^{-2})
\]
holds uniformly with compatible derivative bounds, then
\[
L=\int_0^{\mathcal P}\int_{\mathbb S^2}|A(s,\omega)|^2\,d\omega\,ds.
\]

Substitution into the profile equation shows that the order-\(r^{-1}\) term is
\[
\partial_s A(s,\omega)=0,
\]
because the two similarity-drift terms cancel at order \(r^{-1}\), while viscosity, pressure gradient and nonlinearity are lower order. Thus the leading coefficient is time-independent under this asymptotic expansion. The DSS monodromy imposes
\[
A(\omega)=U A(U^{-1}\omega).
\]

This angular representation may simplify the interval certificate, but it is optional: the finite-radius trace method above does not assume that an asymptotic coefficient \(A\) has already been constructed.

## 6. Exact-rational regression

The companion script **check_positive_tail_certificate.py** verifies the finite-radius lower-bound algebra and the resulting large-radius threshold using exact rational arithmetic. It checks only the scalar inequalities; it does not certify the profile, quadrature, interval arithmetic or PDE.

## 7. Research significance

This converts the positive-tail conclusion into a concrete certificate acceptance test. Instead of merely asserting that the exact profile has a nonzero \(r^{-1}\) tail, the numerical proof can exhibit a finite radius at which the exact-profile trace is provably positive by more than the full tail-error allowance.

The result is a stronger and more useful certificate diagnostic, but it remains conditional on the corrected trace law and rigorous exact-profile enclosures.


## Optional independent transport constant

If the hypotheses of **DSS_LOG_PERIODIC_FAR_FIELD_TRANSPORT_20261205.md** are certified, it supplies a second bound
\[
|\Sigma(R)-L|\le C_{\rm transport}R^{-2}.
\]
The energy-identity and transport estimates are independent derivations. The certificate may therefore use
\[
C_{\rm best}=\min(C_\Sigma,C_{\rm transport})
\]
in the finite-radius lower bound and large-radius threshold, provided both constants have been rigorously validated for the same exact profile and normalization.
