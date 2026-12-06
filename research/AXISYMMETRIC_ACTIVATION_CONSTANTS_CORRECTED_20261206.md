# Uniform small-viscosity activation: corrected constants and proof boundary

**Date:** 2026-12-06 UTC
**Status:** Conditional local lemma; not a blow-up theorem.

## Setup

Let a smooth compact pure-swirl datum have positive newborn source slope
\[
c=\partial_s\sigma_{\rm src}(0)>0,
\]
and let \(d_0>0\) be a reference normalized quartic dissipation. Suppose, uniformly for \(0\le\epsilon\le\epsilon_0\) and \(0\le s\le2\delta\), that
\[
V_{4,\epsilon}(s)\ge V_4(0)/2,\qquad
|\partial_s^2\sigma_{{\rm src},\epsilon}(s)|\le M_2,
\qquad
D_{4,\epsilon}(s)/V_{4,\epsilon}(s)\le2d_0,
\]
and that \(\partial_s\sigma_{{\rm src},\epsilon}(0)=c\).

## Corrected Taylor window

The condition needed to obtain \(\sigma_{{\rm src},\epsilon}(s)\ge cs/2\) on the *entire* interval \([0,2\delta]\) is
\[
2M_2\delta\le c.
\]
Indeed, Taylor's theorem gives
\[
\sigma_{{\rm src},\epsilon}(s)
\ge cs-\tfrac12M_2s^2
\ge cs-M_2\delta s
\ge \tfrac c2s.
\]
A condition only of the form \(M_2\delta\le c\) is insufficient for the stated full interval; it would give the same conclusion only on \([0,\delta]\).

Define the net action
\[
N_\epsilon(s)=\int_0^s
\left(\sigma_{{\rm src},\epsilon}(q)
-\epsilon\frac{D_{4,\epsilon}(q)}{V_{4,\epsilon}(q)}\right)dq.
\]
If
\[
0\le\epsilon\le\frac{c\delta}{16d_0},
\]
then for \(s\in[\delta,2\delta]\),
\[
N_\epsilon'(s)
\ge\frac{cs}{2}-2\epsilon d_0
\ge\frac{c\delta}{2}-\frac{c\delta}{8}
=\frac{3c\delta}{8}>0.
\]
At the left endpoint,
\[
N_\epsilon(\delta)
\ge\int_0^\delta\frac{cq}{2}\,dq
-2\epsilon d_0\delta
\ge\frac{c\delta^2}{4}-\frac{c\delta^2}{8}
=\frac{c\delta^2}{8}.
\]
Therefore
\[
N_\epsilon(s)\ge\frac{c\delta^2}{8}
\qquad(s\in[\delta,2\delta]).
\]

If the exact quartic balance identifies
\[
N_\epsilon(s)=\frac14\log\frac{V_{4,\epsilon}(s)}{V_4(0)},
\]
then the corresponding receiver growth is
\[
\log\frac{V_{4,\epsilon}(s)}{V_4(0)}
\ge\frac{c\delta^2}{2}.
\]
This is a single positive-action event for each member of the small-viscosity family, conditional on all uniform estimates above and on the exact balance identity.

## Scaling interpretation

Under the parabolic broadening \(u_{0,L}(x)=w_0(x/L)\), the effective viscosity is \(\epsilon=\nu/L\). Thus the sufficient condition becomes
\[
L\ge\frac{16\nu d_0}{c\delta}.
\]
This converts the local activation lemma into a scale requirement. It does not establish a recurrent orbit, a same-history sequence of events, or finite-time blow-up.

## Explicit unresolved obligations

1. Prove the common local high-Sobolev bounds uniformly in \(\epsilon\) in the exact lifted axisymmetric system, including axis compatibility.
2. Differentiate the tagged-current equation sufficiently many times and prove uniform bounds for the source current and its Hodge field.
3. Deduce the stated uniform second-time-derivative bound for the signed source functional, with all weighted receiver norms controlled.
4. Verify the exact quartic balance with the chosen tag decomposition and sign convention.
5. Carry the complete state \((F,G)\) through any proposed return map. Resetting the generated current is invalid.
6. Prove an actual recurrence mechanism before claiming that repeated single-event gains imply a singular trajectory.

**Conclusion:** this note repairs the Taylor-window constant and records the resulting explicit action and scale bounds. It is a conditional lemma, not evidence that Navier–Stokes blow-up occurs.
