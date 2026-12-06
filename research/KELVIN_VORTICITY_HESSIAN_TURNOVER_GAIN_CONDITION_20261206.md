# Necessary vorticity-Hessian amplification for a turnover-scale Kelvin gain

**Date:** 2026-12-06  
**Status:** conditional analytic consequence of the sharp small-loop Kelvin bound; not a cascade theorem.

## Setup

Let \(u\) be a smooth solution of the unforced incompressible Navier--Stokes equations with viscosity \(\nu>0\), and let \(\omega=\nabla\times u\). Consider a material circle \(C(t)\) that remains a planar circle (for example, the invariant symmetry plane of a smooth axisymmetric swirl solution). Write \(r(t)\) for its radius.

For such a circle, Stokes' theorem and \(\nabla\times\Delta u=\Delta\omega\) give
\[
\frac{d\Gamma}{dt}
=\nu\int_{D(t)}\Delta\omega_z\,dA.
\]
The angular cancellation in the planar boundary term yields the small-loop estimate
\[
\left|\frac{d\Gamma}{dt}\right|
\leq \pi\nu r(t)^2 H(t),
\qquad
H(t):=2\|D^2_{xy}\omega_z(t)\|_{L^\infty(D(t))}
+\|\partial_{zz}\omega_z(t)\|_{L^\infty(D(t))}.
\tag{1}
\]
The norms may be taken over a region containing the disk and the Taylor segment used in the boundary estimate. Smoothness suffices; no axisymmetry is needed for the instantaneous estimate itself.

## Turnover-scale consequence

Assume on \([t_0,t_0+\tau]\):
\[
r(t)\leq \Lambda R,\qquad
H(t)\leq H_*,\qquad
\tau\leq T\frac{R}{U},
\qquad
|\Gamma(t_0)|\geq\gamma UR,
\]
where \(R,U,\Lambda,T,\gamma>0\). Integrating (1) gives
\[
|\Gamma(t_0+\tau)-\Gamma(t_0)|
\leq \pi\nu\Lambda^2R^2H_*\tau.
\]
Consequently,
\[
\boxed{
\frac{|\Gamma(t_0+\tau)-\Gamma(t_0)|}{|\Gamma(t_0)|}
\leq
\frac{\pi\Lambda^2T}{\gamma}
\frac{\nu H_*R^2}{U^2}.
}
\tag{2}
\]
Define the dimensionless vorticity-Hessian parameter
\[
\mathfrak H:=\frac{\nu H_*R^2}{U^2}.
\]
If a proposed mechanism requires a relative Kelvin-circulation change of at least \(g>0\) over this turnover interval, then necessarily
\[
\boxed{
\mathfrak H\geq\frac{\gamma g}{\pi\Lambda^2T}.
}
\tag{3}
\]
Thus bounded scale-local geometry and nondegenerate circulation force a definite vorticity-Hessian amplification. The condition is on the actual solution over the actual material-loop interval, not on an assigned sequence of amplitudes.

## Smooth-data obstruction at small initial scales

For one fixed smooth initial datum, \(H_*\) is bounded on a sufficiently short compact time interval. If the characteristic velocity obeys the smooth-scale estimate \(U_R\asymp R\), then
\[
\mathfrak H_R
=\frac{\nu H_*R^2}{U_R^2}
=O(\nu H_*),
\]
which need not tend to zero from this estimate alone. If instead the relevant loop-circulation scale is the swirl increment \(U_R\asymp R^3\) from a profile with \(\omega_z\sim r^2\), then \(\mathfrak H_R=O(\nu H_*R^{-4})\); this parameter is large because the chosen circulation scale is much smaller than a generic \(O(R)\) velocity scale. In that case the estimate is not a useful smallness obstruction. This distinction prevents an incorrect universal claim based only on smoothness.

The robust conclusion is (2)--(3): a turnover-scale gain must be paid for by the dimensionless Hessian budget relative to the *actual* circulation velocity scale \(U\). Any cascade ansatz must state that scale and prove the Hessian bound or growth from the PDE.

## Relation to the high-Re Kelvin estimate

A separate bound from \(\|\Delta u\|_{L^\infty(C(t))}\leq D U/R^2\) gives a relative viscous Kelvin change \(O(\mathrm{Re}^{-1})\), with \(\mathrm{Re}=UR/\nu\). The Hessian estimate is complementary: it uses angular cancellation and tracks the vorticity curvature that controls the disk integral. Neither estimate controls nonlinear generation of the required Hessian, pressure feedback, loop deformation beyond the stated \(\Lambda\), or transfer to the next scale.

## Evidence and limitations

- This is an exact conditional estimate obtained by integrating the stated small-loop bound.
- It is not a new Navier--Stokes solution, a dynamical cascade, a BKM criterion, or a blow-up theorem.
- A useful next step is to derive an evolution inequality for \(H(t)\) along the same material tube, including pressure and commutator terms, and test whether the required lower bound (3) can coexist with the enstrophy and energy budgets.
- The case \(U_R\asymp R^3\) is explicitly a warning that the choice of circulation scale matters; it does not contradict the high-Re estimate, whose \(U\) has different scale meaning.
