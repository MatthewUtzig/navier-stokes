# Correction: finite-p compression coefficient in the axisymmetric swirl lift

Date: 2026-12-06 UTC

Status: exact integration-by-parts correction for smooth decaying solutions; not a blow-up result.

## Setup

For the five-dimensional lifted scalar equation
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\qquad \operatorname{div}_5 V=2a,
\]
assume sufficient smoothness, decay, and integrability to justify integration by parts. Let \(p\ge2\), and set \(Y_p(t)=\int_{\mathbb R^5}|\xi|^p\).

## Correct transport calculation

The conservative transport term is
\[
\begin{aligned}
I_p
&=\int |\xi|^{p-2}\xi\,\operatorname{div}(V\xi)\\
&=\int V\cdot\nabla\!\left(\frac{|\xi|^p}{p}\right)
  +\int (\operatorname{div}V)|\xi|^p\\
&=-\frac1p\int(\operatorname{div}V)|\xi|^p
  +\int(\operatorname{div}V)|\xi|^p\\
&=\frac{p-1}{p}\int(\operatorname{div}V)|\xi|^p.
\end{aligned}
\]
The coefficient is \((p-1)/p\), not \(1/p\). The difference comes from the additional \(\xi\operatorname{div}V\) term inside \(\operatorname{div}(V\xi)\).

Multiplying the scalar equation by \(p|\xi|^{p-2}\xi\) and integrating gives
\[
\boxed{
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p
\left\|\nabla |\xi|^{p/2}\right\|_2^2
=-2(p-1)\int a|\xi|^p.
}
\tag{1}
\]
Here the diffusion coefficient follows from
\[
|\nabla |\xi|^{p/2}|^2
=\frac{p^2}{4}|\xi|^{p-2}|\nabla\xi|^2.
\]

Writing \(a_- = \max\{-a,0\}\), (1) implies
\[
\frac{d}{dt}\|\xi\|_p^p
+\frac{4\nu(p-1)}p\|\nabla |\xi|^{p/2}\|_2^2
\le 2(p-1)\|a_-(t)\|_\infty\|\xi\|_p^p,
\]
and hence
\[
\boxed{
\|\xi(t)\|_p
\le \|\xi(0)\|_p
\exp\!\left(\frac{2(p-1)}p
\int_0^t\|a_-(s)\|_\infty\,ds\right).
}
\tag{2}
\]

## Relation to the pointwise maximum principle

The nonconservative form is
\[
\partial_t\xi+V\cdot\nabla\xi
=\nu\Delta\xi-2a\xi.
\]
The pointwise maximum principle separately yields
\[
\|\xi(t)\|_\infty
\le \|\xi(0)\|_\infty
\exp\!\left(2\int_0^t\|a_-(s)\|_\infty ds\right).
\tag{3}
\]
The exponent in (2) tends to the exponent in (3) as \(p\to\infty\). This coefficient agreement is a useful consistency check. It does not by itself justify passing the whole \(L^p(\mathbb R^5)\) estimate to \(L^\infty\): norm convergence on infinite-measure space requires additional hypotheses.

## Research consequence

This correction changes the finite-p hierarchy but does not close the blow-up route. The remaining issue is still control, from the coupled meridional equations, of the accumulated negative radial strain \(\int_0^t\|a_-(s)\|_\infty ds\), or construction of an admissible solution where that quantity diverges. No singularity is established here.

A separate streamfunction estimate may bound \(\|a\|_\infty\) by a critical Lorentz norm of lifted meridional vorticity, but that estimate needs its own approximation, decay, and endpoint hypotheses; it does not follow from the finite-p identity.
