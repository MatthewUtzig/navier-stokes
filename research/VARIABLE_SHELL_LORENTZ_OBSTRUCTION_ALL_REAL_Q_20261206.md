# Variable-shell Lorentz obstruction for every finite real q>0

**Date:** 2026-12-06  
**Status:** conditional theorem; exact-rational algebraic regression for rational q and rho. This is a function-space obstruction, not a Navier–Stokes profile construction or blow-up theorem.

## Theorem

Let q be any real number with 0<q<infinity. Let E_k be pairwise disjoint measurable subsets of R^3 with finite positive measures V_k=|E_k|, and suppose for all k>=k0:

1. V_(k-1)<V_k and V_(k-1)/V_k<=rho for one fixed 0<rho<1;
2. |W(x)|>=a_k for almost every x in E_k;
3. a_k V_k^(1/3)>=c>0.

With the Lorentz convention
\[
\|W\|_{L^{3,q}}^q=\int_0^\infty [t^{1/3}W^*(t)]^q\,\frac{dt}{t},
\]
one has, for every N consecutive shells,
\[
\|W\|_{L^{3,q}}^q\ge
N c^q(1-rho)\min\{1,3/q\}>0.
\]
Consequently W is not in L^{3,q} for any finite real q>0. For 0<q<1 this is the usual Lorentz quasi-norm convention; no norm triangle inequality is used.

## Proof

Since |W|>=a_k on a set of measure V_k, the decreasing rearrangement satisfies W*(t)>=a_k for 0<t<V_k. On the pairwise disjoint intervals [V_(k-1),V_k),
\[
I_k\ge a_k^q\int_{V_{k-1}}^{V_k}t^{q/3-1}\,dt
=\frac3q(a_kV_k^{1/3})^q
\left[1-(V_{k-1}/V_k)^{q/3}\right].
\]
Thus
\[
I_k\ge\frac3q c^q(1-rho^{q/3}).
\]

Put alpha=q/3. If 0<alpha<=1, concavity of x^alpha and its tangent at x=1 give
\[
rho^alpha\le 1-alpha(1-rho),
\]
so 1-rho^alpha>=alpha(1-rho). If alpha>=1, then rho^alpha<=rho, so 1-rho^alpha>=1-rho. Combining the cases,
\[
\frac3q(1-rho^{q/3})\ge
(1-rho)\min\{1,3/q\}.
\]
Summing N disjoint intervals proves the claim. The argument uses no exact geometric progression and no integrality assumption on q.

## Scope and limitations

The theorem applies to nonuniform annuli and adaptive shells whenever the multiplicative volume-gap and scale-invariant amplitude hypotheses are verified. It extends the shell obstruction from integer q to every finite real q>0, including the quasi-Banach range 0<q<1.

The missing Navier–Stokes step remains substantial: a concrete candidate profile or physical blow-up trajectory must produce the sets E_k and a uniform lower bound for |W| on each entire set. Point samples do not suffice. Pressure, cutoff, and nonlinear transfer errors must also be controlled when passing from a profile to a smooth finite-energy solution.

No conclusion is asserted for q=infinity: the integral lower-bound argument is specific to finite q. Failure of finite-Lorentz membership alone is not a blow-up theorem.
