# Rate-free Cesàro stability of periodic critical observables

**Date:** 2026-12-05
**Status:** conditional lemma; strengthens the exponential-defect result at the level of leading-order accumulation. It does not produce a Navier–Stokes profile or prove blow-up.

## Theorem

Let X be a normed space, a >= 1, and let W_per,W:[s0,infinity) -> X be strongly measurable. Assume for some finite K>=0

- ||W_per(s)||_X <= K and ||W(s)||_X <= K almost everywhere;
- ||W(s)-W_per(s)||_X -> 0 as s -> infinity;
- g(s)=||W_per(s)||_X^a is P-periodic, with P>0 and period mass M=integral_[s0,s0+P] g(s) ds > 0.

Set f(s)=||W(s)||_X^a. Then

  integral_[s0,s0+NP] f(s) ds = N M + o(N) as N -> infinity.

In particular, the integral diverges linearly in the Cesaro sense:
  (1/(NP)) integral_[s0,s0+NP] f(s) ds -> M/P > 0.

No integrable convergence rate is required.

## Proof

Let h(s)=|f(s)-g(s)|. The reverse triangle inequality and the mean-value inequality on [0,K] give

  0 <= h(s) <= a K^(a-1) ||W(s)-W_per(s)||_X.

The assumptions imply h(s)->0 almost everywhere in the essential-tail sense (if the norm convergence is stated pointwise, the same conclusion is pointwise). Also 0<=f(s),g(s)<=K^a, so h(s)<=K^a and the initial integral C_S=integral_[s0,S] h(s) ds is finite. For every epsilon>0, choose S so that h(s)<=epsilon for almost every s>=S. Thus

  integral_[s0,s0+NP] |f-g| ds <= C_S + epsilon NP.

Divide by N, let N->infinity, then let epsilon->0. Since g is P-periodic, its integral over N periods is NM. This proves the claim.

## Sharp distinction from the integrable-defect theorem

- If h is in L1([s0,infinity)), then the stronger conclusion is NM+O(1), with an explicit uniform error bounded by ||h||_1.
- If h merely tends to zero, NM+o(N) is guaranteed, but the error need not be O(1) or even o(sqrt(N)).
- If the observable defect does not tend to zero, a positive periodic reference mass alone does not control the perturbed average; a non-vanishing negative bias can cancel it.
- Boundedness is used only to dominate the finite initial interval and obtain the Lipschitz constant for x -> x^a.

## Navier–Stokes interpretation

For a DSS similarity profile W(s) and a periodic reference W_per(s), take X=L^m_y and a equal to the time exponent on the critical mixed-norm line. Under the exact similarity change of variables, the critical physical spacetime integral is the corresponding similarity-time observable integral. If the profile error tends to zero in L^m_y and both profiles have a uniform L^m bound, then any positive period mass of the reference observable forces the accumulated critical observable to grow as NM+o(N).

This removes an unnecessary integrability-rate assumption for the conclusion of divergence/positive mean. It does **not** show that Navier–Stokes dynamics supplies the profile convergence, that the reference profile exists, or that a candidate DSS profile is compatible with all global PDE constraints. Those are separate and decisive obligations. The result is therefore a profile-to-observable transfer lemma, not a blow-up theorem.
