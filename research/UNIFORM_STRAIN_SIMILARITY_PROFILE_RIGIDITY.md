# No regular decaying similarity profile for constant critical radial-strain parameter

**Target:** test whether a general radial shape F can repair the algebraic-core obstruction.

Consider the axisymmetric swirl equation with prescribed affine radial strain
\[
\partial_t f-\frac{\sigma(t)}2r\partial_r f-\frac{\sigma(t)}2f
=\nu\left(f_{rr}+r^{-1}f_r-r^{-2}f\right).
\]
Take a shrinking core scale a'/a=-sigma and a self-similar form
\[
f(r,t)=a(t)^{-1}F(\rho),\qquad \rho=r/a(t),
\qquad \lambda=\sigma(t)a(t)^2/\nu>0
\]
with constant lambda. The amplitude a^-1 is the fixed-circulation scaling: if F(rho) has a C/rho tail, then f has a C/r tail independent of a.

Substitution gives the radial profile ODE
\[
F''+\frac1\rho F'-\frac{F}{\rho^2}
=\frac\lambda2(F+\rho F').
\]
Set F(rho)=rho G(rho). Then
\[
G''+\left(\frac3\rho-\frac{\lambda\rho}2\right)G'-\lambda G=0.
\]
Equivalently, the exact divergence form is
\[
\left(\rho^3e^{-\lambda\rho^2/4}G'\right)'
=\lambda\rho^3e^{-\lambda\rho^2/4}G.
\]

## Rigidity consequence

A smooth swirl field at the axis has F(rho)=b rho+O(rho^3), hence G(0)=b and G'(0)=0.

If b>0, continuity gives G>0 near zero. The divergence identity then shows that the weighted derivative is strictly increasing from zero for as long as G remains positive. Thus G'>0, so G cannot reach zero; it is strictly increasing on (0,infinity). In particular it cannot satisfy G(rho)~C/rho^2 (the fixed-circulation F~C/rho tail), nor any decay to zero.

The same conclusion with signs reversed holds for b<0. If b=0, regular ODE uniqueness gives G identically zero. Therefore there is no nontrivial smooth-at-axis profile with a decaying fixed-circulation tail for this constant-lambda, uniform-strain similarity ansatz.

**Scope:** this excludes a broad class of radial similarity shapes, not just Lorentzian cores. It does not exclude time-dependent lambda, nonuniform strain, axial dependence, non-self-similar dynamics, or general Navier–Stokes blow-up. The affine strain is prescribed and infinite-energy; it is a local model, not a global solution.

## Proof obligations for any extension
1. Allow lambda to vary with similarity time and determine whether the integrating-factor monotonicity survives.
2. Add axial dependence and derive the coupled swirl/strain equations.
3. Determine whether a nonuniform radial strain can change the sign structure without violating incompressibility or finite-energy matching.
4. Keep all pressure, cutoff, and outer-matching residuals explicit.
