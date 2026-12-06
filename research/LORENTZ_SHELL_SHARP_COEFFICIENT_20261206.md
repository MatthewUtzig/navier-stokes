# Sharpness of the closed-form critical Lorentz shell coefficient

**Date:** 2026-12-06  
**Classification:** exact functional-analytic lemma; not a Navier–Stokes blow-up theorem.

## Statement

For every q>0 and 0<rho<1,

\[
\frac{3}{q}(1-\rho^{q/3})
\ge \min\{1,3/q\}(1-\rho).
\]

Moreover, the coefficient \(\min\{1,3/q\}\) is optimal among constants independent of rho.

Equivalently,

\[
\inf_{0<\rho<1}
\frac{1-\rho^{q/3}}{1-\rho}
=\min\{q/3,1\}.
\]

## Proof

Set \(\alpha=q/3\).

If \(0<\alpha\le1\), concavity of \(x\mapsto x^\alpha\) gives
\[
\rho^\alpha\le 1+\alpha(\rho-1),
\]
so the quotient is at least \(\alpha\). As \(\rho\uparrow1\), the quotient tends to the derivative \(\alpha\). Thus its infimum is exactly \(\alpha\).

If \(\alpha\ge1\), then \(\rho^\alpha\le\rho\), so the quotient is at least one. As \(\rho\downarrow0\), the quotient tends to one. Thus its infimum is exactly one.

Multiplying by \(3/q\) gives the optimal coefficient \(\min\{1,3/q\}\).

## Consequence for shell lower bounds

Under the shell hypotheses in `VARIABLE_SHELL_LORENTZ_CLOSED_FORM_GAP_STRENGTHENING_20261206_GPT62.md`, the coefficient in the uniform per-shell lower bound cannot be increased without adding information about rho. The bound is therefore sharp at the level of a rho-independent constant.

For N disjoint shells this gives
\[
\|W\|_{L^{3,q}}^q\ge N c^q\min\{1,3/q\}(1-\rho).
\]
An infinite family of such shells excludes membership in finite-q Lorentz spaces.

## Scope boundary

This is a sharpness result for a rearrangement inequality. It does not construct the shells from a Navier–Stokes solution, prove existence of a DSS profile, or bridge a profile to smooth finite-energy initial data. It is not evidence of finite-time blow-up by itself.
