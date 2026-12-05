# Similarity-clock normalization audit for the DSS profile-to-physical map

**Date:** 2026-12-05  
**Classification:** R2 mathematical consistency audit with an exact-rational regression checker.  
**Target:** The physical-solution step in PR #491, “Exclude zero-trace DSS profiles via ESS endpoint criterion.”

## Finding

The physical similarity time in PR #491, Section 5, is written as
\[
s=-\frac12\log\tau,\qquad \tau=1-t.
\]
That clock is inconsistent with the profile equation used in the same PR:
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W.
\]
For the ansatz \(u(t,x)=\tau^{-1/2}W(s,x/\sqrt\tau)\), the matching clock is
\[
\boxed{s=-\log\tau.}
\]
The factor-two mismatch is a blocking issue for the claim that the displayed physical field solves the unforced Navier–Stokes equations.

## Chain-rule derivation

More generally, set
\[
s=-a\log\tau,\qquad y=x/\sqrt\tau,\qquad
u(t,x)=\tau^{-1/2}W(s,y),\qquad
p(t,x)=\tau^{-1}q(s,y),
\]
where \(a>0\). Since \(d\tau/dt=-1\),
\[
\frac{ds}{dt}=\frac a\tau,\qquad
\frac{dy}{dt}=\frac{y}{2\tau}.
\]
Consequently,
\[
\partial_tu
=\tau^{-3/2}\left(
\frac12W+a\partial_sW+\frac12(y\cdot\nabla)W
\right),
\]
while
\[
(u\cdot\nabla_x)u
=\tau^{-3/2}(W\cdot\nabla_y)W,
\]
\[
\nabla_xp=\tau^{-3/2}\nabla_yq,
\qquad
\nu\Delta_xu=\nu\tau^{-3/2}\Delta_yW.
\]
Thus the physical Navier–Stokes equation is equivalent to
\[
a\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W.
\tag{1}
\]
The profile equation above has coefficient one on \(\partial_sW\). Therefore (1) agrees with it exactly when \(a=1\).

For the clock currently printed in PR #491, \(a=1/2\). If \(W\) satisfies the stated profile equation, the physical Navier–Stokes residual is
\[
(a-1)\partial_sW=-\frac12\partial_sW.
\]
It is not zero in general. It vanishes only under the additional restriction \(\partial_sW=0\), which is not among the PR's hypotheses and would exclude genuinely discretely self-similar profiles.

## Scope of the correction

The required correction is to replace \(s=-\frac12\log\tau\) by \(s=-\log\tau\) in the physical reconstruction. With that change, the chain rule reproduces the stated profile equation.

The spatial scaling calculations in PR #491 are otherwise unaffected by the choice of \(a\):
\[
\|u(t)\|_p^p=\tau^{(3-p)/2}\|W(s)\|_p^p,
\qquad
\|\nabla u(t)\|_2^2=\tau^{-1/2}\|\nabla W(s)\|_2^2.
\]
In particular, the PR's Lp and dissipation exponents can remain as written. They do not, however, validate the time-dependent physical reconstruction.

The repository's existing note
research/DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md, Section 5, already uses \(s=s_0-\log(T-t)\) and explicitly observes that a factor \(1/2\) in front of \(\log(T-t)\) is incompatible with the profile equation. The new checker makes that chain-rule coefficient a regression-tested invariant; the four tests in PR #491's current checker do not test it.

## Validation

Run:

    python3 -B research/checks/check_dss_profile_similarity_clock.py

The checker uses exact rational arithmetic to verify:
- the coefficient is one for \(s=-\log\tau\);
- the coefficient mismatch is exactly \(-1/2\) for \(s=-\frac12\log\tau\);
- the spatial Lp and gradient-energy scaling exponents are unchanged.

This is a coefficient-consistency test, not a proof of profile existence, the suitable-weak-solution property, the ESS theorem, or blow-up.

## Integration recommendation

Keep PR #491 unmerged until its physical clock is corrected and the checker passes. The zero-trace energy argument may still be valid after this one-line clock correction, subject to its other stated hypotheses; this audit does not claim to refute those independent steps.
