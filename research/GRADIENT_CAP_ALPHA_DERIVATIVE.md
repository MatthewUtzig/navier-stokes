# Exact derivative of the normalized strain-excess envelope

**Date:** 2026-12-05
**Status:** analytic monotonicity refinement for the gradient-cap inversion.

For \(Q>3c^2/2\), let
\[
D=\sqrt{9c^2+48Q},\qquad
\alpha(c,Q)=
\frac{2(D+3c)(2Q-3c^2)^3}{Q^2(D+9c)^3}.
\]
Using the envelope theorem on the one-dimensional maximization defining
\(\alpha\), or differentiating the rationalized closed form and simplifying,
gives
\[
\boxed{\displaystyle
\partial_Q\alpha(c,Q)=
\frac{48c(2Q-3c^2)^2}
{Q^2(D-3c)(D+9c)^2}
=\frac{c(D-9c)^2}{12Q^2(D-3c)}.}
\]
All denominator factors are positive and the numerator is strictly
positive for \(c>0\) and \(Q>3c^2/2\). Thus \(\alpha\) is strictly
increasing on the active branch, not merely nondecreasing. At the cutoff,
the derivative tends to zero; below it, \(\alpha=0\).

For large \(Q\),
\[
\partial_Q\alpha(c,Q)
=\frac{c}{\sqrt3\,Q^{3/2}}+O(c^2/Q^2),
\]
consistent with differentiating
\(\alpha(c,Q)=\frac13(1-2\sqrt3c/\sqrt Q+O(c^2/Q))\).

This derivative supplies a useful condition number for the inverse
gradient-cap calculation and supports interval-Newton refinement after a
monotone bisection bracket has been established. Bisection remains the
default robust method; a Newton step must be clipped to the certified
bracket and evaluated with outward-rounded intervals.

Run research/check_gradient_cap_alpha_derivative.py for symbolic-form
consistency and finite-difference regression checks. The proof of
positivity is analytic and does not depend on the numerical test.
