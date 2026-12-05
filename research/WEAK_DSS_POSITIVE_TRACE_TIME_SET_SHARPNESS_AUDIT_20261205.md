# Weak-DSS positive-trace time-set bound: sharpness and non-contradiction audit

**Date:** 2026-12-05  
**Status:** conditional measure-theoretic lemma; no profile existence claim.

## Conditional hypotheses

Let a weak discretely self-similar profile (W(s,y)), with period (P>0), satisfy a positive annular trace estimate which implies, for all sufficiently large (R),
[
\int_0^P h_R(s)\,ds\ge c_1\log R,
\qquad h_R(s)=\int_{B_R}|W(s,y)|^3\,dy,
\]
where (c_1>0). Assume also the uniform slice bound
[
\|W(s)\|_{L^6(\mathbb R^3)}\le M_6
\quad\text{for a.e. }s.
]
Then Hölder gives
[
0\le h_R(s)\le C_6R^{3/2},
\qquad C_6=|B_1|^{1/2}M_6^3.
]

## 1. Full threshold tradeoff

For (0<\theta<1), define
[
\alpha_R(\theta)=\theta\frac{c_1}{P}\log R,
\qquad E_R(\theta)=\{s\in[0,P]:h_R(s)>\alpha_R(\theta)\}.
]
Splitting the phase integral over (E_R) and its complement,
[
c_1\log R
\le \alpha_R(\theta)P+C_6R^{3/2}|E_R(\theta)|.
]
Consequently,
[
\boxed{|E_R(\theta)|\ge
(1-\theta)\frac{c_1}{C_6}\frac{\log R}{R^{3/2}}.}
]
The guaranteed product of threshold and phase measure satisfies
[
\alpha_R(\theta)|E_R(\theta)|
\ge \frac{c_1^2}{PC_6}\theta(1-\theta)
\frac{(\log R)^2}{R^{3/2}}.
]
For this particular objective, the unique maximizing threshold fraction is (\theta=1/2). This optimization does not assert optimality for other objectives.

## 2. Sharpness of the scalar information

If the only information about (h_R) is (0\le h_R\le H_R), (H_R=C_6R^{3/2}), and its phase-integral lower bound, then the order (R^{-3/2}\log R) cannot be improved in general. The measurable extremizer
[
h_R(s)=H_R\mathbf 1_E(s),
\qquad |E|=c_1\log R/H_R,
]
saturates the integral constraint. This is sharpness in the scalar measurable-function class only. It does not show that such an extremizer is realizable by a Navier--Stokes profile.

Any stronger phase-measure exponent must use additional information: for example phase regularity with explicit (R)-dependence, an evolution inequality for localized (L^3) mass, or a profile-specific non-concentration estimate.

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
t_R'(s)=Te^{-(s+n_RP)}\ge\frac{A^2e^{-2P}}{R^2}.
]
Exact DSS periodicity and critical (L^3) scaling therefore transfer the phase-set estimate to (F_R=t_R(E_R(1/2))):
[
\int_{B_A}|u(t_R(s),x)|^3\,dx
\ge\frac{c_1}{2P}\log R
\quad(s\in E_R(1/2)),
]
and
[
\boxed{|F_R|\ge
\frac{c_1A^2e^{-2P}}{2C_6}
\frac{\log R}{R^{7/2}}.}
]
The set lies in the terminal annulus
[
T-\frac{A^2}{R^2}\le t\le
T-\frac{A^2e^{-2P}}{R^2}.
]

## 4. Disjoint annuli do not yield a contradiction

Choose (R_k=R_0e^{2Pk}). The corresponding terminal intervals are pairwise disjoint up to endpoints: the ratio of successive squared radii is (e^{4P}), while the annulus width factor is (e^{2P}).

The lower bounds imply
[
\int_{I_{R_k}}\int_{B_A}|u|^3\,dxdt
\gtrsim_A\frac{(\log R_k)^2}{R_k^{7/2}}.
]
These lower bounds form a summable sequence in (k), since they are of order (k^2e^{-7Pk}). Therefore this distributional-in-time estimate, even across disjoint terminal annuli, does **not** contradict local spacetime (L^3) integrability. It does establish unbounded local (L^3) mass on positive-measure sets in every sufficiently small terminal annulus, conditional on the profile hypotheses and positive trace.

## 5. Verification status and proof boundary

- The threshold tradeoff follows directly from the phase-integral lower bound and the (L^6) cap.
- The half-threshold optimum is the exact maximizer of (\theta(1-\theta)).
- Scalar sharpness is witnessed by the displayed measurable extremizer.
- The physical-time Jacobian and annulus separation follow from the stated change of variables.
- The summability conclusion follows from (P>0) and geometric decay.

**Not established:** existence of a weak DSS profile, the numerical certificate, an unconditional smooth-data blowup theorem, or a contradiction with local spacetime (L^3) integrability. No Navier--Stokes profile is constructed by this lemma.

This result should be used as a limitation theorem for the current positive-trace route: further progress requires a genuinely PDE-specific phase-distribution estimate, not another optimization using only the same scalar integral and (L^6) cap.
