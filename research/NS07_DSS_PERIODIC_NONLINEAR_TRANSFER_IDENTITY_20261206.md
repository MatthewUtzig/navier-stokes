# Period-averaged nonlinear energy-transfer identity for backward DSS profiles

**Task:** NS-07-S9 (profile validation invariant)  
**Date:** 2026-12-06  
**Status:** exact necessary identity under the weighted profile hypotheses. It is a validation invariant, not an existence or blow-up theorem.

## 1. Definitions

Let \(W\) be a nonzero bounded backward DSS profile satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with period \(P\) up to an orthogonal return. Let
\[
\rho=(1+|y|^2)^{-1},\quad
E(s)=\int\rho|W|^2,\quad
Q(s)=\int\rho|\nabla W|^2+
\int\rho\,\frac{|y|^2-1}{4(1+|y|^2)}|W|^2.
\]
Define the weighted nonlinear transfer terms
\[
T(s)=\int\rho W\cdot(W\cdot\nabla W),\qquad
\Pi(s)=\int\rho W\cdot\nabla q.
\]

## 2. Exact energy identity

Pair the profile equation with \(\rho W\). Integration by parts gives
\[
\frac12E'(s)+Q(s)+T(s)+\Pi(s)=0.
\tag{2.1}
\]
The weighted spectral-gap result gives
\[
Q(s)\ge\frac{11}{144}E(s).
\tag{2.2}
\]
The orthogonal DSS return and radiality of \(\rho\) imply \(E(s+P)=E(s)\). Integrating (2.1) over one period therefore yields
\[
\boxed{
\int_0^P[T(s)+\Pi(s)]\,ds
=-\int_0^P Q(s)\,ds
\le-\frac{11}{144}\int_0^P E(s)\,ds<0.
}
\tag{2.3}
\]
The strict inequality holds for every nonzero profile with \(E\not\equiv0\).

Thus the period-averaged weighted nonlinear transport-plus-pressure transfer must be strictly negative, with magnitude at least \(11/144\) times the period-averaged weighted kinetic energy.

## 3. Equivalent local formulas

Using \(\nabla\cdot W=0\),
\[
T(s)=-\frac12\int\rho|W|^2W\cdot\nabla\log\rho,
\qquad
\Pi(s)=-\int\rho q\,W\cdot\nabla\log\rho.
\tag{3.1}
\]
Since
\[
\nabla\log\rho=-\frac{2y}{1+|y|^2},
\]
the identity is a signed correlation between the radial transport of weighted kinetic energy and the nonlocal pressure response. Neither term must be negative individually; their sum must satisfy (2.3).

## 4. Candidate-validation use

A numerical, Galerkin, or interval candidate can be rejected if its period-averaged \(T+\Pi\) is nonnegative, or if it fails the lower-magnitude condition (2.3) beyond its certified error bars. A candidate that passes this identity is not thereby proven to solve the PDE; the full residual, tail, pressure, DSS return, and functional-analytic hypotheses still require independent validation.

The non-smallness threshold from NS-07-S8 follows by bounding \(|T+\Pi|\) with the profile supremum. Equation (2.3) is the stronger signed balance to preserve in a candidate search.

## 5. Evidence boundary

The identity follows from the weighted energy equation, the \(11/144\) spectral gap, and DSS periodicity. No nonzero profile is constructed, no external Appendix B certificate is verified, and no finite-energy blow-up theorem or P=NP implication is claimed.
