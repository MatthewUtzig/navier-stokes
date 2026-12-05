# Why L6 tracking cannot transfer Serrin norms above p=6

**Date:** 2026-12-05  
**Parent:** conditional DSS profile-to-Serrin transfer audit  
**Status:** exact functional-analytic obstruction; not a Navier–Stokes counterexample.

## Statement

On a bounded ball in three dimensions, convergence of an error in L6 does not imply convergence in Lp for any p>6. Therefore an estimate
\[
\|U(s)-Vw(s)\|_{L^6(\mathbb R^3)}\leq C e^{-\kappa s}
\]
can transfer local profile lower bounds to U for p<=6, but cannot by itself transfer them for p>6.

## Concentrating smooth bump

Fix a nonzero smooth compactly supported function phi in the unit ball and a point x0 in the interior of B. For epsilon>0 small, set
\[
e_\epsilon(x)=\epsilon^{-1/2+\delta}
\phi\!\left(\frac{x-x_0}{\epsilon}\right).
\]
For every finite p>=1, change of variables gives
\[
\|e_\epsilon\|_{L^p(B)}
=\epsilon^{-1/2+\delta+3/p}\|\phi\|_{L^p}.
\]
In particular,
\[
\|e_\epsilon\|_6
=\epsilon^\delta\|\phi\|_6\longrightarrow0
\]
for every delta>0. If p>6, choose
\[
0<\delta<\frac12-\frac3p.
\]
Then
\[
-\frac12+\delta+\frac3p<0,
\]
so \(\|e_\epsilon\|_p\to\infty\) while \(\|e_\epsilon\|_6\to0\).

The bump can be translated and supported strictly inside B, so boundary effects do not enter. It can also be chosen smooth. This disproves the functional implication needed to transfer the profile Lp lower bound using only L6 tracking.

## Consequence for the DSS/Serrin argument

- Retain the local transfer for 1<=p<=6 on fixed bounded balls.
- Retain the p=3 endpoint only with its separate growing-radius logarithmic argument and stated hypotheses.
- The finite Serrin-ray conclusion is justified from the stated L6 tracking for 3<p<=6, not for all finite p>3.
- Claims for p>6 require stronger tracking, for example Lp(B) decay directly, L-infinity control plus L6 interpolation, or an appropriate stronger Sobolev tracking norm.

This is a gap in the stated transfer hypothesis, not evidence for or against Navier–Stokes blow-up. The constructed bumps are arbitrary smooth functions, not solutions of the Navier–Stokes equations.

## Reproduction

Run python3 -B research/check_l6_not_lp_above_six.py. The checker uses exact rational exponents to verify the nonempty choice of delta and the signs of the two scaling powers for representative p>6.
