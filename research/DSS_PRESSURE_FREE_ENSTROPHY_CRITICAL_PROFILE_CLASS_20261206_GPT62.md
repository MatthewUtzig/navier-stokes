# Pressure-free enstrophy balance under the critical DSS profile decay

**Date:** 2026-12-06
**Status:** conditional identity for the written smooth profile class; no pressure-decay or pressure-gauge hypothesis is needed. Not a profile-existence or blow-up theorem.

## 1. Hypotheses

Let \(\nu>0\), \(P>0\), and let \(W\) be a smooth divergence-free solution of
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W
\]
on \(\mathbb R\times\mathbb R^3\). Assume recurrence up to an orthogonal isometry \(U\):
\[
W(s+P,y)=UW(s,U^{-1}y),
\]
and the critical profile bounds
\[
|W|\le C(1+|y|)^{-1},\quad
|\nabla W|\le C(1+|y|)^{-2},\quad
|\nabla^2W|\le C(1+|y|)^{-3},
\]
uniformly in \(s\). The second and third bounds follow from the first in the written Alpöge–Buckmaster profile theorem by its Remark 1.2.

Set \(\omega=\nabla\times W\). Then
\[
|\omega|\le C(1+r)^{-2},\qquad
|\nabla\omega|\le C(1+r)^{-3}.
\]
In particular \(\omega,\nabla\omega\in L^2(\mathbb R^3)\), uniformly in \(s\).

## 2. Curl equation

Taking curl removes the pressure. Since
\[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\omega+\omega
\]
and
\[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\omega-(\omega\cdot\nabla)W,
\]
the vorticity satisfies
\[
\boxed{
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega-(\omega\cdot\nabla)W
 =\nu\Delta\omega.
}
\]

This identity is independent of the pressure normalization.

## 3. Pairing with vorticity on a finite ball

Pair with \(\omega\) and integrate over \([0,P]\times B_R\).

**Time term.** Recurrence and orthogonality give
\[
\int_{B_R}|\omega(P,y)|^2\,dy
=\int_{B_R}|\omega(0,y)|^2\,dy.
\]
For an orientation-reversing \(U\), curl transforms with the additional factor \(\det U\), which does not change the norm. Thus the integrated time derivative is exactly zero for every \(R\).

**Similarity drift.** Integration by parts gives
\[
\int_{B_R}\left(\omega+\frac12(y\cdot\nabla)\omega\right)\cdot\omega
=\frac14\int_{B_R}|\omega|^2
+\frac R4\int_{\partial B_R}|\omega|^2.
\]

**Transport.** Incompressibility gives
\[
\int_{B_R}(W\cdot\nabla)\omega\cdot\omega
=\frac12\int_{\partial B_R}|\omega|^2W\cdot n.
\]

**Stretching.** Write
\[
\mathcal S_R(s)=
\int_{B_R}(\omega\cdot\nabla)W\cdot\omega.
\]
The integrand is absolutely integrable on all of space because it is \(O((1+r)^{-6})\).

**Diffusion.** Integration by parts gives
\[
-\nu\int_{B_R}\Delta\omega\cdot\omega
=\nu\int_{B_R}|\nabla\omega|^2
-\nu\int_{\partial B_R}\omega\cdot\partial_n\omega.
\]

The three boundary errors vanish as \(R\to\infty\):
\[
R\int_{\partial B_R}|\omega|^2=O(R^{-1}),
\]
\[
\int_{\partial B_R}|\omega|^2|W|=O(R^{-3}),
\]
\[
\int_{\partial B_R}|\omega||\nabla\omega|=O(R^{-3}).
\]

All volume terms converge absolutely. Passing to the limit yields the exact period-averaged balance
\[
\boxed{
\frac1P\int_0^P\int_{\mathbb R^3}
(\omega\cdot\nabla)W\cdot\omega
=
\nu\frac1P\int_0^P\|\nabla\omega(s)\|_2^2\,ds
+\frac14\frac1P\int_0^P\|\omega(s)\|_2^2\,ds.
}
\]

For divergence-free fields with the stated decay,
\[
\|\omega\|_2^2=\|\nabla W\|_2^2,\qquad
\|\nabla\omega\|_2^2=\|\Delta W\|_2^2.
\]
Hence
\[
\boxed{
\operatorname{Avg}_s\int(\omega\cdot\nabla)W\cdot\omega
=
\nu\operatorname{Avg}_s\|\Delta W\|_2^2
+\frac14\operatorname{Avg}_s\|\nabla W\|_2^2.
}
\]

For every nonzero profile the right side is strictly positive.

## 4. Consequence for candidate profiles

Any smooth recurrent profile with the critical \(r^{-1}\) velocity decay must have a strictly positive period-averaged vortex-stretching contribution, quantitatively large enough to pay both the viscous cost and the positive similarity-drift cost.

This is a pressure-free necessary condition in the exact profile class used by the written Theorem 1.1. It does not assume \(\nabla q=O(r^{-3})\), a canonical pressure gauge, or Schwartz decay.

It is not a contradiction: vortex stretching can be positive. It is a certificate-audit target. A proposed exact profile or interval certificate must satisfy this signed balance.

## 5. Numerical and interval-verification protocol

For a candidate profile, independently enclose:
\[
A=\operatorname{Avg}_s\int(\omega\cdot\nabla)W\cdot\omega,
\quad
B=\operatorname{Avg}_s\|\nabla\omega\|_2^2,
\quad
C=\operatorname{Avg}_s\|\omega\|_2^2.
\]
The necessary condition is \(A-\nu B-C/4=0\). A rigorous interval enclosure excluding zero falsifies the candidate or its claimed derivative/boundary estimates. A small floating-point residual is not sufficient.

The vorticity-gradient and stretching integrals are absolutely convergent under the stated decay. Truncation errors must still be enclosed explicitly.

## 6. Scope

- The proof uses only the smooth profile equation, recurrence, and the stated velocity derivative decay.
- It avoids the pressure-gradient gap in the radial kinetic-energy trace identity.
- It does not verify the unpublished Alpöge–Buckmaster certificate.
- It does not prove existence or nonexistence of a profile, nor finite-time blow-up or global regularity.
- This is a pressure-free extension of the previously recorded rapidly decaying enstrophy identity to the critical \(r^{-1}\) profile class.
