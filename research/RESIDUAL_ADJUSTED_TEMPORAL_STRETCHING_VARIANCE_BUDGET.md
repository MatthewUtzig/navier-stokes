# Residual-adjusted temporal stretching variance budget

**Date:** 2026-12-05
**Status:** exact certificate-level corollary of the residual-aware pointwise enstrophy/Sobolev closure. It gives an explicit upper budget for similarity-time fluctuations of normalized positive stretching. It is not a profile construction or a blow-up theorem.

## 1. Setup

Use the notation and hypotheses of
`RESIDUAL_AWARE_POINTWISE_TEMPORAL_ENSTROPHY_SOBLEV_CLOSURE.md`. In particular, assume \(B(s)>0\) on a period \(P\) (or finite window \(I\)), and let
\[
F(s)=\nu A(s)+\frac14B(s)+\frac12B'(s),\qquad
\eta(s)\ge|\delta(s)|
\]
be a certified residual allowance. Define the conservative stretching balance and its positive part by
\[
H(s)=F(s)-\eta(s),\qquad G(s)=H(s)_+.
\]
The residual-aware pointwise inequality at \(q=2\) is
\[
\langle XY^3\rangle
\ge C_S^{-3}\left\langle\frac{G^2}{B}\right\rangle,
\qquad C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Equivalently,
\[
C_S^3\langle XY^3\rangle
\ge\left\langle\frac{G^2}{B}\right\rangle. \tag{1}
\]

## 2. Exact weighted variance decomposition

Define the probability measure on one similarity period by
\[
d\mu_B(s)=\frac{B(s)}{P\bar B}\,ds,\qquad
\bar B=\langle B\rangle,
\]
and the normalized positive stretching rate
\[
g(s)=\frac{G(s)}{B(s)}.
\]
Then
\[
\mathbb E_{\mu_B}[g]=\frac{\bar G}{\bar B},\qquad
\mathbb E_{\mu_B}[g^2]=\frac{1}{\bar B}\left\langle\frac{G^2}{B}\right\rangle,
\]
where \(\bar G=\langle G\rangle\). Therefore
\[
\boxed{\quad
\left\langle\frac{G^2}{B}\right\rangle
=\frac{\bar G^2}{\bar B}
+\bar B\,\operatorname{Var}_{\mu_B}\!\left(\frac{G}{B}\right).
\quad} \tag{2}
\]
This is an identity, not an estimate. It splits the q=2 moment into a mean-stretching term and a nonnegative temporal-variance penalty. The same identity holds on any finite window I after replacing the period length P and period averages by the window length L and interval averages; the probability measure is weighted by B(s) divided by L times the interval average of B.

Combining (1) and (2) gives the variance budget
\[
\boxed{\quad
\operatorname{Var}_{\mu_B}\!\left(\frac{G}{B}\right)
\le
\frac{C_S^3\langle XY^3\rangle-\bar G^2/\bar B}{\bar B}.
\quad} \tag{3}
\]
The right-hand side must be nonnegative. If a validated upper enclosure for \(C_S^3\langle XY^3\rangle\) lies below a validated lower enclosure for \(\bar G^2/\bar B\), the candidate profile is inconsistent before any variance calculation is needed.

## 3. Lower-bound-only form and negative-time-slice penalty

Since \(G=H_+\),
\[
\bar G=\bar H+\bar H_-,\qquad H_-=(-H)_+.
\]
In particular, \(\bar G\ge(\bar H)_+\). Thus a version requiring only the mean residual budget is
\[
\boxed{\quad
\operatorname{Var}_{\mu_B}\!\left(\frac{G}{B}\right)
\le
\frac{C_S^3\langle XY^3\rangle-(\bar H)_+^2/\bar B}{\bar B}.
\quad} \tag{4}
\]
For a periodic profile,
\[
\bar H=\nu\bar A+\frac14\bar B-\bar\eta.
\]
For a finite window \(I=[s_0,s_1]\), \(L=s_1-s_0\),
\[
\bar H_I=\nu\bar A_I+\frac14\bar B_I
+\frac{B(s_1)-B(s_0)}{2L}-\bar\eta_I.
\]
No endpoint closure is assumed in the finite-window form.

When \(\bar H>0\), the mean term itself separates into a baseline and a negative-slice penalty:
\[
\frac{\bar G^2}{\bar B}
=\frac{\bar H^2}{\bar B}
+\frac{2\bar H\,\bar H_-+\bar H_-^2}{\bar B}. \tag{5}
\]
Consequently, the q=2 Sobolev moment must pay for both:
1. time intervals on which even the residual-adjusted stretching balance \(H\) is negative; and
2. variance of the normalized positive stretching \(G/B\) under the enstrophy-weighted time measure \(\mu_B\).

## 4. Certificate interpretation

A validated approximate profile supplies enclosures for \(A,B,B'\), the residual allowance \(\eta\), and the mixed moment \(\langle XY^3\rangle\). From these one can compute:
- \(\bar H\) and \(\bar H_-\);
- \(\bar G\);
- the enstrophy-weighted mean \(\bar G/\bar B\);
- the enstrophy-weighted variance of \(G/B\);
- the upper variance budget in (3) or (4).

A candidate is rejected if the certified variance exceeds the upper budget, or if the budget is negative. If only lower bounds for \(\bar G\) are known, use (4), which is weaker but remains valid.

The weighting by \(B(s)\) is essential: it measures fluctuations in stretching relative to the enstrophy present at each similarity time, rather than treating low- and high-enstrophy phases equally.

## 5. Scope

This is an exact algebraic refinement of the residual-aware q=2 estimate. It does not create a new PDE solution, prove stability of a profile, control spatial tails, or establish smooth-data blow-up. The exact-rational checker validates the weighted variance identity, negative-slice decomposition, and variance-budget logic; it does not certify numerical profile data or the sharp Sobolev inequality.

---
