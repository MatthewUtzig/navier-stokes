# General similarity-gradient tail threshold

**Date:** 2026-12-06  
**Status:** exact conditional scaling lemma; not a profile construction or blow-up theorem.

Let tau=T-t, y=x/sqrt(tau), and u(x,t)=tau^(-1/2) U(y,s), s=-log(tau). Then
grad_x u=tau^(-1) grad_y U and dx=tau^(3/2)dy, hence
||grad_x u||_2^2=tau^(-1/2) integral |grad_y U|^2 dy.

Fix an angular patch Gamma subset S^2 of area m>0 and b,R0,R1>0. Suppose, conditionally, that
|grad_y U(y,s)| >= b |y|^(-alpha)
for omega in Gamma and R0 <= |y| <= R1/sqrt(tau), at all sufficiently late s.

Spherical integration yields
||grad u(t)||_2^2 >= b^2 m tau^(-1/2) integral_[R0,R1/sqrt(tau)] r^(2-2alpha) dr.

For alpha != 3/2 this equals the lower bound
(b^2 m/(3-2alpha)) tau^(-1/2) [(R1/sqrt(tau))^(3-2alpha)-R0^(3-2alpha)].
For alpha=3/2 it equals
b^2 m tau^(-1/2) log(R1/(R0 sqrt(tau))).

The asymptotic regimes are:
- alpha < 3/2: squared-gradient lower bound grows like tau^(-(2-alpha)).
- alpha = 3/2: it grows like tau^(-1/2) log(1/tau).
- alpha > 3/2: it grows like tau^(-1/2).

For the inverse-square tail alpha=2,
||grad u(t)||_2^2 >= b^2 m (1/(R0 sqrt(tau))-1/R1),
so ||grad u(t)||_2 is bounded below by a positive constant times (T-t)^(-1/4).

The exponent 3/2 is the integrability threshold for the radial similarity-space integral of the assumed gradient tail. It is not a threshold for Navier–Stokes regularity: all three regimes yield divergence of this conditional physical H1 lower bound because the similarity-to-physical gradient scaling contributes tau^(-1/2).

This clarifies a common ambiguity. The outer expanding similarity radius contributes additional divergence when alpha<=3/2; for alpha>3/2, the integral is controlled by the fixed inner similarity radius and physical scaling alone supplies the tau^(-1/2) divergence.

The hypothesis is a pointwise lower bound on the full matrix gradient over a fixed positive-area angular patch and expanding annulus. It does not follow from |U|>=c/r, from a single radial derivative, or from a numerical peak. An application still needs an actual profile, uniform derivative-tail verification, divergence-free exterior matching, pressure control, cutoff residual bounds, and physical-solution tracking.

Reproducibility: run python3 -B research/check_similarity_gradient_tail_threshold.py. The checker verifies the antiderivative, the three asymptotic exponents, and the alpha=2 specialization. It does not verify the conditional profile hypothesis or any Navier–Stokes existence statement.
