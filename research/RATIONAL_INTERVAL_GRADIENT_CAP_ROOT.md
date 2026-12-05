# Exact-rational interval inversion for the gradient-cap obstruction

**Date:** 2026-12-05
**Status:** rigorous scalar root-bracketing algorithm; not a profile certificate.

The normalized necessary coefficient is
\[
\alpha(c,Q)=
\frac{2(D+3c)(2Q-3c^2)^3}{Q^2(D+9c)^3},
\qquad D=\sqrt{9c^2+48Q}.
\]
The exact derivative established in GRADIENT_CAP_ALPHA_DERIVATIVE.md proves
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

The implementation is independent of binary floating-point and external
Arb/FLINT dependencies. It certifies only the scalar inversion of the
necessary inequality; it does not verify the candidate profile, the
averaged enstrophy identity, or the missing blow-up certificate.

Run research/check_rational_interval_gradient_cap_root.py.
