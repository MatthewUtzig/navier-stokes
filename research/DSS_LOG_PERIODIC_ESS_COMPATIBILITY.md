# ESS compatibility of log-periodic discretely self-similar tails

**Date:** 2026-12-05

**Status:** conditional endpoint-regularity theorem for exact global DSS
profiles. This is a consistency test, not a blow-up construction.

## 1. Physical similarity variables and the endpoint criterion

Let a candidate finite-time singularity occur at \(T\), and write
\[
u(t,x)=(T-t)^{-1/2}W(s,y),\qquad
s=-\log(T-t)+s_0,\qquad
y=x/\sqrt{T-t}.
\]
The critical Lebesgue norm is exactly invariant:
\[
\|u(t)\|_{L^3(\mathbb R^3)}^3
=\int_{\mathbb R^3}|W(s,y)|^3\,dy
=\|W(s)\|_3^3.
\tag{1}
\]
If the profile is discretely self-similar up to an orthogonal map,
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]
then \(\|W(s+S)\|_3=\|W(s)\|_3\).

The Escauriaza–Seregin–Šverák endpoint criterion says that a suitable
unforced Navier–Stokes solution with
\[
\sup_{T-\varepsilon<t<T}\|u(t)\|_3<\infty
\]
cannot develop a singularity at \(T\). Thus an exact global DSS candidate
must not have a uniformly finite \(L^3\) profile norm over one similarity
period if it is to represent blow-up.
## 2. Fast-decaying harmonic-gradient branches are ESS-incompatible

The companion result DSS_LOG_PERIODIC_GENERAL_EXPONENT_SELECTION.md
classifies a nonzero smooth uniform log-periodic leading tail under its
exact DSS hypotheses. Besides the critical vortical exponent \(\alpha=1\),
the only positive-exponent alternatives are curl-free harmonic-gradient
multipoles with \(\alpha=3,4,5,\ldots\); the exponent-2 monopole is removed
by global zero flux.

Suppose the full global profile has the uniform tail bound
\[
|W(s,r\theta)|\le C r^{-\alpha},
\qquad r\ge R_0,\quad s\in[0,S],
\]
with \(\alpha>1\), and is uniformly bounded on compact spatial sets.
Then
\[
\sup_{s\in[0,S]}\int_{|y|>R_0}|W(s,y)|^3\,dy
\le 4\pi C^3\int_{R_0}^{\infty}r^{2-3\alpha}\,dr<\infty.
\tag{2}
\]
The local contribution is also uniformly finite. DSS closure extends this
bound to all \(s\). By (1), the physical solution has bounded
\(L^\infty_tL^3_x\) norm near \(T\), so the endpoint criterion excludes
blow-up.

In particular, the \(\alpha\ge3\) harmonic-gradient alternatives cannot
be the full far-field tail of an exact global DSS blow-up solution in
this smooth, uniformly controlled class. They remain possible leading
solutions of the pressure-free asymptotic system, but not blow-up profiles
satisfying the additional global \(L^3\) hypotheses.
## 3. A nonzero critical log-periodic tail necessarily has infinite L3

At \(\alpha=1\), the companion transport theorem gives
\[
W(s,r\theta)=r^{-1}P(\log r-s/2,\theta)+o(r^{-1}),
\tag{3}
\]
where \(P(\xi,\theta)\) is continuous, nonzero, and periodic in \(\xi\)
with some period \(\lambda>0\). The orthogonal DSS twist restricts its
Fourier modes but does not change the following norm argument.

Because \(P\) is continuous and nonzero, there exist an interval
\(I=(\xi_-,\xi_+)\) of positive length less than \(\lambda\), an open
angular patch \(\Omega\subset S^2\) of positive area, and \(a>0\) such that
\[
|P(\xi,\theta)|\ge 2a
\quad\text{on }I\times\Omega.
\]
Uniformity of the little-\(o\) in (3) gives, for all sufficiently large
\(r\),
\[
|W(s,r\theta)|\ge a/r
\]
whenever \(\log r-s/2\in I+k\lambda\) and \(\theta\in\Omega\).
For fixed \(s\), these conditions select infinitely many disjoint
geometric radial shells. Consequently
\[
\begin{aligned}
\int_{|y|>R}|W(s,y)|^3\,dy
&\ge a^3|\Omega|
\sum_{k\ge k_0}
\int_{\exp(s/2+\xi_-+k\lambda)}
     ^{\exp(s/2+\xi_++k\lambda)}
\frac{dr}{r}\\
&=a^3|\Omega|(\xi_+-\xi_-)
\sum_{k\ge k_0}1
=\infty.
\end{aligned}
\tag{4}
\]
Thus every phase \(s\) has an infinite \(L^3\) tail. The repeated
log-radius structure prevents a smooth nonzero leading coefficient from
hiding in angular caps whose measure shrinks to zero with radius: a fixed
positive-area patch recurs on infinitely many shells.

This branch is compatible with the ESS necessary condition in the limited
sense that it is not uniformly \(L^3\). It does not prove blow-up.
## 4. Combined classification and what it says about a blow-up search

Under the exact global DSS and uniform smooth log-periodic tail hypotheses:

- A nonzero \(\alpha\ge3\) harmonic-gradient tail gives a uniformly finite
  \(L^3\) profile and is excluded as a blow-up profile by ESS.
- A nonzero \(\alpha=1\) vortical log-periodic tail has infinite \(L^3\)
  norm at every similarity phase and is not excluded by ESS.
- The critical branch is therefore the only one of these classified
  alternatives compatible with the endpoint obstruction.

For an \(\alpha=1\) candidate, numerical diagnostics should:
1. Reparameterize the tail by \(\xi=\log r-s/2\).
2. Check whether \(rW(s,r\theta)\) collapses to a periodic function of
   \((\xi,\theta)\).
3. Find a positive-area angular patch and a nontrivial \(\xi\)-interval
   on which the leading coefficient is bounded away from zero.
4. Measure the L3 contribution from successive geometric shells. Under
   (3), each repeated shell contributes a positive amount bounded below.

A finite-energy localization requires an additional transfer argument.
If the global profile is only an inner asymptotic model, equation (1)
does not hold with that profile on all of \(\mathbb R^3\). One must prove
that the actual localized solution tracks the profile on a growing
family of annuli before transferring the shell lower bound to its
physical \(L^3\) norm. Likewise, a fast-decaying inner profile alone does
not control the outer matching region.

## 5. Assumptions and limitations

The ESS step applies to a suitable unforced solution in the relevant
energy class. The exact norm identity (1) applies to a globally defined
similarity representation. The fast-tail exclusion additionally needs
uniform control of the compact spatial region over one DSS period.
The critical-tail divergence needs a uniform \(o(r^{-1})\) remainder and
a continuous, nonzero periodic leading coefficient.

This result does not establish that the Alpöge–Buckmaster construction
has the asymptotic expansion (3), nor does it validate its certificate.
It supplies a falsifiable compatibility test once the profile data are
available. It also does not rule out localized or non-DSS blow-up
constructions.

## 6. Reference

Escauriaza, L., Seregin, G. A., and Šverák, V. (2003),
“L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,”
Russian Mathematical Surveys 58(2), 211–250.
