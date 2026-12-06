# Exact one-dimensional optimizer for weak-DSS anchor-tail certificate budgets

**Date:** 2026-12-06  
**Status:** Analytic reduction to a unique monotone scalar root; rational bisection is certificate-friendly. Not a PDE blow-up result.

## 1. Objective

For one phase interval, let
\[
A=(A_jB_j)^{1/4},\qquad B=(C_j(R)/h_j)^{1/2},
\]
where the symbols on the right are the Hilbert-triple and spatial-tail certificate data. The parameterized anchor bound is
\[
\mathcal E(\alpha,\beta)
=A[8(1+1/\alpha)]^{1/4}+B\beta^{-1/2},
\quad \alpha,\beta>0,\quad \alpha+\beta<1.
\]
Fix a rational safety margin \(\delta\in(0,1)\) and use the full admissible budget
\[
\alpha+\beta=c:=1-\delta.
\]
For fixed beta, the objective decreases as alpha increases, so the optimal choice at this fixed margin is \(\alpha=c-\beta\). Thus only one scalar variable remains.

## 2. Unique optimizer

Assume A,B>0 and define
\[
f_\delta(\beta)
=A\left[8\left(1+\frac1{c-\beta}\right)\right]^{1/4}
+B\beta^{-1/2},\qquad 0<\beta<c.
\]
Differentiating and setting the derivative to zero gives
\[
\frac AB
=\frac{2\alpha(1+\alpha)}
{8^{1/4}[(1+\alpha)/\alpha]^{1/4}\,\beta^{3/2}},
\qquad \alpha=c-\beta.
\]
Taking fourth powers yields the equivalent equation
\[
\boxed{
\left(\frac AB\right)^4
=\frac{2\alpha^5(1+\alpha)^3}{\beta^6},
\qquad \alpha=c-\beta.
}
\tag{1}
\]
The right-hand side is strictly decreasing in beta: its logarithmic derivative is
\[
-\frac5\alpha-\frac3{1+\alpha}-\frac6\beta<0.
\]
It tends to infinity as beta decreases to zero and to zero as beta increases to c. Therefore (1) has exactly one root in (0,c), and this root is the unique global minimizer of f_delta. No multidimensional search or P=NP oracle is needed.

## 3. Exact-rational certificate algorithm

If A/B and delta are rational, the function
\[
G(\beta)=\frac{2(c-\beta)^5(1+c-\beta)^3}{\beta^6}
\]
is rational at rational beta. Since G is strictly decreasing, rational bisection on (0,c) gives certified lower/upper brackets for the unique optimizer. At each endpoint, compare G(beta) exactly with (A/B)^4 using integer cross-multiplication. To certify the minimum value, evaluate f_delta on the bracket with outward-rounded interval arithmetic; the interval width converges to zero as the bracket is refined.

For each phase interval j, use its own A_j and B_j and solve the same scalar problem. The maximum of the resulting per-interval certified bounds remains a valid phase-period bound. A single common alpha,beta is also valid but may be less sharp.

If A=0 or B=0, handle the degenerate case by the corresponding one-sided limit rather than applying the positive-coefficient root equation. The strict safety margin delta remains explicit and prevents the forbidden alpha+beta=1 boundary.

## 4. Interpretation

This converts the two-parameter Markov-budget tuning problem into one monotone rational root per phase interval. It can reduce the tail bound without changing the underlying PDE hypotheses. The improvement is purely in finite certificate optimization; it does not improve the analytic assumptions or prove that a weak-DSS profile exists.

The P=NP cross-track has no demonstrated connection here: the optimizer is a one-dimensional monotone root with exact rational comparisons and bisection. The Navier--Stokes proof still needs weak-profile existence, pressure/flux closure, profile-to-solution stability, and a finite-energy smooth-data transfer.
