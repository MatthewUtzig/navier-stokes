# Sharpness audit: why the lifted strain estimate needs a Lorentz endpoint

Date: 2026-12-06 UTC

Status: explicit counterexample for the linear potential operator on the axisymmetric lifted scalar class; not a Navier--Stokes blow-up construction.

## 1. Operator

In five dimensions, let
\[
\Phi(X)=\frac{1}{3|S^4|}|X|^{-3},\qquad
K(X)=\partial_{X_5}\Phi(X)
=-\frac{X_5}{|S^4||X|^5}.
\]
The strain reconstruction is a component of the order-one potential
\[
a=-\partial_z(-\Delta_5)^{-1}\eta.
\]
Since \(|K(X)|\lesssim |X|^{-4}\in L^{5/4,\infty}\), Lorentz Hölder gives
\[
\|K*\eta\|_\infty\lesssim\|\eta\|_{L^{5,1}}.
\]
The question is whether strong \(L^5\) can replace \(L^{5,1}\) in a uniform pointwise estimate.

## 2. Axisymmetric counterexample family

Write \(X=(x',z)\in\mathbb R^4\times\mathbb R\), \(R=|X|\), and \(\omega_5=z/R\). Choose fixed smooth radial cutoffs so that for \(\varepsilon<R_0/e\),
\[
\eta_\varepsilon(X)
=\omega_5\,\chi_{\rm out}(R)\chi_{\rm in}(R/\varepsilon)
R^{-1}\bigl(\log(e/R)\bigr)^{-1/2},
\]
where \(\chi_{\rm out}=1\) on a small ball and is compactly supported, while \(\chi_{\rm in}=0\) near zero and equals one for \(R\ge 2\varepsilon\). This is smooth after the inner cutoff and invariant under rotations of \(x'\), so it belongs to the lifted axisymmetric symmetry class.

At \(X=0\), the signs align:
\[
K(-Y)\eta_\varepsilon(Y)
=\frac{\omega_5^2}{|S^4|}
\chi_{\rm out}(R)\chi_{\rm in}(R/\varepsilon)
R^{-5}\bigl(\log(e/R)\bigr)^{-1/2}\ge0.
\]
Using polar measure \(dY=R^4dR\,d\omega\), the potential value contains a fixed positive angular factor times
\[
\int_{2\varepsilon}^{R_0}
\frac{dR}{R\sqrt{\log(e/R)}}
\asymp \sqrt{\log(1/\varepsilon)}.
\]
It therefore diverges as \(\varepsilon\downarrow0\).

In contrast,
\[
\|\eta_\varepsilon\|_5^5
\lesssim
\int_{2\varepsilon}^{R_0}
\frac{dR}{R(\log(e/R))^{5/2}}
\le C,
\]
uniformly in \(\varepsilon\). Thus no estimate
\[
\|\partial_z(-\Delta_5)^{-1}\eta\|_\infty
\le C\|\eta\|_{L^5}
\]
can hold for all smooth compactly supported axisymmetric lifted data, with a constant independent of the data.

## 3. What is and is not established

- The strong \(L^5\) endpoint is insufficient for this order-one potential operator, even within the symmetry class relevant to the axisymmetric lift.
- The Lorentz space \(L^{5,1}\) is the natural endpoint supplied by weak-kernel Lorentz Hölder.
- The example is a family of test functions for the elliptic reconstruction operator. It is **not** shown to arise as \(\eta=\omega^\theta/r\) from a Navier--Stokes trajectory, nor to satisfy the coupled vorticity equation.
- Consequently this is an endpoint sharpness obstruction, not a blow-up mechanism and not a counterexample to any Navier--Stokes regularity conjecture.

## 4. Research implication

A proof that controls the compression integral through the lifted meridional vorticity cannot simply replace the critical \(L_t^1L_X^{5,1}\) quantity by \(L_t^1L_X^5\) using the same potential estimate. Any weaker-space route must exploit additional PDE structure, cancellation, angular regularity, or time integration.
