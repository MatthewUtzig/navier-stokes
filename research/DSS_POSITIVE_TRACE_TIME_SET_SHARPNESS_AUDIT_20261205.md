# DSS positive-trace time-set bound: sharpness and summability audit

**Date:** 2026-12-05  
**Status:** conditional measure-theoretic lemma; no profile-existence or blowup claim.

## Hypotheses

Let h_R:[0,P]->[0,infinity) be measurable and suppose, for all sufficiently large R,
```
integral_0^P h_R(s) ds >= c_1 log R,
0 <= h_R(s) <= H_R := C_6 R^(3/2).
```
In the DSS application, h_R(s)=integral_{B_R}|W(s,y)|^3 dy and the cap follows from a uniform L^6 slice bound.

## Threshold family

For 0<theta<1, put
```
a_R(theta) = theta (c_1/P) log R,
E_R(theta) = {s : h_R(s)>a_R(theta)}.
```
Splitting the phase integral over E_R and its complement gives
```
c_1 log R <= a_R(theta) P + H_R |E_R(theta)|.
```
Therefore
```
|E_R(theta)| >= (1-theta) (c_1/C_6) (log R) R^(-3/2).
```
Since the local L3 amplitude cubed is h_R, the corresponding guaranteed threshold-times-measure product is
```
a_R(theta)|E_R(theta)| >=
(c_1^2/(P C_6)) theta(1-theta) (log R)^2 R^(-3/2).
```
The unique maximizer of theta(1-theta) on (0,1) is theta=1/2. This optimizes this particular product objective only; it does not optimize every possible downstream criterion.

## Sharpness with only scalar information

The order R^(-3/2) log R cannot be improved from the two scalar hypotheses alone. Indeed, the measurable extremizer
```
h_R(s) = H_R 1_E(s),  |E| = c_1 log R/H_R
```
saturates the integral constraint. For any fixed threshold fraction below the mean, its superlevel set has exactly this order. This is a sharpness statement in the measurable-function class, not a claim that this extremizer is realized by a Navier-Stokes profile.

Thus any stronger phase-measure exponent must use additional structure: for example a quantitative phase-time modulus, a profile evolution identity, or a profile-specific non-concentration estimate.

## Physical-time annuli and summability

Under the usual backward DSS reconstruction, suppose the phase set transfers to
```
I_R = [T-A^2 R^(-2), T-A^2 exp(-2P) R^(-2)]
```
and yields |F_R| >= c_A (log R) R^(-7/2), with integral_{B_A}|u(t,x)|^3 dx >= c log R on F_R.

Choose R_k=R_0 exp(2Pk). The intervals I_{R_k} are disjoint up to endpoints: the ratio of successive R_k^2 is exp(4P), larger than the annulus width factor exp(2P). Consequently
```
integral_{I_{R_k}} integral_{B_A}|u|^3 dx dt
  >= c_A (log R_k)^2 R_k^(-7/2).
```
These lower bounds are summable in k. Hence this distributional-in-time estimate, even on disjoint terminal annuli, does not contradict local spacetime L3 integrability. It does establish positive-measure sets of large local L3 mass in each sufficiently small terminal annulus.

## Verification and status

- Threshold estimate: direct from splitting the integral and applying the cap.
- Optimal theta for this objective: elementary strict concavity of theta(1-theta).
- Scalar sharpness: explicit extremizing measurable function.
- Disjointness: exact geometric ratio calculation.
- No PDE profile, numerical certificate, Lean proof, or blowup theorem is established.

**Next decisive step:** derive a genuinely PDE-based phase-time control or a profile-specific lower bound that improves on the scalar L6 cap, then check whether the resulting physical-time lower bounds are non-summable or contradict a valid local energy/ESS hypothesis.
