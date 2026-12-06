# Weak-L3 endpoint versus finite Lorentz accumulation for critical DSS shells

**Date:** 2026-12-06  
**Status:** exact conditional distribution/Lorentz lemma; not a profile construction or blow-up theorem.

## Theorem

Let (E_k)_{k>=1} be pairwise disjoint measurable subsets of R^3 with
0 < V_{k-1} < V_k = |E_k| and V_{k-1}/V_k <= rho < 1. Suppose
|W(x)| >= a_k on E_k and a_k V_k^(1/3) >= c > 0.

Use the Lorentz convention
||W||_{L^{3,q}}^q = integral_0^infinity [t^(1/3) W*(t)]^q dt/t
for 0 < q < infinity, and the weak endpoint
||W||_{L^{3,infinity}} = sup_{t>0} t^(1/3) W*(t).

Then:

1. For every finite q>0 and every N shells,
   ||W||_{L^{3,q}}^q >= N c^q min(1,3/q)(1-rho).
   In particular, infinitely many such shells force W notin L^{3,q} for every finite q>0.

2. At the weak endpoint,
   ||W||_{L^{3,infinity}} >= c.
   This lower bound is independent of N. The disjoint-shell argument alone therefore gives no divergence of the weak-L3 quasi-norm as N grows.

The endpoint distinction is substantive: the finite-q Lorentz integral accumulates a positive contribution on each disjoint rearrangement interval, while weak-L3 takes a supremum rather than summing across scales.

## Proof

For each k, |W| >= a_k on a set of measure V_k, hence the decreasing rearrangement obeys W*(t) >= a_k for 0<t<V_k. On the disjoint intervals [V_{k-1},V_k),

I_k >= a_k^q integral_{V_{k-1}}^{V_k} t^(q/3-1) dt
    = (3/q) a_k^q (V_k^(q/3)-V_{k-1}^(q/3))
    >= (3/q)c^q(1-rho^(q/3)).

For alpha=q/3, if 0<alpha<=1, concavity gives
rho^alpha <= 1+alpha(rho-1), so 1-rho^alpha >= alpha(1-rho).
If alpha>=1, rho^alpha<=rho, so 1-rho^alpha>=1-rho.
Thus (3/q)(1-rho^(q/3)) >= min(1,3/q)(1-rho), proving item 1.

For item 2, choose any k and any lambda<a_k. The distribution function
mu_W(lambda)=|{|W|>lambda}| is at least V_k. Consequently
lambda mu_W(lambda)^(1/3) >= lambda V_k^(1/3).
Let lambda increase to a_k to obtain
sup_{lambda>0} lambda mu_W(lambda)^(1/3) >= a_k V_k^(1/3)>=c.
The standard distribution-function characterization of weak-L3 is equivalent, up to the chosen rearrangement convention, to sup_t t^(1/3)W*(t). This proves the endpoint bound.

## Navier-Stokes relevance

A persistent scale-invariant critical-velocity shell lower bound rules out every finite Lorentz refinement L^{3,q}, q<infinity, but does not by itself rule out weak-L3. Therefore an argument invoking the Escauriaza-Seregin-Sverak L-infinity_t L^3_x endpoint criterion must establish strong L3, not merely weak-L3 boundedness or a finite-window shell lower bound.

Conversely, a uniform weak-L3 upper bound cannot be inferred from these lower-shell hypotheses: an upper distribution estimate is separately required. The theorem is a classification of what the shell witness proves and does not prove.

For a DSS blow-up candidate, the remaining PDE obligations are to derive the shell sets, volume gaps and lower amplitudes from the actual profile, and then establish physical-solution tracking on expanding annuli. This lemma does not supply those bridges.

## Exact checker

Run:
`python3 research/check_dss_weak_l3_endpoint_vs_finite_lorentz_20261206.py`

The checker uses exact Fraction arithmetic for the closed-form coefficient, validates domain rejection, and tests the finite-q accumulation and weak endpoint's N-independent lower bound. The real-q inequality is proved analytically above; the finite tests are regression checks only.
