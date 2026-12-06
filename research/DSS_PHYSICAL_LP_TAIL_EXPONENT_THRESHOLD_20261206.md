# Physical Lp threshold for a general DSS power tail

**Date:** 2026-12-06  
**Status:** exact conditional similarity-scaling lemma; not a profile construction or blow-up theorem.

## Setup and statement

Let tau=T-t, y=x/sqrt(tau), and
u(x,t)=tau^(-1/2) U(y,s).
Fix an angular patch Gamma subset S^2 of area m>0 and constants a,R0,R1>0. Assume
|U(y,s)| >= a |y|^(-alpha)
on R0 <= |y| <= R1/sqrt(tau), with y/|y| in Gamma, uniformly for sufficiently late times.

The similarity transform gives
|u(x,t)| >= a tau^((alpha-1)/2) |x|^(-alpha)
on R0 sqrt(tau) <= |x| <= R1 and x/|x| in Gamma. Hence, for every finite p>=1,
||u(t)||_p^p >= a^p m tau^(p(alpha-1)/2) I_(p,alpha)(tau),
where
I_(p,alpha)(tau)= integral_(R0 sqrt(tau))^R1 r^(2-p alpha) dr.

The exact integral is
I = [R1^(3-p alpha) - (R0 sqrt(tau))^(3-p alpha)]/(3-p alpha)
when p alpha != 3, and I=log(R1/(R0 sqrt(tau))) when p alpha=3.

## Critical L3 classification

For p=3, the profile tail exponent alpha has three distinct regimes:

1. **alpha<1:** the outer endpoint dominates and
   ||u(t)||_3^3 is bounded below by a positive constant times tau^(-3(1-alpha)/2). Thus ||u(t)||_3 grows at least as tau^(-(1-alpha)/2).
2. **alpha=1:** the exact critical case gives
   ||u(t)||_3^3 >= a^3 m log(R1/(R0 sqrt(tau))), hence ||u(t)||_3 grows at least like (log(1/tau))^(1/3).
3. **alpha>1:** the prefactor cancels the inner-endpoint power, and the lower bound tends to the finite positive constant
   a^3 m R0^(3-3 alpha)/(3 alpha-3).
   This lower bound alone does not force L3 divergence.

Thus alpha=1 is the exact borderline between power-law and logarithmic critical-L3 growth in this matched-annulus model. Faster profile decay alpha>1 does not produce an L3 blow-up lower bound from this argument.

## Proof

Set r=sqrt(tau)|y|. Then
tau^(-1/2) a |y|^(-alpha)
= a tau^((alpha-1)/2) r^(-alpha).
Cubing or taking the p-th power and integrating in spherical coordinates gives the stated expression. For p=3, substitute beta=3(1-alpha):
- if beta>0, I tends to R1^beta/beta and the prefactor is tau^(-beta/2);
- if beta=0, I is logarithmic and the prefactor is one;
- if beta<0, I is asymptotic to (R0 sqrt(tau))^beta/(-beta), which cancels tau^(-beta/2) exactly.

## Interpretation and limits

This classifies the consequence of a hypothesized profile tail after physical-space matching. It does not prove that any exponent alpha occurs in an admissible unforced Navier–Stokes profile. Nor does an L3 lower bound by itself establish a singularity: the missing steps remain profile existence, pressure compatibility, divergence-free finite-energy matching, and physical-solution tracking.

The alpha=1 case is particularly relevant because L3 is scale-critical for three-dimensional Navier–Stokes and the Escauriaza–Seregin–Šverák endpoint criterion rules out finite-time singularity under a finite uniform L-infinity_t L3_x bound.

## Classification

- RIGOROUS_LEMMA: exact general-p physical annular norm lower bound.
- CONDITIONAL_REGULARITY_OBSTRUCTION: critical-L3 consequences for alpha<=1.
- OPEN: construction and tracking of a profile with any specified tail.
- NOT_A_BLOWUP_RESULT.

## Reproducibility

Run python3 research/check_dss_physical_lp_tail_exponent_threshold_20261206.py.
