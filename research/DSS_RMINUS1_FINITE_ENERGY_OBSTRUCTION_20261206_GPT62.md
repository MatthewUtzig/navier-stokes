# Finite-energy obstruction for a nonzero discretely self-similar r^-1 tail

**Date:** 2026-12-06
**Status: rigorous conditional asymptotic lemma; not a Navier–Stokes profile construction or blow-up theorem.

## 1. Hypothesis

Let a vector field on an exterior region in R^3 have, for a fixed similarity phase, a nonzero leading tail of critical velocity size. Assume there are constants a>0, m>0, lambda>0 and a measurable angular patch Gamma subset S^2 with surface measure m such that for all sufficiently large integers k,

|W(r theta)| >= a/r

for theta in Gamma and r in the disjoint logarithmic shells

I_k = (R exp(k lambda), R exp(k lambda + d)),

where d>0 is fixed. This lower bound follows, for example, from a uniformly nonzero log-periodic leading coefficient on a fixed angular patch and a uniform o(r^-1) remainder.

## 2. Exact shell energy lower bound

Spherical coordinates give

integral_{I_k x Gamma} |W(x)|^2 dx
 >= a^2 m integral_{R exp(k lambda)}^{R exp(k lambda+d)} dr
 = a^2 m R exp(k lambda) (exp(d)-1).

The lower bound grows geometrically in k. In particular, summing over the disjoint shells yields

integral_{|x|>R0} |W(x)|^2 dx = infinity.

Thus a profile with a persistent nonzero r^-1 tail on a fixed angular patch cannot itself be a finite-energy velocity field on R^3.

## 3. Relation to the critical L^3 endpoint

On each shell,

integral_{I_k x Gamma} |W|^3 dx
 >= a^3 m integral_{I_k} dr/r
 = a^3 m d.

Hence the same tail is also excluded from strong L^3. If in addition |W(x)| <= C/|x| globally outside a compact core, then its exterior distribution function has the weak-L^3 bound

sup_{eta>0} eta^3 |{|W|>eta}| <= (4 pi/3) C^3.

The tail can therefore be weak-L^3 while failing both finite kinetic energy and strong L^3. The energy obstruction is stronger for attempts to identify the entire infinite-domain DSS profile with finite-energy physical data.

## 4. What this does and does not rule out

This lemma rules out a direct finite-energy realization of a persistent, nonzero r^-1 tail extending to spatial infinity. It does **not** rule out:

1. a profile used only as an inner asymptotic model;
2. a time-dependent outer cutoff whose radius grows as the singular time is approached;
3. a matched inner/outer construction in which the tail is truncated and the cutoff errors are controlled;
4. a different profile with faster spatial decay or angular concentration that invalidates the fixed-patch lower bound.

For a localized construction, the decisive missing estimate is a quantitative matching theorem: the cutoff must preserve incompressibility and control the induced momentum residual, pressure correction, viscous commutator, and energy flux uniformly on the shrinking-time interval. A cutoff alone is not a solution of the unforced equations.

## 5. Research consequence

Any candidate unforced DSS blow-up proof using an r^-1 far-field profile must explicitly state whether the profile is:

- a global finite-energy velocity (impossible under this lemma's hypotheses), or
- an inner profile requiring a separate finite-energy matching argument.

This is a necessary admissibility check, not evidence of blow-up.

**Classification:** CONDITIONAL_THEOREM (infinite energy and failure of strong L^3 under the stated nonzero-tail hypothesis); OPEN_PROOF_OBLIGATION (construct or exclude a finite-energy localized matching).
