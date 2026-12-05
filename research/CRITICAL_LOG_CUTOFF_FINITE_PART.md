# Exact logarithmic finite part for the critical tail cutoff

**Date:** 2026-12-05
**Status:** exact cutoff identity under a two-term far-field hypothesis; not a profile-existence or blow-up theorem.

## 1. Setup

Let chi be C1, equal to 1 on [0,1] and 0 on [2,infinity). Put K(rho)=(rho chi(rho)^2)'.
For a critical correction W=r^-1 A(s,theta)+r^-2 B(s,theta)+o(r^-2), write a(s)=integral_S2 A dot B.

After the leading r^-1 A energy/dilation cancellation, the cross term is
2a(s) integral from r0 to infinity of r^-1 K(r/R) dr
= 2a(s) integral from r0/R to 2 of K(rho)/rho d rho.

## 2. Exact identity, including the finite part

For every 0<epsilon<1, integration by parts gives

integral_epsilon^2 K(rho)/rho d rho
= [chi(rho)^2]_epsilon^2 + integral_epsilon^2 chi(rho)^2/rho d rho
= -1 + log(1/epsilon) + integral_1^2 chi(rho)^2/rho d rho.

Consequently, for R>r0,

2a(s) integral_r0^infinity r^-1 K(r/R) dr
= 2a(s) log R
+ 2a(s)[-1-log(r0)+integral_1^2 chi(rho)^2/rho d rho].

Thus the coefficient of log R is exactly 2a(s), independent of the transition profile of the cutoff. The finite part depends on the cutoff through one scalar functional, integral_1^2 chi^2/rho.

For the quintic smoothstep chi(1+z)=1-10z^3+15z^4-6z^5 on 0<=z<=1, exact polynomial division yields
integral_1^2 chi(rho)^2/rho d rho = 1024 log(2)-17027/24.
The corresponding cutoff finite-part constant, excluding -log(r0), is
-1+integral_1^2 chi^2/rho = 1024 log(2)-17051/24.

This strengthens the leading-order statement 2a(s)log R+o(log R): for the isolated cross-term model the remainder after subtracting the logarithm is an exact constant, not merely sublogarithmic.

## 3. What is still required for a profile theorem

The identity is conditional on the two-term expansion and enough uniformity to pass the far-field remainder through the cutoff limit. It does not show that a Navier-Stokes profile has such an expansion. To use it in the Alpoge-Buckmaster profile audit one must:

1. Derive A and B from the actual profile equation and its stated decay hypotheses.
2. Establish the expansion uniformly in profile and angular variables, with differentiated remainder estimates sufficient for pressure and integration by parts.
3. Determine whether a(s) vanishes pointwise, only after period averaging, or not at all.
4. Bound all other terms in the localized energy identity at the same order; cancellation of this one cross term is not sufficient.
5. If the period mean of a vanishes, control the oscillatory-in-time remainder rather than discarding it.

No contradiction, nonexistence result, or blow-up theorem follows from this cutoff calculation alone.

## 4. Exact checker

The companion check_critical_log_finite_part.py verifies K=(rho chi^2)' and evaluates the transition integral as an exact rational plus log(2), using rational polynomial division. It is an algebraic regression test, not a numerical PDE solver.

## 2a. Remainder threshold for a genuine finite part

Write W=r^-1 A+r^-2 B+R. If, uniformly in angle and profile time,
|R(s,r,theta)| <= C r^(-2-epsilon) for some epsilon>0, then after subtracting the displayed A-B cross term the remaining energy density is integrable in r:
- the A-R cross term contributes O(r^(-1-epsilon)) dr after radial measure;
- the B-B term contributes O(r^-2) dr;
- the B-R and R-R terms decay faster.

Thus this stronger power remainder makes the non-logarithmic contribution converge to a finite constant. By contrast, the bare statement R=o(r^-2) does not suffice: it allows residual radial densities such as 1/(r log r), whose integral grows like log log R. This is why the exact finite-part identity for the isolated A-B cross term must not be promoted to a finite-part theorem for the full profile without a quantitative remainder estimate.
