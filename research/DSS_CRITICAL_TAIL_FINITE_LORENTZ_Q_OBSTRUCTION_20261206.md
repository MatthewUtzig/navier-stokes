# Critical DSS tail: exclusion from every finite Lorentz L^{3,q}

**Date:** 2026-12-06  
**Status:** conditional theorem from uniform shell lower bounds; not a profile construction or blow-up theorem.

## Statement

Let E_k be pairwise disjoint measurable subsets of R^3 and suppose, for all k >= k0,

- |E_k| = V_0 Q^k with Q > 1;
- |W(x)| >= A Q^{-k/3} for almost every x in E_k,

where A,V_0 are positive constants. Then the decreasing rearrangement W^* satisfies a scale-invariant positive lower bound on each interval [V_0 Q^{k-1}, V_0 Q^k]:

    t^(1/3) W^*(t) >= A Q^(-1/3).

Consequently W is not in L^{3,q}(R^3) for any finite q > 0 (including the quasi-Banach Lorentz range 0 < q < 1), because

    integral_0^infinity [t^(1/3) W^*(t)]^q dt/t

has a positive lower bound on infinitely many disjoint logarithmic intervals, each of log-width log Q. The same hypotheses imply W is not in strong L^3 (the q=3 case). They are consistent with weak L^3 if a separate global upper bound |W(x)| <= C/|x| holds outside a bounded core.

## Application to a log-periodic critical tail

Suppose |W(r theta)| >= a/r on recurring log-radius shells
log r in [k lambda + xi_-, k lambda + xi_+]
and theta in an angular patch Gamma of positive area m. Put Q=exp(3 lambda). The shell volume is

    V_k = (m/3) [exp(3 xi_+) - exp(3 xi_-)] Q^k.

On that shell, |W| >= a exp(-xi_+) exp(-k lambda)
= A Q^(-k/3), with A=a exp(-xi_+). Thus the abstract result applies.

This strengthens the usual strong-L3 shell divergence: it excludes every finite Lorentz refinement L^{3,q}, not merely L^{3,3}. In particular it does not contradict the ESS endpoint criterion, which is a strong-L3 criterion; it makes explicit that a nonzero recurring critical tail is outside all finite-q Lorentz spaces at exponent 3.

## Proof

For any t < |E_k|, the distribution function has at least |E_k| points above A Q^{-k/3}; hence W^*(t) >= A Q^{-k/3} (up to the immaterial convention at equality). For t in [V_0 Q^{k-1}, V_0 Q^k], use |E_k|=V_0 Q^k and obtain

    t^(1/3) W^*(t)
      >= (V_0 Q^{k-1})^(1/3) A Q^(-k/3)
      = A V_0^(1/3) Q^(-1/3).

The intervals [V_0 Q^{k-1},V_0 Q^k] are pairwise disjoint and each contributes at least

    [A V_0^(1/3) Q^(-1/3)]^q log Q

to the Lorentz integral. Summing over infinitely many k diverges.

## Proof obligations for Navier–Stokes use

1. Establish the uniform lower bound on an angular patch and recurring shells from the actual candidate profile or certificate.
2. Establish that the shell lower bound is uniform in similarity phase if phase-uniform conclusions are claimed.
3. Establish that the candidate's spatial domain and measure match the rearrangement argument.
4. Prove any physical-solution localization/tracking estimate separately; a profile tail classification alone is not a blow-up theorem.
5. Do not infer finite-time blow-up from failure of L^{3,q} membership alone.

## Exact-rational regression

The companion checker verifies the geometric-shell rearrangement lower bound and the scale-invariant Lorentz contribution for rational Q>1 and integer q=1,2,3,4,8. The proof itself applies to every real q>0: a fixed positive lower bound raised to any positive power remains positive, so infinitely many disjoint logarithmic intervals force divergence. The extension to 0<q<1 is the usual quasi-Banach Lorentz range and requires no additional estimate.
