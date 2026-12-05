# DSS profile-to-physical L3 transfer under sliding-window convergence in measure

**Date:** 2026-12-05  
**Parent:** `DSS_L3_TRANSFER_VANISHING_TRACKING_ERROR.md`  
**Status:** conditional theorem refinement; no profile construction or blow-up theorem.

## 1. Improvement

The parent result assumes pointwise-in-similarity-time convergence
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\to0.
\]
Its proof uses this only to make the finite-ball L3 error small throughout one selected late interval of positive similarity-time length. Pointwise convergence is stronger than necessary. For a fixed radius R and tolerance epsilon, it is enough that the bad-time set where the local L3 error exceeds epsilon has asymptotically vanishing measure on every sliding window of one profile period.

Define
\[
e_R(s)=\|U(s)-W(s)\|_{L^3(B_R)}.
\]
Assume, for every fixed finite R and every epsilon>0,
\[
\boxed{
\lim_{S\to\infty}\sup_{a\ge S}
\big|\{s\in[a,a+P]:e_R(s)>\epsilon\}\big|=0.
}
\tag{SW}
\]
This is local-in-space convergence in measure, uniformly over late windows of length P. It does not require a global L6 norm, a pointwise-in-time error bound, or a prescribed convergence rate.

## 2. Theorem

Assume:
1. (W) is relative-periodic with period P and a fixed orthogonal spatial map, so centered-ball L3 norms are P-periodic.
2. For every R sufficiently large,
\[
\int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds\ge K\log(R/R_*),\qquad K>0.
\]
3. For each finite R, (s\mapsto W(s)|_{B_R}) is continuous into L3(B_R).
4. U is defined for all sufficiently large similarity times, satisfies (SW), and is related to a physical velocity by the critical Navier–Stokes scaling
\[
u(t,x)=(T-t)^{-1/2}U\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right).
\]

Then
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

## 3. Proof

Fix M>0. Choose R so large that the period average of the profile's cubed L3 norm on B_R exceeds (2M)^3:
\[
\frac1P\int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds>(2M)^3.
\]
There is a phase s0 in [0,P] with (|W(s_0)|_{L^3(B_R)}>2M). By local L3 continuity, there is an interval I centered at s0, of length ell>0 and at most P/2, on which
\[
\|W(s)\|_{L^3(B_R)}>3M/2.
\]
Orthogonal relative periodicity gives translates I_n=I+nP with the same lower bound.

Apply (SW) with epsilon=M/2. For all sufficiently late windows [a,a+P], the bad set has measure less than ell/2. Take a late translate I_n contained in such a window. The good set
\[
G_n=\{s\in I_n:e_R(s)\le M/2\}
\]
has measure at least ell/2. On G_n,
\[
\|U(s)\|_{L^3(B_R)}
\ge\|W(s)\|_{L^3(B_R)}-e_R(s)>M.
\]
Under critical L3 similarity scaling, the physical global L3 norm dominates this local rescaled norm. The map t=T-exp(-s) sends G_n to a measurable set of positive physical-time measure: on the finite interval I_n its derivative exp(-s) is strictly positive and bounded away from zero. Hence there is a positive-measure physical-time set arbitrarily close to T on which (|u(t)|_3>M). Since M was arbitrary, the essential supremum diverges.

## 4. Quantifier and hypothesis comparison

The order is:
\[
M\to R(M)\to I(R,M)\to \epsilon=M/2
\to S(R,M)\to n\to G_n.
\]
Only one fixed radius is used for each M. The convergence-in-measure condition is therefore applied after R and the positive interval length ell have been fixed.

(SW) is weaker than pointwise convergence of e_R(s) to zero, which itself is weaker than the parent's sufficient global L6 convergence. The theorem needs no global L6 control. It does require a uniform sliding-window measure condition; convergence in measure on just one fixed sequence of windows would not suffice to guarantee a good subset of every late profile recurrence.

## 5. Scope

This is only a transfer implication. It does not construct W or U, prove (SW) for any Navier–Stokes solution, verify the Alpöge–Buckmaster certificate, or establish smooth finite-energy initial data. It does not prove blow-up.

## 6. Reproducibility

The companion exact-rational checker verifies the positive-measure set bookkeeping and the quantifier order. The measurable-set and change-of-variables steps remain analytical arguments, not numerical certification.
