# Lipschitz concentration improves the DSS tail L2 floor

**Date:** 2026-12-06  
**Classification:** conditional functional-analytic lemma; no Navier–Stokes profile or blow-up theorem is constructed.

## Purpose

The weak-H1 fixed-shell transfer uses the spectral inequality
[
\Gamma_\omega\ge \frac43\Gamma_2,
\qquad
\Gamma_m=\int_0^S\int_{S^2}|F(\xi,\omega)|^m\,d\omega\,d\xi,
]
and the simple estimate \(\Gamma_2\ge C_W^{-1}\Gamma_3\), where
\(\|F\|_\infty\le C_W\). The latter discards the known Lipschitz regularity of the limiting tail field.

This note gives a second lower bound on \(\Gamma_2\) using only the Lipschitz constant and the geometry of the log-cylinder. It can be combined with the existing amplitude bound by taking the maximum of the two valid lower bounds.

## Lemma

Let
\[
M_S=(\mathbb R/S\mathbb Z)\times S^2
\]
carry the product metric and product volume. Let \(g:M_S\to[0,\infty)\) be Lipschitz with Lipschitz constant at most \(L>0\), and suppose
\[
G=\int_{M_S}g^3\,dV>0,\qquad B=\int_{M_S}g^2\,dV.
\]
Put \(r_0=\min\{S/2,\pi\}\). Then
\[
\boxed{
B\ge \min\left\{
\frac{G^{5/6}}{(64\pi L^3)^{1/6}},
\frac{r_0G^{2/3}}{(8\pi)^{1/3}}
\right\}.}
\tag{1}
\]

If additionally \(g\le C_W\), then also \(B\ge G/C_W\), so
\[
B\ge\max\left\{\frac{G}{C_W},
\min\left(
\frac{G^{5/6}}{(64\pi L^3)^{1/6}},
\frac{r_0G^{2/3}}{(8\pi)^{1/3}}
\right)\right\}.
\tag{2}
\]

## Proof

Compactness gives a point \(p\in M_S\) where \(g(p)=A=\|g\|_\infty>0\). Let
\[
r=\min\left\{\frac{A}{2L},r_0\right\}.
\]
For every point in the geodesic ball \(B_{M_S}(p,r)\), Lipschitz continuity gives \(g\ge A/2\).

We need a lower bound for the volume of this ball. In product coordinates, the set consisting of a circle interval of length \(r\) centered at the circle coordinate of \(p\), times a spherical cap of geodesic radius \(r/2\), lies inside the product geodesic ball of radius \(r\), since
\[
\sqrt{(r/2)^2+(r/2)^2}<r.
\]
Because \(r\le S/2\), the circle interval has length \(r\). Because \(r\le\pi\), the cap radius \(r/2\le\pi/2\). The cap area is
\[
2\pi(1-\cos(r/2))\ge\frac{r^2}{\pi},
\]
using \(1-\cos x\ge 2x^2/\pi^2\) for \(0\le x\le\pi/2\). Hence
\[
|B_{M_S}(p,r)|\ge r^3/\pi.
\]
It follows that
\[
G\ge\frac{A^3}{8}\frac{r^3}{\pi},
\qquad
B\ge\frac{A^2}{4}\frac{r^3}{\pi}.
\tag{3}
\]
Also, since \(g\le A\), \(G\le AB\), so \(B\ge G/A\).

There are two cases.

**Case 1: \(r=A/(2L)\le r_0\).** Equation (3) gives
\[
G\ge\frac{A^6}{64\pi L^3},
\quad
A\le(64\pi L^3G)^{1/6}.
\]
Therefore
\[
B\ge G/A\ge G^{5/6}/(64\pi L^3)^{1/6}.
\]

**Case 2: \(r=r_0\le A/(2L)\).** Equation (3) gives
\[
G\ge\frac{A^3r_0^3}{8\pi},
\quad
A\le(8\pi G/r_0^3)^{1/3}.
\]
Therefore
\[
B\ge G/A\ge r_0G^{2/3}/(8\pi)^{1/3}.
\]

In either case, \(B\) is at least the minimum of the two displayed expressions, proving (1). The amplitude estimate in (2) follows from \(g^3\le C_Wg^2\). \(\square\)

## Application to the DSS leading tail

For the limiting field \(F\) in the DSS log-cylinder, take \(g=|F|\), \(G=\Gamma_3\), and any valid global Lipschitz bound
\[
L\ge\operatorname{Lip}(|F|).
\]
Then the previous estimate \(\Gamma_2\ge\Gamma_3/C_W\) can be strengthened to the maximum in (2). The existing spherical Hodge/Fourier inequality consequently gives
\[
\Gamma_\omega\ge\frac43\max\left\{
\frac{\Gamma_3}{C_W},
\min\left(
\frac{\Gamma_3^{5/6}}{(64\pi L^3)^{1/6}},
\frac{r_0\Gamma_3^{2/3}}{(8\pi)^{1/3}}
\right)\right\}.
\]
This may improve the uniform-in-phase lower bound for the leading-tail curl and hence the constant in the conditional fixed-shell vorticity estimate.

## Scope and remaining work

- This is a geometric interpolation lemma on the compact log-cylinder, not a new PDE estimate.
- The Lipschitz constant must be derived from the exact profile hypotheses with the correct product metric and period.
- The bound may or may not improve \(\Gamma_3/C_W\) for the actual certified profile; no numerical constants for \(\Gamma_3\), \(L\), or \(S\) are supplied here.
- The projected-tail expansion, ESS endpoint step, spherical spectral gap, profile-to-solution tracking theorem, and unavailable Appendix B certificate remain separate obligations.
- No profile existence, certificate verification, or finite-time blow-up theorem is claimed.

## Relation to existing work

This is intended as an optional strengthening of Section 2 of `research/NS_DSS_VORTICITY_WEAK_H1_FIXED_SHELL_TRANSFER_20261206_GPT62.md`. It does not alter that note's hypotheses or replace any proof step.