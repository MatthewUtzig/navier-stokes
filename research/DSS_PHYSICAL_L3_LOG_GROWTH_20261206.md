# Physical critical-L3 logarithmic growth from a matched DSS tail

**Date:** 2026-12-06  
**Status:** exact conditional scaling lemma; not a profile construction or blow-up theorem.

## Statement

Let T>t, tau=T-t, y=x/sqrt(tau), and
u(x,t)=tau^(-1/2) U(y,s), s=-log(tau).
Fix an angular patch Gamma subset S^2 of area m>0, and constants a,R0,R1>0. Suppose the actual physical solution is tracked by a profile satisfying
|U(y,s)| >= a/|y|
for every R0 <= |y| <= R1/sqrt(tau) and y/|y| in Gamma, for all sufficiently late times.

Then on the corresponding physical annulus
R0 sqrt(tau) <= |x| <= R1, x/|x| in Gamma,
one has |u(x,t)| >= a/|x|. Consequently the critical norm obeys
||u(t)||_L3(R3)^3 >= a^3 m log(R1/(R0 sqrt(T-t))).
In particular,
||u(t)||_3 >= (a^3 m)^(1/3) [log(R1/(R0 sqrt(T-t)))]^(1/3) -> infinity.

## Proof

The similarity relation and |U(y,s)| >= a/|y| give
|u(x,t)| = tau^(-1/2)|U(x/sqrt(tau),s)|
>= tau^(-1/2) a sqrt(tau)/|x| = a/|x|.
Spherical coordinates on the physical annulus therefore yield
integral_R3 |u|^3 dx
>= a^3 integral_Gamma dtheta integral_(R0 sqrt(tau))^R1 r^(-3)r^2 dr
= a^3 m log(R1/(R0 sqrt(tau))).

## Regularity interpretation

The three-dimensional L3 norm is critical under Navier–Stokes scaling. The Escauriaza–Seregin–Šverák endpoint regularity theorem implies that a suitable Leray–Hopf solution with a finite uniform L-infinity_t L3_x bound up to a finite time cannot develop a singularity there. Thus the displayed profile-tracking hypothesis forces the critical norm to become unbounded at least logarithmically; it is consistent with the necessary critical-norm obstruction to smooth continuation.

This is not a standalone blow-up proof. Unboundedness of a norm lower bound conditional on profile tracking does not establish that such a profile exists or that a smooth finite-energy solution tracks it.

## Proof obligations for a Navier–Stokes application

1. Construct a solution of the unforced profile equation with the stated nonzero r^-1 lower tail on a fixed positive-area angular patch.
2. Prove pressure compatibility and the required profile regularity.
3. Construct divergence-free finite-energy initial data and a global-in-space exterior matching.
4. Prove physical-solution tracking uniformly on the expanding similarity annuli.
5. Control all cutoff, pressure, nonlinear and viscous residuals through the proposed singular time.

The earlier physical kinetic-energy matching estimate is compatible with this result: the same r^-1 tail has bounded physical L2 energy on a fixed-radius annulus while its critical L3 integral grows logarithmically as the inner radius shrinks.

## Classification

- RIGOROUS_LEMMA: exact similarity transfer and logarithmic physical L3 lower bound under the stated annular profile hypothesis.
- CONDITIONAL_REGULARITY_OBSTRUCTION: if an actual solution satisfies the hypothesis, its uniform critical L3 bound fails as t approaches T.
- OPEN: profile existence, finite-energy matching, and physical-solution tracking.
- NOT_A_BLOWUP_RESULT.

## Reproducibility

Run python3 research/check_dss_physical_l3_log_growth_20261206.py. The checker verifies the similarity cancellation, critical exponent, logarithmic radial integral and predicted (log(1/tau))^(1/3) norm growth using exact rational exponent arithmetic and numerical regression.
