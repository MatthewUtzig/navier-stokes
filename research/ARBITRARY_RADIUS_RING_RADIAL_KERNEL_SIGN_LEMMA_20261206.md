# Arbitrary-radius radial Biot–Savart sign lemma for coaxial rings

**Date:** 2026-12-06
**Status:** rigorous kernel-sign identity; thin-filament model only.

## Statement

Let a source circular filament have radius \(R_s>0\), signed circulation \(\Gamma_s\), and axial offset \(h\ne0\) from a target point at cylindrical radius \(R_t>0\). The radial Biot–Savart component is

\[
u_r=\frac{\Gamma_s R_s h}{4\pi}I(A,B),\qquad
I(A,B)=\int_0^{2\pi}\frac{\cos\phi\,d\phi}
{(A-B\cos\phi)^{3/2}},
\]
where \(A=R_t^2+R_s^2+h^2\) and \(B=2R_tR_s\).

Since
\[
A-B=(R_t-R_s)^2+h^2>0,\qquad B>0,
\]
the denominator is positive everywhere.

**Claim:** \(I(A,B)>0\), for every pair of positive radii and every nonzero axial separation. Therefore
\[
\operatorname{sgn}(u_r)=\operatorname{sgn}(\Gamma_s h).
\]

## Proof by angular pairing

Pair each angle with positive cosine \(c>0\) with its half-turn translate, whose cosine is \(-c\). Equivalently, split the integral into the two half-circles and substitute \(\phi\mapsto\phi+\pi\) in the second:

\[
I(A,B)=\int_{-\pi/2}^{\pi/2}\!
\cos\theta\left[
(A-B\cos\theta)^{-3/2}
-(A+B\cos\theta)^{-3/2}
\right]d\theta.
\]

For \(-\pi/2<\theta<\pi/2\), \(\cos\theta>0\), and
\[
0<A-B\cos\theta<A+B\cos\theta.
\]
The function \(s\mapsto s^{-3/2}\) is strictly decreasing on \((0,\infty)\), so the bracket is strictly positive. The integrand is strictly positive throughout the open interval, hence \(I(A,B)>0\).

No equal-radius assumption is needed. The strict result also holds when \(R_t\ne R_s\), and even at \(R_t=R_s\) provided \(h\ne0\).

## Consequence for finite ring arrays

For a target ring \(i\) at axial position \(z_i\) and source ring \(j\) at \(z_j\), with \(h=z_i-z_j\), the mutual radial velocity contribution has sign
\[
\operatorname{sgn}(\dot R_i^{(j)})
=\operatorname{sgn}(\Gamma_j(z_i-z_j)).
\]
Thus inward radial contributions require
\[
\Gamma_j(z_i-z_j)<0.
\]

This is a necessary sign constraint for any proposed self-similar ring-array collapse. It is independent of the two radii, so it remains valid for unequal-radius arrays. The total radial velocity is a signed sum; individual inward contributions do not imply that the sum is inward.

## Scope and limitation

This is an exact sign statement for the ideal thin-filament Biot–Savart kernel. It does not include finite-core regularization, viscosity, curvature evolution, reconnection, or self-induction. In particular, it proves neither a ring-collapse ODE nor a Navier–Stokes singularity. The axial fixed-shape equations and finite-core error bounds remain separate obligations.
