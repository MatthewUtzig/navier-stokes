# No-go theorem for algebraic Lorentzian swirl-core family under uniform radial strain

**Question.** Does allowing a free algebraic tail exponent repair the one-parameter core ansatz?

Take
\[
f(r,t)=c r(r^2+a(t)^2)^{-q},\qquad q>0,
\quad u_r=-\frac{\sigma(t)}2r.
\]
The swirl equation is
\[
\partial_t f+u_r\partial_r f+\frac{u_r}{r}f
=\nu\left(f_{rr}+r^{-1}f_r-r^{-2}f\right).
\]

Set x=r^2 and D=x+a^2. Direct differentiation gives
\[
\mathrm{LHS}=-cr[\sigma(a^2+(1-q)x)+2qa\dot a]D^{-q-1},
\]
and
\[
\Delta_{\rm swirl}f=4qcr[(q-1)x-2a^2]D^{-q-2}.
\]
After multiplying the PDE residual by D^(q+2)/(cr), exact cancellation for all x>0 requires the polynomial identity
\[
-[A_0+A_1x](x+a^2)-4\nu q[(q-1)x-2a^2]=0,
\]
where A_0=\sigma a^2+2qa\dot a and A_1=\sigma(1-q).

The coefficients are:
- x^2: -A_1;
- x: -A_0-A_1a^2-4\nu q(q-1);
- 1: -A_0a^2+8\nu q a^2.

If sigma is nonzero, the x^2 coefficient forces q=1. The x coefficient then forces A_0=0, while the constant coefficient is 8 nu a^2>0: contradiction.

If sigma=0, the x coefficient gives A_0=-4 nu q(q-1). Substitution into the constant coefficient gives 4 nu q(q+1)a^2>0: contradiction for every q>0.

**Theorem (ansatz-level obstruction).** For a>0, nu>0, q>0, and c nonzero, no time laws a(t), sigma(t) make this algebraic one-parameter family an exact solution of the axisymmetric swirl equation at all radii.

This is stronger than the q=1 calculation, but still only excludes this separable radial family under spatially uniform radial strain. It does not exclude general axisymmetric Navier–Stokes solutions, z-dependent core profiles, nonuniform strain, or additional shape degrees of freedom.

## Next constructive target
Replace the single scale a(t) by a profile with at least one independent shape mode, then solve the residual equation as a radial eigenprofile problem. The exact residual above supplies a benchmark for any proposed ansatz and prevents false positives from dimensional balancing alone.
