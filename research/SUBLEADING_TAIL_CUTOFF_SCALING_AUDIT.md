# Exact-rational cutoff scaling audit for subleading tails

**Date:** 2026-12-05  
**Scope:** exact polynomial/cutoff algebra; no PDE existence claim.

Let
\[
\chi(\rho)=1-10\rho^3+15\rho^4-6\rho^5,\quad 0\leq\rho\leq1,
\]
and extend \(\chi=0\) for \(\rho\geq1\). This is a nonnegative quintic cutoff with vanishing value, first derivative, and second derivative at the outer endpoint. Define
\[
K(\rho)=\chi(\rho)^2+\rho(\chi^2)'(\rho)
        =(\rho\chi(\rho)^2)'.
\]

For a two-term far-field expansion whose squared-amplitude cross term is proportional to \(r^{-2-\alpha}\), the radial flux coefficient is
\[
I_\alpha(R)=\int_{r_0}^{R}r^{-\alpha}K(r/R)\,dr.
\]
For \(0<\alpha<1\), scaling gives the leading coefficient
\[
R^{1-\alpha}\int_0^1\rho^{-\alpha}K(\rho)\,d\rho
=\alpha R^{1-\alpha}\int_0^1\rho^{-\alpha}\chi(\rho)^2\,d\rho,
\]
where integration by parts has no endpoint term. This coefficient is strictly positive for a nonzero nonnegative cutoff, before multiplication by the angular cross moment (which can have either sign).

For \(\alpha=1\), since \(K(0)=1\) and \(K(\rho)-1=O(\rho^3)\),
\[
\int_{r_0/R}^{1}\frac{K(\rho)}{\rho}\,d\rho
=\log(R/r_0)+O(1).
\]
The logarithmic coefficient is exactly one and is independent of the transition polynomial away from the origin.

The accompanying script checks the \(\alpha=1/2\) identity exactly over rational arithmetic using \(\rho=x^2\), and checks the borderline logarithmic coefficient from \(K(0)=1\). The check is deliberately narrow: it validates the cutoff coefficient only, not the assumed asymptotic expansion, the profile equation, pressure, or the blow-up construction.

## Reproduction
python3 research/check_subleading_tail_cutoff_scaling.py

Expected: exact equality of the two rational half-power coefficients, a finite rational part, and logarithmic coefficient 1.

## Extension: a rational-exponent family

The follow-up checker evaluates the same identity for
\[
\alpha\in\left\{\tfrac14,\tfrac13,\tfrac12,\tfrac23,\tfrac34,\tfrac45\right\}.
\]
For \(\alpha=p/q\), the substitution \(\rho=x^q\) turns both weighted
integrals into polynomial integrals with rational coefficients. The script
therefore checks the integration-by-parts identity exactly, without floating
point quadrature. All six coefficients are strictly positive.

The mathematical conclusion remains conditional on the assumed far-field
expansion and angular cross moment. The cutoff identity alone does not produce
a Navier--Stokes solution or establish blow-up. Its useful obstruction is
narrower: for a nonzero cutoff, the subcritical power-tail coefficient has a
fixed positive scalar factor, so cancellation cannot be obtained by changing
only the radial cutoff profile while keeping the same angular moment.
