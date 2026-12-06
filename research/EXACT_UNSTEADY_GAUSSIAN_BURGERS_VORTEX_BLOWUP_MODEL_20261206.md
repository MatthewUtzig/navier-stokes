# Exact unsteady Gaussian Burgers-vortex blow-up model

**Date:** 2026-12-06
**Status:** exact smooth Navier–Stokes solution for t<T in an infinite-energy class; not a finite-energy blow-up construction.
**Purpose:** replace the rational potential-vortex core balance with a Gaussian profile that satisfies the full radial vorticity equation at every radius.

## 1. Ansatz

Let \(\tau=T-t\), choose \(\kappa>1\), and set
\[
\alpha(t)=\frac{\kappa}{\tau},\qquad
a^2(t)=\frac{4\nu\tau}{\kappa-1}.
\]
In cylindrical coordinates define
\[
u_r=-\frac{\alpha r}{2},\qquad
u_z=\alpha z,\qquad
u_\theta(r,t)=\frac{\Gamma}{2\pi r}
\left(1-e^{-r^2/a^2(t)}\right).
\]
The axial vorticity is
\[
\omega_z(r,t)=\frac1r\partial_r(ru_\theta)
=\frac{\Gamma}{\pi a^2(t)}e^{-r^2/a^2(t)}.
\]
The swirl is smooth at r=0 and has circulation \(\Gamma\) at infinity.

## 2. Exact vorticity equation

For this axisymmetric, z-independent swirl component, the vorticity equation is
\[
\partial_t\omega_z+u_r\partial_r\omega_z-\alpha\omega_z
=\nu\left(\partial_{rr}\omega_z+\frac1r\partial_r\omega_z\right).
\]
Write \(x=a^2\) and \(A=\Gamma/(\pi x)\). Then
\[
\frac{x'}x=-\frac1\tau,\qquad
\frac{A'}A=\frac1\tau,\qquad
\alpha=\frac\kappa\tau.
\]
Consequently
\[
\frac{\partial_t\omega_z+u_r\partial_r\omega_z-\alpha\omega_z}
{\omega_z}
=-\frac{\kappa-1}{\tau}
+\frac{(\kappa-1)r^2}{x\tau},
\]
whereas
\[
\nu\frac{\partial_{rr}\omega_z+r^{-1}\partial_r\omega_z}{\omega_z}
=-\frac{4\nu}{x}+\frac{4\nu r^2}{x^2}.
\]
Both coefficients agree identically because \(x=4\nu\tau/(\kappa-1)\). This is an all-radii identity, not just a core-center balance.

## 3. Full velocity and pressure compatibility

The azimuthal momentum equation follows from the vorticity equation: the curl of its residual vanishes, so the residual can only be \(C(t)/r\); smoothness at the axis forces \(C(t)=0\).

The affine strain matrix is
\[
A_s(t)=\operatorname{diag}(-\alpha/2,-\alpha/2,\alpha).
\]
Its acceleration is \((A_s'+A_s^2)(x,y,z)\). Define
\[
C_r=-\alpha'/2+\alpha^2/4,\qquad
C_z=\alpha'+\alpha^2,
\]
and
\[
p(r,z,t)=\int_0^r\frac{u_\theta(s,t)^2}{s}\,ds
-\frac12(C_r r^2+C_z z^2).
\]
The radial pressure derivative balances the swirl's centripetal acceleration and the affine radial acceleration; the quadratic z-pressure balances the affine axial acceleration. The affine field is harmonic, so its viscous Laplacian vanishes. Thus the full velocity-pressure pair satisfies incompressible Navier–Stokes for every \(t<T\).

## 4. Blow-up rate and similarity profile

At the axis,
\[
\|\omega(t)\|_\infty
=\frac{\Gamma(\kappa-1)}{4\pi\nu(T-t)}.
\]
Hence the BKM time integral diverges logarithmically. The core radius obeys \(a(t)\asymp\sqrt{T-t}\), while the axial strain rate is \(\alpha(t)\asymp(T-t)^{-1}\).

In Leray variables \(y=x/\sqrt\tau\), the solution has a stationary profile
\[
W(y)=\left(-\frac\kappa2y_1,-\frac\kappa2y_2,\kappa y_3\right)
+\frac{\Gamma}{2\pi\rho}
\left(1-e^{-\frac{(\kappa-1)\rho^2}{4\nu}}\right)e_\theta,
\quad \rho=\sqrt{y_1^2+y_2^2}.
\]
The swirl part is smooth at the axis and decays like \(1/\rho\); the affine strain part grows linearly.

## 5. Why this is not a finite-energy counterexample

The affine strain grows linearly in space, so its kinetic energy on \(\mathbb R^3\) is infinite. The z-independent swirl also has infinite total energy on \(\mathbb R^3\), and its \(1/r\) tail has logarithmically divergent cross-sectional energy. The stationary similarity profile is therefore not in \(L^6\) and does not have \(\nabla W\in L^2\). It lies outside the finite-energy/profile hypotheses used in the Navier–Stokes regularity problem.

This model is nevertheless a useful exact inner-core benchmark: it identifies a Gaussian vorticity core, the strain law needed to shrink it, and the precise \((T-t)^{-1}\) vorticity rate. It also exposes the localization problem: the surrounding finite-energy flow must generate the \(\alpha(t)\sim1/(T-t)\) axial strain without importing an infinite-energy affine field.

## 6. Next mathematical gates

1. Replace the infinite straight tube by a finite-length, counter-rotating pair or closed vortex ring, cancelling the far-field circulation.
2. Localize the affine strain while preserving a lower bound on the strain across the shrinking core.
3. Compute the exact three-dimensional pressure and nonlocal error introduced by that localization.
4. Establish a finite-energy stability theorem for the localized core, or show that the Alpöge–Buckmaster profile theorem applies to a genuinely decaying profile.
5. Do not infer a Millennium-problem counterexample from this infinite-energy exact solution.

**Conclusion:** an exact unsteady Gaussian Burgers-vortex solution exists in an infinite-energy affine-strain class. The remaining challenge is self-generated, finite-energy localization of the strain and vortex tail.
