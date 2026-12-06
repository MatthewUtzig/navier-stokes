# Optimal residual splitting for DSS relative-energy shadowing

**Date:** 2026-12-06  
**Status:** exact Hilbert-space minimization for the residual budget in the one-sided DSS energy estimate. It does not establish that the actual profile residual is small.

## 1. The residual budget to minimize

The relative-energy estimate uses a decomposition of the projected residual
\[
\mathbb P\mathcal F=F_2+F_{-1},
\qquad
F_2\in L^2(\mathbb R^3),\quad
F_{-1}\in\dot H^{-1}(\mathbb R^3),
\]
where \(\mathbb P\) is the Leray projection. The homogeneous negative Sobolev space is the natural dual of the \(\dot H^1\) norm appearing in the dissipation pairing:
\[
|\langle F_{-1},v\rangle|
\le \|F_{-1}\|_{\dot H^{-1}}\|\nabla v\|_2.
\]

After the two Young inequalities, the residual contribution to the differential energy inequality is
\[
J_\epsilon(F_2,F_{-1})
=
\frac{1}{2\epsilon}\|F_2\|_2^2+
\frac1\nu\|F_{-1}\|_{\dot H^{-1}}^2.
\]
An arbitrary split can overestimate this term. The following gives the exact minimum over all admissible splits.

## 2. Exact Fourier-space minimizer

Use a unitary Fourier transform and write \(\rho=|\xi|^2\). At almost every \(\xi\ne0\), set
\[
a=\widehat F_2(\xi),\qquad
f=\widehat{\mathbb P\mathcal F}(\xi),\qquad
\widehat F_{-1}(\xi)=f-a.
\]
The pointwise cost is
\[
\frac{|a|^2}{2\epsilon}+
\frac{|f-a|^2}{\nu\rho}.
\]
Completing the square gives the exact identity
\[
\boxed{
\frac{|a|^2}{2\epsilon}+
\frac{|f-a|^2}{\nu\rho}
=
\frac{|f|^2}{2\epsilon+\nu\rho}
+
\frac{2\epsilon+\nu\rho}{2\epsilon\nu\rho}
\left|a-\frac{2\epsilon}{2\epsilon+\nu\rho}f\right|^2.
}
\]
Consequently the unique minimizing split is
\[
\boxed{
\widehat F_2^*(\xi)
=\frac{2\epsilon}{2\epsilon+\nu|\xi|^2}
\widehat{\mathbb P\mathcal F}(\xi),
\qquad
\widehat F_{-1}^*(\xi)
=\frac{\nu|\xi|^2}{2\epsilon+\nu|\xi|^2}
\widehat{\mathbb P\mathcal F}(\xi).
}
\]
The two multipliers sum to one. The first assigns low frequencies mainly to the \(L^2\) component; the second assigns high frequencies mainly to the \(\dot H^{-1}\) component.

For \(\mathbb P\mathcal F\in L^2+\dot H^{-1}\), both minimizing components are admissible. Indeed, the first multiplier is bounded at low frequency and decays like \(|\xi|^{-2}\) at high frequency; the second vanishes like \(|\xi|^2\) at low frequency and is bounded at high frequency. Decomposing \(\mathcal F=G+H\), with \(G\in L^2\) and \(H\in\dot H^{-1}\), verifies the required mapping properties separately.

Integrating the pointwise identity yields
\[
\boxed{
\inf_{\mathbb P\mathcal F=F_2+F_{-1}}
J_\epsilon(F_2,F_{-1})
=
\int_{\mathbb R^3}
\frac{|\widehat{\mathbb P\mathcal F}(\xi)|^2}
{2\epsilon+\nu|\xi|^2}\,d\xi.
}
\]
Equivalently,
\[
J_{\epsilon,\min}
=
\left\|(2\epsilon-\nu\Delta)^{-1/2}
\mathbb P\mathcal F\right\|_2^2.
\]
The gradient part of the residual is absent because it pairs to zero with divergence-free comparison errors. The Leray projection commutes with the scalar resolvent multipliers, so both optimal components remain divergence-free.

## 3. Consequence for the one-sided strain estimate

In the one-sided compressive-strain inequality, replace
\[
\frac{1}{2\epsilon}\|F_2\|_2^2+
\frac1\nu\|F_{-1}\|_{\dot H^{-1}}^2
\]
by the exact minimum
\[
\left\|(2\epsilon-\nu\Delta)^{-1/2}
\mathbb P\mathcal F\right\|_2^2.
\]
This is never larger than the cost of any admissible split and is the smallest possible residual budget for the chosen \(\epsilon\) and \(\nu\).

The improvement is especially useful when the residual has both low-frequency \(L^2\) structure and high-frequency negative-Sobolev structure. It provides one resolvent-weighted quantity for the certificate to bound, instead of requiring a manually chosen split.

The parameter \(\epsilon\) still trades residual cost against the \(\epsilon Y\) growth term. Optimizing \(\epsilon\) jointly with the integrated strain budget is a further problem; this note solves the residual split exactly for each fixed \(\epsilon>0\).

## 4. Exact-rational regression

The companion checker verifies, over rational frequencies, viscosities, Young parameters and vector amplitudes:
- the two optimal multipliers sum to one;
- the optimal split attains \(|f|^2/(2\epsilon+\nu\rho)\);
- arbitrary alternative splits have exactly the nonnegative square-completion gap; and
- the identity holds componentwise for vector residuals.

Run:
python3 -B research/check_ns07_s15_optimal_residual_split.py

These tests verify the algebraic minimization, not the size of the actual profile residual. A complete blow-up argument still needs the profile, the relative-energy inequality, and the integrated compressive-strain and residual bounds.

**Classification:** exact optimal residual-splitting lemma for the conditional DSS energy-shadowing estimate.
