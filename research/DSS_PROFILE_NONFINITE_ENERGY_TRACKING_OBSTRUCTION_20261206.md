# Positive DSS energy coefficient forces non-finite-energy profile tracking

**Date:** 2026-12-06  
**Status:** exact scaling obstruction; conditional on the radial finite-part identity.  
**Purpose:** isolate a necessary distinction between the infinite-energy DSS profile and the finite-energy physical solution.

## 1. Hypothesis

Let (W(s,y)) be relative-periodic with period (P>0), and define
[
E(R)=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds.
]
Assume the corrected radial finite-part law
[
E(R)=L R+4\nu G_\infty+O(R^{-1}),\qquad L>0.
\tag{1}
]
No pointwise-in-phase asymptotic is needed for the conclusion below.

## 2. Space-time energy divergence

By (1), (E(R)\to\infty) linearly as (R\to\infty). Since the integrand is nonnegative, monotone convergence gives
[
\int_0^P\|W(s)\|_{L^2(\mathbb R^3)}^2\,ds
=\lim_{R\to\infty}E(R)=\infty.
\tag{2}
]
In particular,
[
\operatorname*{ess,sup}_{s\in[0,P)}
\|W(s)\|_2=\infty.
\tag{3}
]
Otherwise a finite essential-supremum bound (M) would imply (E(R)\le PM^2) for every (R), contradicting (1).

Thus a nonzero profile in the (L>0) branch is not uniformly finite-energy over a similarity period. This conclusion is stronger and more precise than simply observing that the averaged energy integral diverges: it directly rules out an (L^\infty_sL^2_y) profile.

## 3. Exact inverse-similarity reconstruction preserves the (L^2) norm

For
[
u_W(t,x)=(T-t)^{-1/2}
W\!\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right),
\tag{4}
]
the change of variables (y=(x-x_0)/\sqrt{T-t}) gives
[
\begin{aligned}
\|u_W(t)\|_2^2
&=(T-t)^{-1}\int_{\mathbb R^3}
\left|W\left(s,\frac{x-x_0}{\sqrt{T-t}}\right)\right|^2dx\\
&=\int_{\mathbb R^3}|W(s,y)|^2dy
=\|W(s)\|_2^2.
\end{aligned}
\tag{5}
]
The orthogonal factor in relative periodicity does not change this norm.

Because (s=-\log(T-t)) maps each finite similarity-time interval bi-Lipschitzly onto a physical-time interval, (3) and (5) imply
[
\operatorname*{ess,sup}_{t\in(T-e^{-P},T)}
\|u_W(t)\|_2=\infty.
\tag{6}
]
Consequently the exact profile reconstruction is not a Leray--Hopf finite-energy solution in the (L^\infty_tL^2_x) class.

## 4. Consequence for the blow-up construction

The positive-tail DSS profile and the finite-energy physical solution must remain distinct objects.

A valid smooth-data construction therefore cannot simply identify the physical solution with (4) globally. It must produce a finite-energy solution (U) whose similarity variables track (W) on each fixed spatial ball, while the far-field correction/cutoff carries the energy needed to keep (U\in L^\infty_tL^2_x).

This is compatible with the local tracking hypotheses used in the period-averaged critical-(L^3) phase-overlap theorem. Those hypotheses control (U-W) on each fixed ball and do **not** assert global (L^2) or global (H^1) closeness. That distinction is essential, not cosmetic.

## 5. Exact scope

This note does not refute the proposed DSS mechanism. It identifies a necessary construction interface:

1. Prove (L>0) for the actual profile.
2. Keep the profile's non-finite-energy far field explicit.
3. Construct a separate finite-energy physical solution.
4. Prove local (L^2_sH^1_x) tracking on every fixed ball, or a stronger valid estimate.
5. Verify that the far-field correction does not destroy the local high-(L^3) phase overlap.

The statement is a direct consequence of (1), monotone convergence, and exact similarity scaling. It does not construct the profile, the correction, or the physical solution.
