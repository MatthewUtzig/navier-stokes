# Critical DSS tails: weak-L3 versus strong-L3

**Date:** 2026-12-06
**Status:** rigorous conditional norm-classification lemma; not a profile construction or blow-up theorem.

## 1. Setup

Let a measurable vector field on the exterior region satisfy
\[
|W(s,r\theta)|\le C r^{-1},\qquad r\ge R_0,
\]
uniformly for similarity phases in a compact period. Suppose additionally that for each phase there are a log-radius interval I of length d>0, an angular patch \(\Gamma\subset S^2\) of area \(m>0\), a number a>0, and a uniform remainder threshold such that
\[
|W(s,r\theta)|\ge a r^{-1}
\]
whenever \(\log r-s/2\in I+k\lambda\), \(\theta\in\Gamma\), and k is sufficiently large.

This is the lower-tail hypothesis supplied by a nonzero continuous log-periodic leading coefficient with a uniform little-o remainder.

## 2. Weak-L3 upper bound

For every \(\eta>0\), the exterior superlevel set obeys
\[
\{|W|>\eta\}\cap\{r\ge R_0\}
\subseteq \{R_0\le r<C/\eta\}.
\]
Consequently,
\[
\eta^3\,|\{|W|>\eta\}\cap\{r\ge R_0\}|
\le \frac{4\pi}{3}C^3.
\]
Thus the exterior tail is uniformly in weak \(L^3=L^{3,\infty}\). A uniformly bounded compact core contributes a finite weak-L3 quantity as well.

## 3. Strong-L3 lower bound

On every selected log-radius shell, spherical coordinates give
\[
\int_{\text{shell}} |W|^3\,dy
\ge a^3 m\int_{e^{s/2+\xi_-+k\lambda}}^{e^{s/2+\xi_++k\lambda}}\frac{dr}{r}
=a^3m d.
\]
The shells are disjoint and there are infinitely many. Hence
\[
\int_{|y|>R_0}|W(s,y)|^3\,dy=\infty
\]
for every phase s.

Therefore, under the stated upper and lower hypotheses, the critical tail belongs to \(L^{3,\infty}\) but not to strong \(L^3\).

## 4. General radial shell exponent

For a tail of size \(r^{-\alpha}\), its p-th power radial mass on a fixed-width logarithmic shell is proportional to
\[
\int_{e^{k\lambda+a}}^{e^{k\lambda+b}} r^{2-p\alpha}\,dr.
\]
After the substitution \(r=e^\tau\), this equals
\[
e^{(3-p\alpha)k\lambda}
\int_a^b e^{(3-p\alpha)\tau}\,d\tau.
\]
Thus:
- \(p\alpha<3\): shell masses grow geometrically;
- \(p\alpha=3\): each shell contributes the same positive amount, giving logarithmic divergence;
- \(p\alpha>3\): shell masses are summable.

At the Navier–Stokes critical pair \((p,\alpha)=(3,1)\), the shell contribution is exactly scale-neutral.

## 5. Consequence for the ESS endpoint test

The Escauriaza–Seregin–Šverák endpoint criterion uses bounded strong \(L^3\), not merely bounded weak \(L^3\). Hence this classification explains why the critical \(r^{-1}\), nonzero log-periodic tail can evade that particular endpoint obstruction while still having a controlled weak-L3 upper bound.

This is only a compatibility statement. It does not show that such a tail solves the full profile equation, satisfies the required energy/pressure matching, or arises from admissible finite-energy initial data. The full DSS profile may also have infinite energy; a localized physical solution needs a separate matching and tracking theorem.

## 6. Proof obligations retained

1. Verify the uniform \(C/r\) upper bound and uniform nonzero leading coefficient from the actual profile/certificate.
2. Verify the little-o remainder uniformly in phase, angle on the selected patch, and all sufficiently large shells.
3. Establish the full nonlinear profile equation and pressure compatibility.
4. For a localized solution, prove the lower shell bound on a growing family of physical annuli and control all cutoff/outer-region errors.
5. Do not infer finite-time blow-up from this norm classification alone.

## Reference

Escauriaza, Seregin and Šverák (2003), “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58(2), 211–250.
