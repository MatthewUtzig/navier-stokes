# Positive measure of infinite-\(L^3\) phases from positive DSS trace

**Date:** 2026-12-06  
**Status:** conditional phase-measure theorem. Strengthens the phase-averaged logarithmic \(L^3\) divergence by identifying a positive-measure set of similarity phases with infinite spatial \(L^3\) norm. Not a profile construction or a blow-up theorem.

## 1. Hypotheses and notation

Let \(W(s,y)\) be a measurable backward DSS profile with period \(P>0\), allowing a fixed orthogonal return. For \(r\ge R_0\), set
\[
Z_r(s,\theta)=rW(s,r\theta),\qquad
S(r)=\int_0^P\int_{\mathbb S^2}|Z_r(s,\theta)|^2\,d\theta\,ds.
\]
Assume
\[
S(r)\longrightarrow L>0
\]
and the uniform Type-I profile envelope
\[
|Z_r(s,\theta)|\le K
\quad (r\ge R_0,\ s\in[0,P],\ \theta\in\mathbb S^2).
\tag{1}
\]
Increase \(R_0\) if needed so \(S(r)\ge L/2\) for every \(r\ge R_0\).

Define
\[
g_s(r)=\int_{\mathbb S^2}|Z_r(s,\theta)|^3\,d\theta,
\qquad G=4\pi K^3.
\]
Then \(0\le g_s(r)\le G\).

## 2. Uniform positive phase-average of the cubic trace

Hölder on the phase-sphere cylinder of measure \(4\pi P\) gives
\[
\int_0^P g_s(r)\,ds
=\int_0^P\int_{\mathbb S^2}|Z_r|^3
\ge \frac{S(r)^{3/2}}{\sqrt{4\pi P}}
\ge c,
\]
where
\[
c=\frac{L^{3/2}}{4\sqrt{2\pi P}}>0.
\tag{2}
\]

## 3. Logarithmic averages and reverse Fatou

Choose \(R_n=2^nR_0\), \(n\ge1\), and define
\[
A_n(s)=\frac{1}{\log(R_n/R_0)}
\int_{R_0}^{R_n}g_s(r)\,\frac{dr}{r}.
\]
The envelope gives \(0\le A_n(s)\le G\). By Tonelli and (2),
\[
\begin{aligned}
\int_0^P A_n(s)\,ds
&=\frac{1}{\log(R_n/R_0)}
\int_{R_0}^{R_n}\left(\int_0^P g_s(r)\,ds\right)\frac{dr}{r}\\
&\ge c.
\end{aligned}
\tag{3}
\]
Set \(A_\infty(s)=\limsup_{n\to\infty}A_n(s)\). Since \(0\le A_n\le G\), applying Fatou to \(G-A_n\) yields the reverse-Fatou inequality
\[
\int_0^P A_\infty(s)\,ds
\ge \limsup_{n\to\infty}\int_0^P A_n(s)\,ds
\ge cP.
\tag{4}
\]

Let
\[
E=\{s\in[0,P]:A_\infty(s)\ge c/2\}.
\]
Because \(A_\infty\le G\),
\[
cP\le\int_0^P A_\infty(s)\,ds
\le \frac{cP}{2}+G|E|.
\]
Therefore
\[
\boxed{|E|\ge \frac{cP}{2G}
=\frac{L^{3/2}\sqrt P}{32\pi K^3\sqrt{2\pi}}>0.}
\tag{5}
\]

For every \(s\in E\), infinitely many \(n\) satisfy \(A_n(s)\ge c/4\). Hence
\[
\int_{R_0}^{R_n}g_s(r)\,\frac{dr}{r}
\ge \frac{c}{4}\log(R_n/R_0)\longrightarrow\infty
\]
along that subsequence. Polar coordinates identify this integral with the truncated spatial cubic norm:
\[
\int_{R_0<|y|<R_n}|W(s,y)|^3\,dy
=\int_{R_0}^{R_n}g_s(r)\,\frac{dr}{r}.
\]
Thus
\[
\boxed{\|W(s)\|_{L^3(\mathbb R^3)}=\infty
\quad\text{for every }s\in E,\qquad |E|>0.}
\tag{6}
\]

The orthogonal DSS return preserves spatial \(L^3\) norms, so this positive-measure phase obstruction repeats over every similarity period.

## 4. Interpretation

The positive spherical trace plus the Type-I envelope implies more than failure of a uniform phasewise \(L^3\) bound: a quantitatively positive-measure set of phases has infinite spatial \(L^3\) norm.

This strengthens the phase-averaged logarithmic divergence result. It also shows that a Kato/ESS continuation argument requiring \(L^3_x\) data cannot be applied at those phases. Finite-energy cutoff data may still be considered in another topology, but no convergence in critical \(L^3\) is available for these phases.

## 5. Scope and remaining obligations

- The result is conditional on the positive trace law and the uniform Type-I envelope.
- It does not prove either hypothesis from the Navier–Stokes equations.
- It does not construct a nonzero DSS profile or produce finite-energy blow-up initial data.
- It does not exclude localized stability, a different gluing topology, or non-global-DSS core constructions.
- The external Appendix B certificate, interval-arithmetic verification, weak-to-smooth upgrade, and finite-energy gluing/stability remain outstanding.
- No P=NP implication is used or claimed.

The only analytic tools beyond the stated hypotheses are Hölder, Tonelli, reverse Fatou for uniformly bounded functions, and polar coordinates.
