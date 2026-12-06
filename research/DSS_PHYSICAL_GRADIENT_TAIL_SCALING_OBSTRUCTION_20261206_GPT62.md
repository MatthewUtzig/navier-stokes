# DSS physical-gradient tail: scaling obstruction audit

**Date:** 2026-12-06 UTC
**Status:** exact coordinate-scaling correction; conditional profile estimate only; not a blow-up theorem.

## 1. Similarity convention

Let \(\tau=T-t=e^{-s}\), \(y=x/\sqrt{\tau}=e^{s/2}x\), and
\[
u(x,t)=\tau^{-1/2}U(s,y)=e^{s/2}U(s,e^{s/2}x).
\]
Then
\[
\nabla_xu=\tau^{-1}\nabla_yU.
\]
Writing \(r=|y|\) and \(\rho=\log r-s/2\), the similarity variable is exactly
\[
\rho=\log|x|.
\]
This identity is decisive when translating a log-periodic far-field tail into physical coordinates.

## 2. What a DSS tail actually controls

Suppose a profile estimate holds on shells
\[
\rho=\log r-s/2\in I+k\lambda,
\qquad k\ge K,
\]
where \(I=[a,b]\) has fixed width. Since \(\rho=\log|x|\), these are the fixed physical annuli
\[
|x|\in[e^{a+k\lambda},e^{b+k\lambda}],
\]
independent of \(t\).

If on these shells
\[
|\nabla_yU(s,y)|\ge c|y|^{-2},
\]
then
\[
|\nabla_xu(x,t)|
\ge \tau^{-1}c|y|^{-2}
= c|x|^{-2}.
\]
This is a valid pointwise physical lower bound, but it lives on fixed physical annuli, not on an annulus whose inner radius shrinks like \(\sqrt\tau\).

The squared gradient contribution of one physical shell is bounded below by
\[
c^2|\Gamma|\int_{e^{a+k\lambda}}^{e^{b+k\lambda}}r^{-2}\,dr
=c^2|\Gamma|e^{-k\lambda}(e^{-a}-e^{-b}).
\]
The sum over \(k\ge K\) is a convergent geometric series. Thus this far-field tail alone gives a finite, time-independent lower bound for the physical \(L^2\) gradient norm. It does **not** imply \(\|\nabla u(t)\|_2\to\infty\).

For the velocity tail \(|U|\gtrsim |y|^{-1}\), the same coordinate conversion gives \(|u(x,t)|\gtrsim |x|^{-1}\) on those fixed annuli. Its kinetic-energy contribution per shell is constant, so summing infinitely many shells is incompatible with finite physical energy unless the tail is truncated or otherwise modified. This is a separate localization issue.

## 3. The invalid inference to avoid

A bound of the form
\[
\|\nabla u(t)\|_2^2\gtrsim
\int_{R_0\sqrt\tau}^{R_1}r^{-2}\,dr
\asymp \tau^{-1/2}
\]
requires the pointwise estimate \(|\nabla_xu|\gtrsim |x|^{-2}\) throughout the entire shrinking-to-fixed physical annulus
\[
R_0\sqrt\tau\le |x|\le R_1.
\]
A DSS lower bound only on \(\log|x|\in I+k\lambda\), \(k\ge K\), does not cover the missing inner region \(|x|<e^{a+K\lambda}\). The two hypotheses must not be conflated.

In particular, a nonzero leading coefficient or a nonzero derivative tensor on the far-field log shells does not establish the required inner-annulus estimate.

## 4. Correct sufficient condition for an H1 blow-up bridge

A valid route would need a separate physical-space tracking theorem proving that, for a sequence \(t_n\uparrow T\), there are constants \(b,R_0,R_1>0\) and a fixed angular patch \(\Gamma\) such that
\[
|\nabla_xu(x,t_n)|\ge b|x|^{-2}
\]
for all
\[
R_0\sqrt{T-t_n}\le |x|\le R_1,
\qquad x/|x|\in\Gamma.
\]
Then direct integration yields
\[
\|\nabla u(t_n)\|_2^2
\ge b^2|\Gamma|
\left(\frac{1}{R_0\sqrt{T-t_n}}-\frac1{R_1}\right),
\]
which diverges as \(t_n\uparrow T\), ruling out smooth continuation through \(T\).

This sufficient condition is much stronger than a DSS far-field tail estimate. It must be proved from the actual unforced physical solution, including pressure and localization errors.

## 5. Consequence for the research program

1. Retain the weak-\(L^3\)/strong-\(L^3\) tail classification as a profile-space statement.
2. Retain the physical similarity identities, but do not claim that the far-field DSS shell estimate forces physical \(H^1\) blow-up.
3. Add an explicit inner-annulus coverage obligation to every profile-to-data bridge.
4. Require a physical tracking estimate uniform down to similarity radii \(r\) of order one, or an equivalent direct physical-space estimate.
5. Keep the unforced blow-up conclusion unproved until this missing bridge is established.

## 6. Reproducibility

The accompanying standard-library checker verifies the coordinate identity \(\log|y|-s/2=\log|x|\), the fixed physical shell endpoints, and convergence of the gradient-shell geometric series for several periods and shell widths. It is a scaling checker, not a PDE solver or proof of profile existence.
