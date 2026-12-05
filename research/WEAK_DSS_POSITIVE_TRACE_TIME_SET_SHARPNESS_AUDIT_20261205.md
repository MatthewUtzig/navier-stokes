# Weak-DSS positive-trace time-set bound: sharpness and non-contradiction audit

**Date:** 2026-12-05  
**Status:** conditional measure-theoretic lemma; no profile existence claim.

## Conditional hypotheses

Let a weak discretely self-similar profile (W(s,y)), with period (P>0), satisfy a positive annular trace estimate implying
[
\int_0^P h_R(s)\,ds\ge c_1\log R,
\qquad h_R(s)=\int_{B_R}|W(s,y)|^3\,dy,
\]
for all sufficiently large (R), where (c_1>0). Assume also
[
\|W(s)\|_{L^6(\mathbb R^3)}\le M_6
\quad\text{for a.e. }s.
]
Hölder gives (0\le h_R(s)\le C_6R^{3/2}), with (C_6=|B_1|^{1/2}M_6^3).

## 1. Threshold-versus-measure tradeoff

For (0<\theta<1), define
[
\alpha_R(\theta)=\theta\frac{c_1}{P}\log R,
\qquad E_R(\theta)=\{s\in[0,P]:h_R(s)>\alpha_R(\theta)\}.
]
Splitting the phase integral gives
[
c_1\log R\le \alpha_R(\theta)P+C_6R^{3/2}|E_R(\theta)|,
]
hence
[
\boxed{|E_R(\theta)|\ge
(1-\theta)\frac{c_1}{C_6}\frac{\log R}{R^{3/2}}.}
]
The guaranteed product satisfies
[
\alpha_R(\theta)|E_R(\theta)|
\ge \frac{c_1^2}{PC_6}\theta(1-\theta)
\frac{(\log R)^2}{R^{3/2}}.
]
For this objective only, the unique maximizing fraction is (\theta=1/2).

## 2. Sharpness of the scalar information

If the only information about (h_R) is (0\le h_R\le H_R=C_6R^{3/2}) and its phase-integral lower bound, the order (R^{-3/2}\log R) cannot be improved in general. The measurable extremizer (h_R=H_R\mathbf1_E), with (|E|=c_1\log R/H_R), saturates the integral constraint. This is sharpness in the scalar measurable-function class only; it does not assert realizability by a Navier--Stokes profile.

A stronger phase-measure exponent needs additional PDE information, such as phase regularity with explicit (R)-dependence, an evolution inequality for localized (L^3) mass, or a profile-specific non-concentration estimate.

## 3. Physical-time transfer

Fix (A>0) and set
[
n_R=\left\lceil\frac{2}{P}\log\frac{R\sqrt T}{A}\right\rceil,
\qquad t_R(s)=T-Te^{-(s+n_RP)}.
]
For sufficiently large (R), (n_R\ge0), and for (s\in[0,P]),
[
\frac{A}{\sqrt{T-t_R(s)}}\ge R,
\qquad
t_R'(s)\ge\frac{A^2e^{-2P}}{R^2}.
]
Exact DSS periodicity and critical (L^3) scaling transfer the half-threshold set to (F_R=t_R(E_R(1/2))):
[
\int_{B_A}|u(t_R(s),x)|^3\,dx
\ge\frac{c_1}{2P}\log R,
\qquad
\boxed{|F_R|\ge
\frac{c_1A^2e^{-2P}}{2C_6}
\frac{\log R}{R^{7/2}}.}
]
The image lies in
[
T-\frac{A^2}{R^2}\le t\le
T-\frac{A^2e^{-2P}}{R^2}.
]

## 4. Disjoint annuli do not yield a contradiction

Take (R_k=R_0e^{2Pk}). The terminal intervals are pairwise disjoint up to endpoints: the ratio of successive squared radii is (e^{4P}), greater than the annulus width factor (e^{2P}). The lower bounds imply
[
\int_{I_{R_k}}\int_{B_A}|u|^3\,dxdt
\gtrsim_A\frac{(\log R_k)^2}{R_k^{7/2}}.
]
These lower bounds are summable, being of order (k^2e^{-7Pk}). Thus even disjoint terminal annuli do **not** yield a contradiction with local spacetime (L^3) integrability. They do give unbounded local (L^3) mass on positive-measure sets in every sufficiently small terminal annulus, conditional on the profile and positive-trace hypotheses.

## 5. Verification boundary

The threshold estimate, half-threshold optimum, scalar sharpness example, physical-time Jacobian, annulus separation and summability follow from the displayed hypotheses.

**Not established:** existence of a weak DSS profile, the numerical certificate, an unconditional smooth-data blowup theorem, or a contradiction with local spacetime (L^3) integrability. No Navier--Stokes profile is constructed here.

This is a limitation theorem for the positive-trace route: further progress requires a PDE-specific phase-distribution estimate, not another optimization using only the same scalar integral and (L^6) cap.
