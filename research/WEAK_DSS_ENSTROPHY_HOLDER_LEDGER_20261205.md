# Weak DSS enstrophy identity: exact integrability ledger

**Date:** 2026-12-05  
**Status:** reproducibility supplement; conditional analytic estimate, not a blowup theorem.  
**Target:** justify every global product used in the period-averaged weak-profile enstrophy identity from the weak DSS predicate alone.

## 1. Assumptions

On one finite similarity period \([0,P]\), assume
\[
W\in L^\infty_sL^6_y,\quad
G=\nabla W\in L^\infty_sL^2_y,\quad
H=\nabla G\in L^2_sL^2_y,
\]
with \(P<\infty\), \(\nabla\cdot W=0\), and the weak profile equation. Let \(\Omega=\nabla\times W\). Then
\[
\Omega\in L^\infty_sL^2_y\cap L^2_sH^1_y.
\]
The homogeneous Sobolev inequality gives \(G,\Omega\in L^2_sL^6_y\).

## 2. Interpolation ledger

Interpolating the common bounds gives
\[
G,\Omega\in L^4_sL^3_y,
\qquad
\Omega\in L^8_sL^{12/5}_y.
\]
The second inclusion uses interpolation parameter \(1/4\) between \(L^\infty_sL^2_y\) and \(L^2_sL^6_y\).

The exact reciprocal-exponent sums are:

| Product | Time reciprocal sum | Space reciprocal sum | Result |
|---|---:|---:|---|
| \(|G||\Omega|^2\) | \(1/4+1/4+1/4=3/4\) | \(1/3+1/3+1/3=1\) | \(L^{4/3}_sL^1_y\) |
| \(W\Omega\nabla\Omega\) | \(0+1/4+1/2=3/4\) | \(1/6+1/3+1/2=1\) | \(L^{4/3}_sL^1_y\) |
| \(W|\Omega|^2\) | \(0+1/8+1/8=1/4\) | \(1/6+5/12+5/12=1\) | \(L^4_sL^1_y\) |

All three are integrable in spacetime because the period is finite. In particular, the cutoff transport error is controlled using the stronger \(L^8_sL^{12/5}_y\) interpolation for \(\Omega\); using only \(L^4_sL^3_y\) in that product would not give the required spatial Hölder equality.

The remaining cutoff errors use
\[
\nabla\Omega\in L^2_sL^2_y,\qquad
\Omega\in L^2_sL^2_y,
\]
and \(|\Omega|^2\in L^\infty_sL^1_y\). Thus
\[
\left|\iint\nabla\Omega:(\Omega\otimes\nabla\chi_R)\right|
\le {C\over R}\|\nabla\Omega\|_{L^2_{s,y}}\|\Omega\|_{L^2_{s,y}},
\]
while the drift cutoff is bounded by
\[
C\int_0^P\int_{|y|\ge R}|\Omega|^2\,dy\,ds\longrightarrow0.
\]

## 3. Enstrophy identity and coefficient

The distributional curl equation is
\[
\partial_s\Omega-\Delta\Omega
 +(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
 +\tfrac12(y\cdot\nabla)\Omega+\Omega=0.
\]
After local Hilbert-triple testing, radial cutoff removal, and cancellation of the twisted-period endpoint enstrophy traces, the weak predicate implies
\[
\boxed{
A+\tfrac14B
={1\over P}\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy\,ds,
}
\]
where \(S=(G+G^T)/2\),
\[
A={1\over P}\int_0^P\|\nabla\Omega\|_2^2ds,
\qquad
B={1\over P}\int_0^P\|\Omega\|_2^2ds.
\]
The coefficient is \(1-3/4=1/4\): the explicit \(+\Omega\) contributes \(+1\), and the half-dilation drift contributes \(-3/4\) in three dimensions.

For \(\lambda=\lambda_{\max}(S)\), this yields
\[
\overline{\int}(\lambda-c)_+|\Omega|^2
\ge A+(\tfrac14-c)B.
\]
Jensen with the finite measure \(d\mu=P^{-1}|\Omega|^2dsdy\), of mass \(B\), gives for every real \(p\ge1\) and \(c<1/4+A/B\),
\[
\boxed{
\overline{\int}(\lambda-c)_+^p|\Omega|^2
\ge { [A+(\tfrac14-c)B]^p\over B^{p-1}}.
}
\]

## 4. Scope and proof boundary

This is a necessary condition for a weak DSS profile satisfying the stated predicate. It does **not** construct such a profile, verify an external numerical certificate, prove a weak-to-smooth upgrade, or establish finite-time blowup from smooth finite-energy data. The local Hilbert-triple chain rule, cutoff limit, and twisted endpoint trace must still be formalized or independently audited at the level of the full theorem.

The companion exact-arithmetic script checks only the reciprocal-exponent sums and the coefficient bookkeeping. It is not a PDE proof.
