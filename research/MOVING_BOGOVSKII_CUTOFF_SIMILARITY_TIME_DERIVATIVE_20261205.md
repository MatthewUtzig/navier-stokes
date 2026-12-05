# Moving finite-annulus cutoff: similarity-time derivative budget

**Date:** 2026-12-05
**Status:** conditional kinematic estimate and stability-norm warning; not a PDE solution or blow-up result.
**Parent:** finite-annulus Bogovskii cutoff and nonlocal pressure-tail estimate.

## 1. Question

A time-dependent cutoff radius is needed if a finite-annulus divergence-free profile is to cover larger and larger similarity radii. The spatial pressure defect is small, but the cutoff itself moves. Quantify the resulting similarity-time derivative rather than treating the cutoff as static.

## 2. Setup

Let
\[
\chi_R(y)=\chi(|y|/R),
\]
where \(\chi=1\) on \([0,1]\), \(\chi=0\) on \([2,\infty)\), and \(\chi'\) is bounded. Let \(W(y)\) be divergence-free and satisfy
\[
|W(y)|\le A|y|^{-1}\quad (|y|\ge R/2).
\]
Let \(z_R\) be a divergence correction supported in \(R\le |y|\le 2R\), and define
\[
V_R=\chi_R W+z_R,\qquad \nabla\cdot V_R=0.
\]
Assume the annular L2 estimate
\[
\|W\|_{L^2(R\le |y|\le 2R)}\le C A R^{1/2}.
\]
For the derivative of the Bogovskii family, explicitly assume a C1 dilation-compatible selection with
\[
\|\partial_{\log R}z_R\|_2\le C B R^{1/2}.
\]
This derivative bound is an additional hypothesis: it does not follow from the static estimate \(\|z_R\|_2\le B R^{1/2}\) alone.

## 3. Exact derivative of the moving cutoff

At fixed y,
\[
\partial_s\chi_{R(s)}(y)
=-\frac{R_s}{R}\frac{|y|}{R}\chi'(|y|/R).
\]
It is supported in the annulus \(R\le |y|\le 2R\). Hence
\[
\|(\partial_s\chi_R)W\|_2
\le C A\frac{|R_s|}{R}R^{1/2}.
\]
The Bogovskii term satisfies, by the stated C1-family hypothesis,
\[
\|\partial_s z_R\|_2
=\frac{|R_s|}{R}\|\partial_{\log R}z_R\|_2
\le C B\frac{|R_s|}{R}R^{1/2}.
\]
Therefore
\[
\boxed{\|\partial_s V_R\|_2
\le C(A+B)\frac{|R_s|}{R}R^{1/2}.}
\]
No cancellation between the cutoff and Bogovskii derivative is assumed.

## 4. Exponential similarity-radius schedule

For
\[
R(s)=R_0e^{2\kappa s},\qquad \kappa>0,
\]
we have \(R_s/R=2\kappa\), and therefore
\[
\|\partial_s V_R\|_2
\le C(A+B)\kappa R_0^{1/2}e^{\kappa s}.
\]
Thus the moving-cutoff derivative is not uniformly bounded in unweighted similarity-time L2 for any fixed \(\kappa>0\), under this estimate. Slowing the exponential rate reduces the prefactor but does not remove the \(e^{\kappa s}\) growth.

The physical kinetic-energy bookkeeping for the rescaled velocity
\[
u(t,x)=(T-t)^{-1/2}V_R(s,x/\sqrt{T-t}),\qquad s=-\log(T-t),
\]
is
\[
\|u(t)\|_2^2=(T-t)^{1/2}\|V_R(s)\|_2^2=e^{-s/2}\|V_R(s)\|_2^2.
\]
Consequently the *weighted quantity*
\[
e^{-s/2}\|\partial_sV_R\|_2^2
\]
has the upper-bound scale \(C(A+B)^2\kappa^2e^{-(1/2-2\kappa)s}\), which decays if \(0<\kappa<1/4\). This weighted observation is only bookkeeping; it is not a bound for the full Navier–Stokes residual in a stability norm.

## 5. Decisive stability question

The similarity equation contains \(\partial_sV_R\) explicitly:
\[
\partial_sV+\tfrac12(V+y\cdot\nabla V)+(V\cdot\nabla)V+\nabla P
=\nu\Delta V.
\]
Therefore a proof using an unweighted similarity-space stability estimate cannot simply discard the moving-cutoff derivative. It must do at least one of the following:

1. establish a stronger cancellation or decay for the chosen correction family;
2. formulate the perturbation theorem in a weighted space whose weight is compatible with the growth above;
3. choose a different localization/matching construction with a smaller derivative budget; or
4. prove that the derivative term is absorbed by a coercive part of the linearized operator.

The required C1 Bogovskii-family estimate must itself be proved for the actual profile and cutoff. A static right-inverse estimate is insufficient.

## 6. What this establishes and what remains open

It establishes the exact cutoff derivative and a conditional L2 budget, and it exposes a concrete obstruction to treating an expanding cutoff as a negligible perturbation in unweighted similarity L2.

It does not establish:
- a uniform C1 dilation estimate for the actual Bogovskii correction;
- a small full PDE residual;
- pressure stability in the moving frame;
- a stable-manifold or perturbation theorem;
- an admissible unforced finite-energy solution with blow-up.

No blow-up theorem is claimed.
