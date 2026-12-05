# Temporal-dilation coercivity for similarity profiles

**Date:** 2026-12-05  
**Status:** exact Hilbert-space identity under stated domain assumptions; not a Navier–Stokes blow-up theorem.  
**Parent:** `LOW_FREQUENCY_PROFILE_DRIFT_FOURIER_AUDIT.md`.

## 1. Question

Can a time-dependent similarity profile cancel the dilation term in spacetime (L^2), even when the stationary low-frequency family is excluded? Consider
\[
\partial_s W+\mathcal D W,\qquad
\mathcal D=\tfrac12(y\cdot\nabla+1).
\]

## 2. Split the generator into skew and dissipative parts

On (L^2(\mathbb R^3;\mathbb R^3)), for smooth compactly supported vector fields,
\[
(y\cdot\nabla)^*=-y\cdot\nabla-3.
\]
Consequently
\[
\mathcal A:=\tfrac12(y\cdot\nabla+\tfrac32)
\]
is skew-symmetric, and
\[
\boxed{\mathcal D=\mathcal A-\tfrac14 I.}
\]
The constant is dimension-dependent: in dimension (d), the same profile drift (	frac12(y\cdot\nabla+1)) decomposes as
\[
\mathcal D_d=\tfrac12(y\cdot\nabla+\tfrac d2)-\tfrac{d-2}{4}I.
\]
Thus the coercive scalar is ( (d-2)/4), which vanishes in two dimensions and equals (1/4) in three.

## 3. Exact spacetime identity

Let (I=\mathbb R), or a periodic time circle, and assume (W\) belongs to the common operator domain, has sufficient spatial decay, and has either compact time support or periodic time boundary conditions. On the product Hilbert space (L^2(I\times\mathbb R^3)),
\[
\mathcal K:=\partial_s+\mathcal A
\]
is skew-symmetric: the time derivative and spatial dilation generator are skew-symmetric and act on separate variables. Since (\mathcal D=\mathcal A-\tfrac14 I),
\[
\begin{aligned}
\|\partial_sW+\mathcal DW\|_{L^2_{s,y}}^2
&=\|\mathcal KW-\tfrac14W\|_2^2\\
&=\|\mathcal KW\|_2^2+\tfrac1{16}\|W\|_2^2
 -\tfrac12\operatorname{Re}\langle\mathcal KW,W\rangle\\
&=\boxed{\|\mathcal KW\|_2^2+\tfrac1{16}\|W\|_2^2}.
\end{aligned}
\]
In particular,
\[
\boxed{\|\partial_sW+\mathcal DW\|_{L^2_{s,y}}\ge\tfrac14\|W\|_{L^2_{s,y}}.}
\]
This rules out cancellation of the dilation term by the time derivative alone for nonzero admissible profiles. The gap (1/4) is sharp at the level of the operator spectrum: the skew part has spectral values on the imaginary axis, so shifting it by (-1/4) places the spectrum on the vertical line with real part (-1/4).

For general finite time intervals, a boundary contribution appears unless the endpoint traces match or an appropriate vanishing/extension condition is imposed. The periodic or compact-time-support hypothesis is not optional.

## 4. Consequence and limitation for Navier–Stokes

The projected unforced profile equation is
\[
(\partial_s+\mathcal D)W-\nu\Delta W
 +\mathbb P\nabla\cdot(W\otimes W)=0.
\]
The identity shows that (\partial_sW\) cannot by itself neutralize (\mathcal DW\) in spacetime (L^2). It does **not** imply a lower bound for the full equation's residual: viscosity and the projected quadratic term may cancel the coercive profile-drift contribution. Nor does it rule out a nonzero solution of the full nonlinear profile equation.

The dimension dependence is a useful diagnostic. In (d=2) the scalar gap disappears, consistent with the special role of two-dimensional scaling; in (d=3) it is positive. This observation alone is not a proof of regularity or blow-up.

## 5. Decisive next estimate

To turn this into a profile obstruction, estimate the pairing of the nonlinear and viscous terms with ((\partial_s+\mathcal A)W-\tfrac14W), with pressure removed by the Leray projection. A useful target is an inequality of the form
\[
\left|\left\langle -\nu\Delta W+\mathbb P\nabla\cdot(W\otimes W),
(\partial_s+\mathcal D)W\right\rangle_{s,y}\right|
\le (1-\varepsilon)\| (\partial_s+\mathcal D)W\|_2^2
\]
under explicitly justified profile bounds. No such inequality is asserted here; proving or disproving it is the next task.

**Evidence classification:** exact integration-by-parts identity on the stated domain; operator coercivity for the linear drift-time operator. No numerical evidence, no full profile estimate, no existence result, and no blow-up claim.
