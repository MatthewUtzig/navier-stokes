# DSS profile-to-physical L3 transfer with time-averaged local tracking

**Date:** 2026-12-05  
**Status:** conditional transfer theorem; weakens pointwise-in-similarity-time tracking in `DSS_L3_TRANSFER_VANISHING_TRACKING_ERROR.md`. This is not a profile construction or a blow-up theorem.

## 1. Improvement

The preceding transfer theorem assumes
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\to0.
\]
That assumption implies uniform smallness of the finite-ball L3 error on each sufficiently late compact similarity-time interval. The proof only needs the error to be small on a positive-measure subset of a profile phase window.

For a fixed radius R, define
\[
e_R(s)=\|U(s)-W(s)\|_{L^3(B_R)}.
\]
Replace pointwise convergence by the moving-window condition
\[
\boxed{\quad
\liminf_{n\to\infty}
\int_{s_0+nP-\delta}^{s_0+nP+\delta}e_R(s)^3\,ds=0
\quad}
\]
for every fixed finite R, phase s_0, and 0<delta<P/4 for which U is defined on sufficiently late windows.

This is a strictly weaker mode of control: it permits large tracking-error spikes on small sets of similarity times and only requires arbitrarily low integrated error along an unbounded subsequence of translated windows.

## 2. Theorem

Assume:

1. W is relative-periodic:
   \[
   W(s+P,y)=QW(s,Q^{-1}y)
   \]
   for P>0 and a fixed orthogonal matrix Q.
2. For every R>=R_*,
   \[
   \int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds
   \ge K\log(R/R_*),\qquad K>0.
   \]
3. For every finite R, s -> W(s)|_{B_R} is continuous into L3(B_R).
4. U is defined on all sufficiently late similarity-time windows and satisfies the moving-window L3 tracking condition above.
5. The physical velocity is related to U by
   \[
   u(t,x)=(T-t)^{-1/2}
   U\left(-\log(T-t),\frac{x-x_0}{\sqrt{T-t}}\right).
   \]

Then
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

## 3. Proof

Fix M>0. Choose R>=R_* so that
\[
\frac KP\log(R/R_*)>(2M)^3.
\]
Averaging gives a phase s_0 in [0,P] with
\[
\|W(s_0)\|_{L^3(B_R)}>2M.
\]
By local L3 continuity, choose 0<delta<=P/4 such that
\[
\|W(s)\|_{L^3(B_R)}>3M/2
\]
for |s-s_0|<=delta. Relative periodicity and orthogonality preserve centered-ball norms, so this lower bound holds on
\[
I_n=[s_0+nP-delta,s_0+nP+delta].
\]

The moving-window hypothesis gives \(\liminf_{n\to\infty}A_n=0\), where
\[
A_n:=\int_{I_n}e_R(s)^3\,ds\ge0.
\]
Therefore there is an unbounded subsequence of indices along which \(A_n\to0\). Chebyshev's inequality yields
\[
\left|\{s\in I_n:e_R(s)\ge M/2\}\right|
\le \left(\frac2M\right)^3A_n.
\]
For every sufficiently late index in that subsequence, the right-hand side is less than delta. Since |I_n|=2delta, the good set
\[
G_n=\{s\in I_n:e_R(s)<M/2\}
\]
has measure greater than delta. On G_n,
\[
\|U(s)\|_{L^3(B_R)}
\ge\|W(s)\|_{L^3(B_R)}-e_R(s)>M.
\]

Critical Navier-Stokes scaling gives
\[
\|u(t)\|_{L^3(B_{R\sqrt{T-t}}(x_0))}
=\|U(-\log(T-t))\|_{L^3(B_R)}.
\]
The map t(s)=T-e^{-s} is bi-Lipschitz on each finite interval I_n, so it maps the positive-measure set G_n to a positive-measure physical-time set. The selected subsequence of windows approaches T. Thus for every M>0 the physical L3 norm exceeds M on positive-measure time sets arbitrarily close to T. This proves the essential-supremum divergence. QED.

## 4. Why this is a genuine weakening

Pointwise convergence e_R(s)->0 implies the stronger moving-window limit A_n->0, hence the stated liminf condition. The liminf condition is strictly weaker: it only requires an unbounded subsequence of windows with arbitrarily small integrated error.

The converse is false in general. A sequence of increasingly narrow, increasingly tall spikes can have vanishing integral on each window while failing pointwise convergence to zero. The theorem tolerates such spikes because the profile lower bound is needed only on a positive-measure subset.

The proof uses the quantifier order:
\[
M\to R(M)\to(s_0,delta)\to n(R,s_0,delta).
\]
No simultaneous R->infinity and n->infinity limit is taken.

## 5. Scope and remaining gaps

This theorem does not construct W or U, establish the moving-window tracking estimate for a Navier-Stokes solution, or produce smooth finite-energy initial data. It does not prove unforced blow-up.

The principal unresolved tasks remain:
- construct a nontrivial profile satisfying the logarithmic local L3 lower bound and all required PDE/profile conditions;
- construct an actual physical solution tracking it in the moving-window sense;
- establish pressure, energy, smoothness, and initial-data compatibility;
- reconcile the conclusion with applicable endpoint regularity theorems.

## 6. Reproducibility

Run:
`python3 research/check_dss_l3_transfer_time_averaged_error.py`

The checker validates the Chebyshev measure budget, the positive-measure good-set conclusion, critical L3 scaling, and positivity of the physical-time Jacobian. It does not verify the analytic moving-window hypothesis or any PDE construction.
