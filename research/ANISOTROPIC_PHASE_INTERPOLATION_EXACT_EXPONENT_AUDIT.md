# Exact exponent audit for anisotropic phase–sphere interpolation

**Date:** 2026-12-05  
**Status:** independent exact-rational scaling audit; not a profile construction or blow-up proof.

The conditional zero-trace argument uses a phase Hölder modulus
\(\alpha=1/5\) and a uniform angular Lipschitz bound for
\(F_R(s,\theta)=R W(s,R\theta)\). If
\(A=\|F_R\|_\infty\), the phase neighborhood has width
\(\delta_s\asymp A^{1/\alpha}\), while the spherical cap has area
\(\asymp A^2\). The squared space-time norm therefore obeys
\[
N_R^2\gtrsim A^2 A^{1/\alpha} A^2
=A^{4+1/\alpha}.
\]
At \(\alpha=1/5\), this gives \(A\lesssim N_R^{2/9}\).

When the zero trace yields \(N_R^2=S(R)=O(R^{-1})\), it follows that
\[
A_R=O(R^{-1/9}),\qquad
|W(s,R\theta)|=O(R^{-10/9})
\]
uniformly in phase. Consequently the three-dimensional radial \(L^3\)
tail is bounded by
\[
\int_{R_0}^\infty r^2 r^{-10/3}\,dr
=3R_0^{-1/3}<\infty.
\]
The exact-rational checker check_anisotropic_phase_interpolation.py
reproduces the exponents and verifies strict tail integrability using
fractions.Fraction, without floating-point arithmetic.

For spatial dimension \(d\), with sphere dimension \(d-1\), the same
argument gives \(\beta=(d+1+1/\alpha)^{-1}\) and velocity decay
\(r^{-1-\beta}\). The radial \(L^3\) tail criterion is
\(3\beta>d-3\). Thus the argument is automatic in dimension three for
every positive \(\beta\), but does not automatically extend to dimension
four at \(\alpha=1/5\).

**Scope:** this verifies the interpolation and tail exponents only. It does
not establish the uniform profile tails, pressure gauge, negative-Sobolev
time derivative, relative-periodic matching, mild-solution class, or
singular-norm transfer. Those remain separate hypotheses in the parent
conditional lemma.
