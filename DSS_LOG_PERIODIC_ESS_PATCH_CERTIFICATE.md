# Finite certificate for L3 divergence of a critical log-periodic DSS tail

**Date:** 2026-12-05  
**Status:** conditional, computer-checkable lower-bound lemma.  
**Purpose:** turn a nonzero critical log-periodic leading coefficient into a
finite certificate that its repeated radial shells force infinite L3 mass.

## 1. Tail representation and certificate data

Assume
\[
W(s,r\theta)=r^{-1}P(\xi,\theta)+E(s,r,\theta),
\qquad \xi=\log r-s/2,
\]
where \(P:\mathbb T_\lambda\times S^2\to\mathbb R^3\) is \(C^1\) and
\(\lambda\)-periodic in \(\xi\). Assume the uniform remainder bound
\[
r|E(s,r,\theta)|\le a_0/4
\quad (r\ge R_0,\ s\in[0,S],\ \theta\in S^2).
\tag{1}
\]

A finite patch certificate consists of:
- a point \((\xi_0,\theta_0)\) and a certified lower bound
  \(|P(\xi_0,\theta_0)|\ge a_0>0\);
- a global product-metric derivative bound
  \(\|DP\|_{\mathrm{op}}\le M\);
- rational numbers \(\delta,\sigma\) satisfying
  \(0<\delta<\lambda/2\), \(0<\sigma\le1\), and
\[
\sqrt{\delta^2+\sigma^2}\le \frac{a_0}{2M}
\tag{2}
\]
when \(M>0\). For \(M=0\), condition (2) is automatic.

The product metric is the square root of the sum of squared circular
distance in \(\xi\) and geodesic distance on \(S^2\). A pointwise
interval certificate can prove the first bullet by enclosing
\(|P(\xi_0,\theta_0)|^2\) from below by \(a_0^2\).
