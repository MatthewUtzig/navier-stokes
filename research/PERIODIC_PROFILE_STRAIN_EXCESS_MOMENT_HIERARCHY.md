# Higher-moment hierarchy for periodic-profile strain excess

**Date:** 2026-12-05
**Status:** exact necessary inequalities obtained by integrating the threshold-excess estimate.
**Scope:** the same smooth, decaying, similarity-periodic profile class and averaged vorticity-enstrophy identity used in the preceding strain notes.

## 1. Threshold inequality

Set \(\lambda=\lambda_{\max}(S)\), \(A=\overline{\|\nabla\Omega\|_2^2}\), and \(B=\overline{\|\Omega\|_2^2}\), with \(A,B>0\). The Rayleigh quotient and averaged identity give, for every real \(c\),
\[
F(c):=\overline{\int(\lambda-c)_+|\Omega|^2}
\ge \nu A+(\tfrac14-c)B.
\]

Assume \(\lambda\le M\) almost everywhere and put \(\delta=M-1/4>0\).

## 2. Moment hierarchy

For any integer \(k\ge1\), multiply the threshold inequality by \((c-1/4)^{k-1}\) and integrate over \(c\in[1/4,M]\). Tonelli applies to the nonnegative left side. For each \(\lambda\le M\),
\[
\int_{1/4}^{M}(c-\tfrac14)^{k-1}(\lambda-c)_+\,dc
=\frac{(\lambda-\tfrac14)_+^{k+1}}{k(k+1)}.
\]
The right side integrates exactly:
\[
\int_0^\delta x^{k-1}(\nu A-Bx)\,dx
=\frac{\nu A\delta^k}{k}-\frac{B\delta^{k+1}}{k+1}.
\]
Therefore
\[
\boxed{
\overline{\int(\lambda-\tfrac14)_+^{k+1}|\Omega|^2}
\ge (k+1)\nu A\delta^k-kB\delta^{k+1}.
}
\]
For \(k=1\), this recovers the second-moment estimate. For \(k=2\), it gives the cubic-moment bound
\[
\overline{\int(\lambda-\tfrac14)_+^3|\Omega|^2}
\ge 3\nu A\delta^2-2B\delta^3.
\]

The lower bound is strictly positive when
\[
0<\delta<\frac{k+1}{k}\nu\frac AB.
\]
A negative right-hand side is merely vacuous, not a contradiction.

## 3. Use and limitations

This hierarchy supplies a family of necessary weighted moment constraints for any candidate profile with a certified global upper bound on principal strain. It can reject a candidate when a rigorously computed upper bound for a moment lies below the required lower bound.

Every moment certificate must cover all space and one similarity period, including tails. A sampled grid maximum or moment is not a proof without validated interpolation and tail estimates. These inequalities do not construct a profile, prove dynamical accessibility, or establish blow-up.
