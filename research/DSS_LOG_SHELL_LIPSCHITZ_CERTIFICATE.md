# Quantitative Lipschitz patch certificate for critical DSS L3 divergence

**Date:** 2026-12-05  
**Status:** conditional lemma; finite, checkable lower-bound certificate.  
**Scope:** strengthens the qualitative continuity argument in
`DSS_LOG_PERIODIC_ESS_COMPATIBILITY.md` by making the patch size and
per-shell lower bound explicit from a pointwise interval enclosure and a
global derivative bound.

## Theorem

Let
\[
W(s,r\theta)=r^{-1}P(\log r-s/2,\theta)+E(s,r,\theta),
\]
for \(r\ge R_0\), \(s\in[0,S]\), where
\(P:\mathbb T_\lambda\times S^2\to\mathbb R^3\) is continuously
differentiable and \(\lambda\)-periodic in its first variable. Equip
\(\mathbb T_\lambda\times S^2\) with the product metric
\[
d((\xi,\theta),(\xi_0,\theta_0))
=\sqrt{d_{\mathbb T_\lambda}(\xi,\xi_0)^2+
       d_{S^2}(\theta,\theta_0)^2}.
\]
Assume the uniform tail remainder estimate
\[
r|E(s,r,\theta)|\le a_0/4
\quad(r\ge R_0,\ s\in[0,S],\theta\in S^2),
\tag{1}
\]
and a certified patch witness
\[
|P(\xi_0,\theta_0)|\ge a_0>0,
\qquad \|DP\|_{\mathrm{op}}\le M.
\tag{2}
\]
Choose rational \(\delta,\sigma\) such that
\[
0<\delta<\lambda/2,\quad 0<\sigma\le1,\quad
\sqrt{\delta^2+\sigma^2}\le a_0/(2M)
\tag{3}
\]
when \(M>0\); for \(M=0\), the last condition is unnecessary.

Then, for every \(s\in[0,S]\), the profile has infinite critical norm:
\[
\int_{|y|>R_1}|W(s,y)|^3\,dy=\infty
\]
for every sufficiently large \(R_1\). More quantitatively, each sufficiently
large logarithmic shell indexed by \(k\) contributes at least
\[
\boxed{\frac{\pi a_0^3\delta\sigma^2}{48}}
\tag{4}
\]
to the integral.

## Proof

By the global derivative bound and the mean-value inequality on the product
manifold, every point satisfying
\[
d_{\mathbb T_\lambda}(\xi,\xi_0)\le\delta,
\qquad d_{S^2}(\theta,\theta_0)\le\sigma
\]
obeys
\[
|P(\xi,\theta)-P(\xi_0,\theta_0)|
\le M\sqrt{\delta^2+\sigma^2}\le a_0/2.
\]
Consequently \(|P(\xi,\theta)|\ge a_0/2\) on this product patch.
Combining this with (1) gives
\[
r|W(s,r\theta)|\ge a_0/2-a_0/4=a_0/4
\tag{5}
\]
whenever \(\log r-s/2\) lies in the phase interval
\([\xi_0-\delta+k\lambda,\xi_0+\delta+k\lambda]\) and
\(d_{S^2}(\theta,\theta_0)\le\sigma\).

The geodesic cap of angular radius \(\sigma\) has area
\(2\pi(1-\cos\sigma)\). For \(0\le\sigma\le1\), the alternating
Taylor estimate gives
\[
1-\cos\sigma\ge \sigma^2/2-\sigma^4/24
\ge 11\sigma^2/24>\sigma^2/3.
\]
Thus its area is at least \(2\pi\sigma^2/3\).

The radial interval corresponding to phase shell \(k\) is
\[
r\in[e^{s/2+\xi_0-\delta+k\lambda},
      e^{s/2+\xi_0+\delta+k\lambda}].
\]
These intervals are pairwise disjoint because \(2\delta<\lambda\).
On each such shell, (5) implies
\[
\begin{aligned}
\int_{\text{shell}}|W|^3\,dy
&\ge (a_0/4)^3\,
   \frac{2\pi\sigma^2}{3}\,
   \int_{r_-}^{r_+}\frac{dr}{r}\\
&=(a_0/4)^3\frac{2\pi\sigma^2}{3}(2\delta)
=\frac{\pi a_0^3\delta\sigma^2}{48}.
\end{aligned}
\]
Infinitely many such shells lie beyond any fixed radius, so summing their
uniformly positive contributions proves divergence. QED.

## Certificate interface

A verifier need only check:

1. A rigorous interval lower bound for \(|P(\xi_0,\theta_0)|^2\)
   is at least \(a_0^2\).
2. A rigorous global operator-norm bound \(\|DP\|_{op}\le M\).
3. Positive rational \(\delta,\sigma\), with \(2\delta<\lambda\),
   \(\sigma\le1\), and the squared form
   \(\delta^2+\sigma^2\le a_0^2/(4M^2)\) when \(M>0\).
4. The uniform remainder bound (1), including its quantifiers in
   \(s,r,\theta\).

The squared inequality avoids square-root rounding in a rational or
interval-arithmetic checker. The area estimate is analytic and uses only
\(\sigma\le1\); no floating-point trigonometric evaluation is needed.

## Logical boundary

This lemma does **not** produce a profile \(P\), establish the uniform
remainder estimate, or validate the Alpöge–Buckmaster certificate. It
turns those inputs, if independently certified, into an explicit L3
obstruction. In particular, it applies to a global DSS tail; it does not
transfer an inner asymptotic profile to a localized finite-energy solution.
