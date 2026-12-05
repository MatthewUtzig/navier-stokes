# An exact L1 sufficient condition for bounded renormalized critical-tail energy

**Date:** 2026-12-05
**Status:** conditional asymptotic lemma; no Navier–Stokes profile existence or blow-up claim.

## Setup

Let the far-field expansion be
\[
W(r,\theta)=r^{-1}A(\theta)+r^{-2}B(\theta)+q(r,\theta),
\]
for \(r\ge r_0>1\), with bounded angular fields. Let \(\chi\) be a fixed smooth radial cutoff equal to one on \([0,1]\), supported in \([0,2]\), and define
\[
K(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
        =(\rho\chi(\rho)^2)'.
\]
The localized similarity-drift energy is the radial integral of \(K(r/R)|W|^2\).

The leading \(r^{-2}|A|^2\) term cancels exactly under the \(K\)-integration. The two-term cross term \(2r^{-3}A\cdot B\) contributes \(2a\log R+O(1)\), where \(a=\int_{S^2}A\cdot B\,d\theta\).

## Exact residual density

Define the angularly integrated renormalized density
\[
G(r)=r^2\int_{S^2}
\left(
|W(r,\theta)|^2-r^{-2}|A(\theta)|^2
-2r^{-3}A(\theta)\cdot B(\theta)
\right)d\theta.
\]
Then the renormalized cutoff integral, after subtracting its explicit logarithmic term, is a fixed-core constant plus
\[
\int_{r_0}^{2R}K(r/R)G(r)\,dr
\]
and a transition correction to the logarithmic cross term that is uniformly bounded for fixed \(\chi\). In particular, if
\[
\boxed{\int_{r_0}^{\infty}|G(r)|\,dr<\infty,}
\]
then dominated convergence gives a finite limit for the renormalized cutoff contribution; hence the remainder after subtracting \(2a\log R\) is \(O(1)\) (indeed it converges, up to the fixed normalization/core term).

This is a direct condition on the full angularly averaged energy density. It is more precise than a pointwise little-o expansion and avoids claiming that pointwise asymptotics automatically imply bounded renormalized energy.

## Why the little-o hypothesis alone is insufficient

Take
\[
q(r,\theta)=\frac{r^{-2}}{\log r}C(\theta),\qquad
c=\int_{S^2}A\cdot C\,d\theta\ne0.
\]
Then \(q=o(r^{-2})\), but the leading cross contribution to \(G\) is
\[
\frac{2c}{r\log r},
\]
which is not absolutely integrable. Its primitive is
\[
2c\int_{r_0}^{R}\frac{dr}{r\log r}
=2c(\log\log R-\log\log r_0).
\]
Thus the renormalized remainder can grow like \(2c\log\log R\), despite the two-term little-o expansion. This is an asymptotic counterexample only; \(A,B,C\) are not asserted to satisfy the profile PDE or incompressibility.

## A useful sufficient pointwise condition

If, in addition to bounded angular coefficients,
\[
|q(r,\theta)|\le C r^{-2-\varepsilon}
\quad (\varepsilon>0)
\]
uniformly in angle, then the leading cross contribution obeys
\[
r^2\left|2r^{-1}A\cdot q\right|
\le C' r^{-1-\varepsilon},
\]
which is integrable at infinity. The remaining terms \(r^2|r^{-2}B+q|^2\) are also integrable. Hence \(G\in L^1([r_0,\infty))\).

The L1 condition on \(G\) is the cleaner theorem hypothesis; the pointwise rate is only one convenient sufficient condition.

## Consequence for the blow-up profile audit

For any candidate self-similar profile, do not infer finite renormalized energy from \(q=o(r^{-2})\). Prove either the displayed L1 condition on the angularly averaged density or a quantitative remainder estimate that implies it. Then check pressure flux, convection, and diffusion terms independently before passing to \(R\to\infty\).

**Scope:** This lemma sharpens the tail-integrability gate in the profile audit. It does not establish a profile, a singularity, or a contradiction to the claimed construction.
