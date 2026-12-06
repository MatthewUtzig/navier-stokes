# Corrected period-averaged nonlinear energy-transfer identity for backward DSS profiles

**Task:** NS-07-S9, corrected by NS-07-S16
**Date:** 2026-12-06
**Status:** exact necessary identity under the weighted profile hypotheses. This is a validation invariant, not an existence or blow-up theorem.

## 1. Definitions

Let \(W\) be a nonzero bounded backward DSS profile satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with period \(P\) up to an orthogonal return. Let
\[
\rho=(1+|y|^2)^{-1},\qquad E(s)=\int\rho|W|^2.
\]
Assume \(E(s)<\infty\), \(\int\rho|\nabla W|^2<\infty\), and enough decay to justify the weighted integrations by parts. Define
\[
T(s)=\int\rho W\cdot(W\cdot\nabla W),\qquad
\Pi(s)=\int\rho W\cdot\nabla q.
\]

## 2. Complete weighted energy form

The drift contribution is
\[
\int\rho W\cdot\left(\frac12W+\frac12y\cdot\nabla W\right)
=\int\rho\,\frac{|y|^2-1}{4(1+|y|^2)}|W|^2.
\]
The diffusion contribution is
\[
\int\rho W\cdot(-\Delta W)
=\int\rho|\nabla W|^2-\frac12\int\Delta\rho\,|W|^2,
\qquad
\Delta\rho=\frac{2(|y|^2-3)}{(1+|y|^2)^3}.
\]
Thus the full form in the PDE pairing is
\[
\mathcal Q_\rho[W]
=\int\rho|\nabla W|^2+\int\rho\,b(r)|W|^2,
\qquad
b(r)=\frac{r^4-4r^2+11}{4(1+r^2)^2}.
\]
The \(11/144\) estimate for the drift-only form in NS07-S7 omits the diffusion-weight term and is not the full PDE energy gap.

The corrected ground-state transform with
\(\phi=\sqrt{\rho}W\) and \(\phi_0=(1+r^2)^{-7/16}\) gives
\[
\mathcal Q_\rho[W]\ge\frac{6479}{57600}E(s),
\]
because
\[
\frac{-\Delta\phi_0+V\phi_0}{\phi_0}
=\frac{6479}{57600}
+\frac{(89r^2-361)^2}{57600(1+r^2)^2},
\qquad
V(r)=\frac{r^4-4r^2-1}{4(1+r^2)^2}.
\]

## 3. Exact energy and period-average identities

Pairing the profile equation with \(\rho W\) now gives
\[
\boxed{
\frac12E'(s)+\mathcal Q_\rho[W](s)+T(s)+\Pi(s)=0.
}
\]
Using \(\nabla\cdot W=0\),
\[
T(s)=-\frac12\int\rho|W|^2W\cdot\nabla\log\rho,\qquad
\Pi(s)=-\int\rho q\,W\cdot\nabla\log\rho.
\]
The orthogonal DSS return and radiality of \(\rho\) imply \(E(s+P)=E(s)\). Integrating over one period yields
\[
\boxed{
\int_0^P(T+\Pi)\,ds
=-\int_0^P\mathcal Q_\rho[W]\,ds
\le-\frac{6479}{57600}\int_0^P E(s)\,ds<0.
}
\]
The strict inequality holds for every nonzero profile with positive weighted energy.

## 4. Candidate-validation use

A numerical, Galerkin, or interval candidate can be rejected if its period-averaged \(T+\Pi\) is nonnegative, or if it fails the lower-magnitude condition above beyond certified error bars. Passing this identity does not prove the PDE residual, tail, pressure, DSS return, or functional-analytic hypotheses.

The corrected non-smallness threshold from NS-07-S8 uses \(6479/57600\), not \(11/144\). This signed balance remains a necessary condition only.

## 5. Evidence boundary

The corrected identity follows from the weighted PDE pairing, the exact ground-state square, and DSS periodicity under the stated weighted form-domain assumptions. The rational checker verifies the algebraic identities, not profile existence or the PDE decay hypotheses. No nonzero profile is constructed, no Appendix B certificate is verified, and no finite-energy blow-up theorem is claimed.
