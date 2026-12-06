# General power-law tail obstruction for finite-energy DSS profiles

**Date:** 2026-12-06  
**Classification:** rigorous conditional shell-integral lemma; not a Navier–Stokes blow-up construction.

## 1. Hypothesis

Fix p>0, alpha>0, a>0, R>0, lambda>0, d>0, and a measurable angular patch Gamma subset S^2 with surface measure m>0. Suppose a measurable vector field W on the exterior region satisfies

\[
|W(r\theta)|\ge a r^{-\alpha}
\]

for every sufficiently large logarithmic shell

\[
I_k=(R e^{k\lambda},R e^{k\lambda+d})
\]

and almost every theta in Gamma.

This is a fixed-angular-patch lower bound. It excludes angular concentration into shrinking patches; no conclusion below applies if that hypothesis fails.

## 2. Exact L^p shell mass

Set beta=3-p alpha. Spherical coordinates give

\[
\int_{I_k\times\Gamma}|W(x)|^p\,dx
\ge a^p m\int_{R e^{k\lambda}}^{R e^{k\lambda+d}}
r^{2-p\alpha}\,dr.
\]

If beta is nonzero, the right side is exactly

\[
\boxed{
a^p m R^\beta e^{k\lambda\beta}
\frac{e^{d\beta}-1}{\beta}.
}
\]

If beta=0, it is exactly

\[
\boxed{a^p m d.}
\]

The multiplicative ratio between successive shell lower bounds is e^(lambda beta).

## 3. Sharp integrability threshold under this hypothesis

- If p alpha < 3, then beta>0 and the shell lower bounds grow geometrically. The L^p integral diverges.
- If p alpha = 3, then beta=0 and every disjoint logarithmic shell carries the same strictly positive lower bound. The L^p integral diverges logarithmically.
- If p alpha > 3, then beta<0 and these lower bounds form a convergent geometric series. This lower-bound argument alone gives no obstruction to L^p integrability.

Therefore a necessary condition for W to belong to L^p at infinity under the fixed-patch lower-tail hypothesis is

\[
\boxed{p\alpha>3.}
\]

In particular:
- finite kinetic energy (p=2) requires alpha>3/2;
- strong L^3 requires alpha>1;
- for a critical velocity tail alpha=1, the L^2 shell mass grows geometrically and the L^3 shell mass is constant.

This recovers the r^-1 obstruction as the p=2, alpha=1 special case and identifies the full power-law threshold.

## 4. Scope and application to backward DSS profiles

For a backward discretely self-similar profile, a log-periodic leading coefficient that is uniformly nonzero on one fixed angular patch, together with a uniform lower-order remainder, can imply the shell hypothesis. That implication must be checked for the actual profile and its angular/phase dependence; it is not automatic from a pointwise upper decay estimate.

A profile with alpha<=3/2 and such a persistent fixed-patch lower tail cannot itself be a finite-energy velocity on R^3. It may still serve as an inner asymptotic model if a separate finite-energy localization and matching theorem controls incompressibility, pressure, viscous commutators, momentum residual and energy flux.

The lemma does not rule out angular concentration, time-dependent outer cutoffs, faster tails, or matched inner/outer constructions.

**Classification:** CONDITIONAL_THEOREM (non-integrability for p alpha<=3 under the stated lower-tail hypothesis); OPEN_PROOF_OBLIGATION (establish or avoid the fixed-patch lower-tail hypothesis for a candidate profile and prove any required localization).
