# Critical DSS tails: full Lorentz endpoint classification

**Date:** 2026-12-06  
**Status:** conditional theorem from explicit two-sided log-shell hypotheses; not a profile construction or blow-up theorem.

## Statement

Let \(W(s,r\theta)\) be a measurable vector field in three dimensions. Fix a phase \(s\). Assume that for all \(r\ge R_0\),
\[
|W(s,r\theta)|\le C/r,
\]
and that there are an angular patch \(\Gamma\subset S^2\) of area \(m>0\), a log-period \(\lambda>0\), a positive amplitude \(a\), and an interval \(I\) of positive length such that
\[
|W(s,r\theta)|\ge a/r
\quad\text{if }\theta\in\Gamma,\quad \log r-s/2\in I+k\lambda
\]
for every sufficiently large integer \(k\). No restriction \(|I|<\lambda\) is needed: replace \(I\) by any positive-length subinterval of length less than \(\lambda\), so its translates are disjoint.

Then the exterior tail satisfies
\[
W(s,\cdot)\in L^{3,\infty}(\{|y|>R_0\})
\quad\text{but}\quad
W(s,\cdot)\notin L^{3,q}(\{|y|>R_0\})
\quad\text{for every }0<q<\infty.
\]
In particular it is not in strong \(L^3=L^{3,3}\).

## Proof

Write \(d\in(0,\lambda)\) for the length of the selected subinterval. The upper bound implies
\[
\{|W|>t\}\cap\{r\ge R_0\}\subseteq\{R_0\le r<C/t\},
\]
so \(\sup_{t>0}t^3|\{|W|>t\}\cap\{r\ge R_0\}|\le 4\pi C^3/3\). This is the weak-\(L^3\) bound.

For the lower bound, let the selected log-shells have radial endpoints
\[
r_k^-=A e^{k\lambda},\qquad r_k^+=A e^{d}e^{k\lambda},
\]
where the fixed phase shift is absorbed into \(A>0\). For sufficiently small \(t>0\), choose the largest sufficiently large integer \(k(t)\) for which \(r_{k(t)}^+\le a/(2t)\). Maximality gives
\[
r_{k(t)}^+>e^{-\lambda}a/(2t).
\]
On this shell and angular patch, \(|W|\ge a/r\ge 2t\), hence the shell lies in \(\{|W|>t\}\). Its volume is
\[
\frac{m}{3}\big((r_k^+)^3-(r_k^-)^3\big)
=\frac{m}{3}(1-e^{-3d})(r_k^+)^3
\ge c_0 t^{-3},
\]
where \(c_0=\frac{m}{3}(1-e^{-3d})(e^{-\lambda}a/2)^3>0\). Thus the distribution function obeys \(\mu_W(t)\ge c_0t^{-3}\) for all sufficiently small \(t\).

For the Lorentz quasi-norm, the distribution-function characterization gives, up to an inessential normalization,
\[
\|W\|_{L^{3,q}}^q\asymp
\int_0^\infty [t\,\mu_W(t)^{1/3}]^q\,\frac{dt}{t}.
\]
The lower distribution bound makes the integrand bracket at least \(c_0^{1/3}>0\) for all sufficiently small \(t\), so the integral diverges for every finite \(q\). This proves the claim.

## Consequences and non-consequences

1. The tail is exactly at the weak critical endpoint: it has a bounded weak-\(L^3\) norm but fails every finite Lorentz refinement \(L^{3,q}\).
2. The ESS endpoint regularity criterion requires strong \(L^3\), so weak-\(L^3\) boundedness alone does not activate that criterion.
3. This does **not** show that the full DSS profile solves Navier–Stokes, has the required pressure, or generates admissible finite-energy data.
4. A finite-energy physical reconstruction must localize/match the infinite profile tail. The distribution lower bound must then be proved on a growing family of physical annuli; the unlocalized profile estimate cannot simply be transferred to the physical solution.
5. The conclusion is phasewise. Uniformity over a similarity period requires the upper and lower constants, angular patch, and remainder threshold to be uniform in phase.

## Reference

Escauriaza, Seregin and Šverák (2003), “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58(2), 211–250.
