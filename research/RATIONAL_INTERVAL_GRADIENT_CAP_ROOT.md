# Exact-rational interval inversion for the gradient-cap obstruction

**Date:** 2026-12-05
**Status:** rigorous scalar root-bracketing algorithm; not a profile certificate.

The normalized necessary coefficient is
\[
\alpha(c,Q)=
\frac{2(D+3c)(2Q-3c^2)^3}{Q^2(D+9c)^3},
\qquad D=\sqrt{9c^2+48Q}.
\]
The exact derivative established in **GRADIENT_CAP_ALPHA_DERIVATIVE.md** proves
strict monotonicity for \(Q>3c^2/2\). This makes the minimum-cap equation
\(\alpha(c,Q)=\rho\) a one-dimensional monotone root problem.

The companion script implements an outward enclosure using only Python
integers and Fraction:

1. Enclose \(\sqrt{x}\) by dyadic rationals \(k/2^n\) and \((k+1)/2^n\),
   with \(k=\lfloor 2^n\sqrt{x}\rfloor\) computed by integer square root.
2. Use the fact that \((D+3c)/(D+9c)^3\) is decreasing in \(D\) to form a
   rigorous rational interval for \(\alpha(c,Q)\).
3. Maintain rational endpoints \(Q_{\rm lo}<Q_{\min}<Q_{\rm hi}\), moving
   an endpoint only when the entire alpha interval is strictly below or
   strictly above \(\rho\).
4. Return a certified rational bracket with width at most the requested
   tolerance. If \(\rho\ge1/3\), return no finite root, consistent with
   \(\alpha(c,Q)<1/3\) for every finite \(Q\).

## Exact midpoint-equality correction

A bisection midpoint can itself be the exact rational root. In that case,
increasing the interval precision does not separate the enclosure from
\(\rho\). The previous implementation exhausted five precision attempts
and returned the unchanged bracket, which could violate the advertised
width tolerance.

This case can be decided exactly without evaluating a square root. Put
\[
g=2Q-3c^2,\quad N=2g^3,\quad M=\rho Q^2,\quad
S=9c^2+48Q,\quad D=\sqrt S.
\]
The equality \(\alpha(c,Q)=\rho\) is equivalent to
\[
N(D+3c)=M(D+9c)^3.
\]
Using \(D^2=S\), expand
\[
(D+9c)^3=(252c^2+48Q)D+972c^3+1296cQ.
\]
Consequently the equality reduces to \(AD+B=0\), where
\[
A=N-M(252c^2+48Q),\qquad
B=3Nc-M(972c^3+1296cQ).
\]
Since \(D>0\), the equality holds exactly when either
\[
A=B=0,
\]
or
\[
AB<0,\qquad B^2=A^2S.
\]
Every quantity in these tests is rational. The revised script checks this
predicate before refining a midpoint. If exact equality holds, it returns
the point bracket \((Q,Q)\). If strict interval separation cannot be
established at the configured precision, it raises an error rather than
silently returning a bracket wider than requested.

The regression case
\[
c=1,\qquad Q=\frac92,\qquad D=15,\qquad \rho=\frac1{36}
\]
is an exact root and the midpoint of \([3,6]\). The old loop could return
that width-three interval; the revised routine returns \((9/2,9/2)\).

The implementation remains independent of binary floating-point and
external Arb/FLINT dependencies. It certifies only the scalar inversion of
the necessary inequality; it does not verify the candidate profile, the
averaged enstrophy identity, or the missing blow-up certificate.

Run **research/check_rational_interval_gradient_cap_root.py**.
