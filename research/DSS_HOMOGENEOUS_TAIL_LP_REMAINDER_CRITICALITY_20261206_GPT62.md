# Two-sided critical-exponent classification for log-periodic homogeneous tails

**Date:** 2026-12-06 UTC  
**Status:** rigorous conditional shell theorem. Gives a full exterior integrability dichotomy for finite p under a relative shellwise-small remainder. This is not a Navier–Stokes profile-existence or blow-up theorem.

## Theorem

Let L>0, sigma in R, 1 <= p < infinity, and let G be measurable and L-periodic on R x S^2, with
\[
0<B_p:=\int_0^L\int_{S^2}e^{(3-p)s}|G(s-\sigma,\omega)|^p\,d\omega\,ds<\infty.
\]
For r>=1 define
\[
a(r\omega)=r^{-1}G(\log r-\sigma,\omega),\qquad W=a+E.
\]
Let S_k={e^{kL}<=|x|<e^{(k+1)L}} for integers k>=0. Suppose E is in L^p(S_k) for every k and
\[
\frac{\|E\|_{L^p(S_k)}}{\|a\|_{L^p(S_k)}}\longrightarrow0.
\]
Then for every fixed 0<theta<1 and all sufficiently large k,
\[
(1-\theta)^p B_p e^{(3-p)kL}
\le \int_{S_k}|W|^p\,dx
\le (1+\theta)^p B_p e^{(3-p)kL}.
\]

Consequently:
- If 1<=p<3, the shell masses grow at least geometrically, so W is not in exterior L^p.
- If p=3, every sufficiently large shell contributes a fixed positive amount, so W is not in exterior L^3.
- If p>3, the upper bound is summable geometrically. Thus W is in L^p outside a sufficiently large ball. With local L^p integrability on the remaining finite annulus, W is exterior L^p.

Thus p=3 is the sharp integrability threshold for a nonzero r^-1 log-periodic leading tail under a relative shellwise-small remainder hypothesis. The theorem gives a two-sided shell comparison, not merely a lower-bound obstruction.

## Proof

Write eta=log r=kL+s on S_k, with 0<=s<L. Polar coordinates give
\[
\begin{aligned}
\|a\|_{L^p(S_k)}^p
&=\int_{e^{kL}}^{e^{(k+1)L}}r^{2-p}
\int_{S^2}|G(\log r-\sigma,\omega)|^p\,d\omega\,dr\\
&=e^{(3-p)kL}\int_0^L e^{(3-p)s}
\int_{S^2}|G(kL+s-\sigma,\omega)|^p\,d\omega\,ds\\
&=e^{(3-p)kL}B_p,
\end{aligned}
\]
where periodicity removes kL. By relative remainder convergence, for every theta in (0,1), eventually
\[
\|E\|_{L^p(S_k)}\le\theta\|a\|_{L^p(S_k)}.
\]
The reverse and ordinary triangle inequalities give
\[
(1-\theta)\|a\|_{L^p(S_k)}
\le\|W\|_{L^p(S_k)}
\le(1+\theta)\|a\|_{L^p(S_k)}.
\]
Raise to p and substitute the exact shell identity. For p<3 the lower bound grows; for p=3 it is a positive constant on infinitely many disjoint shells. For p>3, the upper bound is a constant multiple of e^{-(p-3)kL}, whose sum over k converges. This proves the stated exterior L^p dichotomy.

## Interpretation and limits

The result isolates the criticality of velocity scaling u~r^-1 without invoking any PDE estimate. It extends the p=3 obstruction to every finite exponent and also proves supercritical tail integrability under the same relative-error hypothesis.

It does not show that an actual DSS Navier–Stokes profile has such a remainder, nor that any candidate blow-up profile satisfies the hypotheses. In particular, this is not a proof of profile existence, finite-energy matching, or blow-up.

The p>3 conclusion uses the upper triangle inequality as well as the lower reverse-Minkowski inequality. Omitting that upper bound leaves the integrability classification incomplete.
