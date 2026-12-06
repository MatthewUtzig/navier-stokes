# Realization of the strong-L5 endpoint obstruction by finite-energy axisymmetric initial data

Date: 2026-12-06 UTC

This addendum strengthens the interpretation of `AXISYMMETRIC_LIFTED_STRAIN_L5_ENDPOINT_OBSTRUCTION_20261206_GPT62.md`. The counterexample family is not merely an arbitrary scalar test family: each cutoff member can be realized as the rescaled meridional vorticity of a smooth, finite-energy, divergence-free axisymmetric initial velocity with zero swirl.

## Construction

Let \(\eta_\varepsilon\in C_c^\infty(\mathbb R^5)\) be the axisymmetric family from the endpoint obstruction, invariant under rotations of \(x'\in\mathbb R^4\). Define
\[
\phi_\varepsilon=(-\Delta_5)^{-1}\eta_\varepsilon,
\qquad
u^r_\varepsilon=-r\partial_z\phi_\varepsilon,
\qquad
u^z_\varepsilon=2\phi_\varepsilon+r\partial_r\phi_\varepsilon,
\qquad
u^\theta_\varepsilon=0.
\]
The cylindrical divergence vanishes:
\[
\frac1r\partial_r(ru^r_\varepsilon)+\partial_z u^z_\varepsilon=0.
\]
The streamfunction is \(\psi_\varepsilon=r^2\phi_\varepsilon\), so the standard axisymmetric vorticity identity gives
\[
\frac{\omega^\theta_\varepsilon}{r}
=-\Delta_5\phi_\varepsilon
=\eta_\varepsilon.
\]
Because \(\eta_\varepsilon\) is smooth and compactly supported, \(\phi_\varepsilon\) is smooth. At infinity \(\nabla_5\phi_\varepsilon=O(|X|^{-4})\), hence \(\nabla_5\phi_\varepsilon\in L^2(\mathbb R^5)\). More strongly, the family has a uniform energy bound. With \(q=10/7\),
\[
\|\eta_\varepsilon\|_q^q
\lesssim 1+\int_{2\varepsilon}^{R_0}
R^{4-q}(\log(e/R))^{-q/2}\,dR\le C,
\]
since \(4-q=18/7>-1\). The homogeneous Sobolev inequality in \(\mathbb R^5\), \(\|\phi\|_{10/3}\le C\|\nabla\phi\|_2\), and \(-\Delta_5\phi_\varepsilon=\eta_\varepsilon\) imply
\[
\|\nabla_5\phi_\varepsilon\|_2^2
=\int\eta_\varepsilon\phi_\varepsilon
\le \|\eta_\varepsilon\|_{10/7}
\|\phi_\varepsilon\|_{10/3}
\le C\|\nabla_5\phi_\varepsilon\|_2.
\]
Thus \(\|\nabla_5\phi_\varepsilon\|_2\le C\) uniformly in \(\varepsilon\). The lifted/physical energy identity
\[
\int_{\mathbb R^5}|\nabla_5\phi_\varepsilon|^2dX
=\pi\int_{\mathbb R^3}|u_\varepsilon|^2dx
\]
By this identity, the physical kinetic energy is uniformly bounded in \(\varepsilon\).

The radial strain at the origin is
\[
a_\varepsilon(0)=-\partial_z\phi_\varepsilon(0)
=-\partial_z(-\Delta_5)^{-1}\eta_\varepsilon(0).
\]
The aligned-sign kernel calculation in the preceding note shows \(|a_\varepsilon(0)|\to\infty\), while \(\|\eta_\varepsilon\|_{L^5(\mathbb R^5)}\) stays uniformly bounded.

## Precise conclusion

There is no uniform estimate of the instantaneous radial strain \(\|u^r/r\|_\infty\) by the combination of kinetic energy and the strong \(L^5(\mathbb R^5)\) norm of \(\omega^\theta/r\): this family has uniformly bounded kinetic energy and uniformly bounded lifted \(L^5\) norm, while \(\|u^r/r\|_\infty\) diverges. Every member is smooth, divergence-free, axisymmetric, finite-energy, and has zero swirl.

This still does **not** produce a Navier--Stokes singularity. It is an initial-data obstruction to a proposed elliptic estimate. The nonlinear evolution may impose additional time-integrated constraints, and the Lorentz endpoint \(L^{5,1}\) remains a sufficient condition for the potential bound.
