# Tail-localized Hardy gap for DSS enstrophy

**Date:** 2026-12-06
**Classification:** conditional necessary profile constraint; not a profile construction or a Navier–Stokes blow-up proof.

## Statement

Let \(W(s,y)\) be a smooth, divergence-free, similarity-periodic profile on \([0,P]\times\mathbb R^3\), and set
\[
\Omega=\nabla\times W,\quad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
\lambda=\lambda_{\max}(S),\quad
B(s)=\|\Omega(s)\|_2^2,\quad A(s)=\|\nabla\Omega(s)\|_2^2.
\]
Assume, for constants \(C_\Omega,b_*>0\),
\[
|\Omega(s,y)|\le C_\Omega(1+|y|)^{-2},\qquad
B(s)\ge b_*,
\]
and \(A\in L^1(0,P)\). Assume also that the period-averaged enstrophy identity is justified:
\[
\int_0^P\!\int_{\mathbb R^3}\Omega\cdot S\Omega
=\nu\int_0^P A(s)\,ds+\tfrac14\int_0^P B(s)\,ds.
\tag{1}
\]
The integrability and cutoff hypotheses needed for (1) must be established independently for any proposed profile; smoothness alone is not being used as a substitute.

Define the rational radius and Hardy constant
\[
R=\max\left\{1,\frac{176}{7}\frac{C_\Omega^2}{b_*}\right\},
\qquad \gamma=\frac1{8R^2}.
\tag{2}
\]
Then, for almost every phase,
\[
A(s)\ge\gamma B(s).
\tag{3}
\]
Consequently, writing \(\bar A=P^{-1}\int_0^P A\) and \(\bar B=P^{-1}\int_0^P B\),
\[
\bar A\ge\gamma\bar B.
\tag{4}
\]

## Proof

For \(R\ge1\), the vorticity tail gives
\[
\int_{|y|>R}|\Omega|^2
\le4\pi C_\Omega^2\int_R^\infty\frac{r^2}{(1+r)^4}\,dr
\le\frac{4\pi C_\Omega^2}{R}.
\]
Using \(\pi<22/7\) and (2), this is at most \(b_*/2\). (When the maximum in (2) is attained at 1, the same inequality follows from \((176/7)C_\Omega^2/b_*\le1\).) Thus
\[
\int_{B_R}|\Omega(s,y)|^2\,dy\ge B(s)-b_*/2\ge B(s)/2.
\tag{5}
\]
The three-dimensional Hardy inequality, applied componentwise to \(\Omega(s,\cdot)\in\dot H^1\), gives
\[
A(s)\ge\frac14\int\frac{|\Omega|^2}{|y|^2}\,dy
\ge\frac1{4R^2}\int_{B_R}|\Omega|^2
\ge\frac{B(s)}{8R^2}.
\]
This proves (3) and hence (4).

## Strain consequences

By the Rayleigh bound \(\Omega\cdot S\Omega\le\lambda|\Omega|^2\), (1) and (4) imply
\[
\int_0^P\!\int\lambda|\Omega|^2
\ge (\tfrac14+\nu\gamma)\int_0^P B(s)\,ds.
\tag{6}
\]
Put \(m=\tfrac14+\nu\gamma\). For any \(c<m\),
\[
\int_0^P\!\int(\lambda-c)_+|\Omega|^2
\ge(m-c)\int_0^P B(s)\,ds.
\tag{7}
\]
If, in addition, a validated global strain cap \(\lambda\le M\) is known, with \(M>c\), then
\[
(\lambda-c)_+\le(M-c)\mathbf1_{\{\lambda>c\}},
\]
and therefore
\[
\frac{\int_0^P\!\int_{\{\lambda>c\}}|\Omega|^2}
{\int_0^P B(s)\,ds}
\ge\frac{m-c}{M-c}.
\tag{8}
\]
In particular, \(M\ge m\); otherwise the assumed profile and identity are incompatible. At \(c=1/4\), when \(M>1/4\), the enstrophy-weighted superlevel fraction is at least
\[
\frac{\nu\gamma}{M-1/4}.
\tag{9}
\]

The scalar fraction in (8) is sharp using only a weighted-mean lower bound and an upper cap: a two-point distribution supported at \(c\) and \(M\) saturates it. Any improvement needs additional PDE structure.

## Scope and next proof obligation

This is a necessary constraint on a hypothetical DSS profile. It does **not** construct a profile, verify any numerical certificate, establish the hypotheses from a weak-to-smooth theorem, or prove unforced blow-up. The next decisive step is to obtain certified values of \(C_\Omega\), \(b_*\), and (if used) \(M\) from actual profile data, and independently prove the integrability and cutoff passage in (1).
