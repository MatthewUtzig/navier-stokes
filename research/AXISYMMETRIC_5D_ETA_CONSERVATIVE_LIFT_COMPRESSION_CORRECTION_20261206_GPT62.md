# Axisymmetric 5D meridional-vorticity lift: conservative-form correction

Date: 2026-12-06 UTC  
Status: exact algebraic correction for smooth axisymmetric solutions; not a blow-up theorem.

## 1. Variables and advective equation

Let
\[
a=\frac{u^r}{r},\qquad \xi=\frac{u^\theta}{r},\qquad
\eta=\frac{\omega^\theta}{r},
\]
and lift the meridional velocity to \(\mathbb R^4\times\mathbb R\):
\[
V(X',z,t)=(a(r,z,t)X',u^z(r,z,t)),\qquad r=|X'|.
\]
The axisymmetric incompressibility condition is
\[
\partial_r u^r+\frac{u^r}{r}+\partial_z u^z=0.
\]
The standard advective quotient equation (for smooth solutions, away from the axis and then by regularity at the axis) is
\[
\partial_t\eta+V\cdot\nabla_5\eta
=\nu\Delta_5\eta+\partial_z(\xi^2).
\tag{1}
\]

## 2. Five-dimensional divergence

Since \(X'\in\mathbb R^4\),
\[
\begin{aligned}
\operatorname{div}_5 V
&=4a+r\partial_r a+\partial_z u^z\\
&=4a+(\partial_r u^r-a)+\partial_z u^z\\
&=3a+\partial_r u^r+\partial_z u^z\\
&=2a.
\end{aligned}
\tag{2}
\]
The penultimate equality uses \(r\partial_r(u^r/r)=\partial_r u^r-u^r/r\), and the last uses incompressibility.

## 3. Conservative form and the required compression term

Apply the product rule:
\[
\operatorname{div}_5(V\eta)
=V\cdot\nabla_5\eta+\eta\operatorname{div}_5V
=V\cdot\nabla_5\eta+2a\eta.
\]
Substituting into (1) gives the exact conservative equation
\[
\boxed{
\partial_t\eta+\operatorname{div}_5(V\eta)
=\nu\Delta_5\eta+\partial_z(\xi^2)+2a\eta.
}
\tag{3}
\]
Thus the conservative lift has a zeroth-order compression/dilation term \(+2a\eta\) on the right. Omitting it changes the equation unless \(a\eta=0\).

This correction is structurally parallel to the swirl quotient equation
\[
\partial_t\xi+\operatorname{div}_5(V\xi)=\nu\Delta_5\xi,
\]
whose conservative form already contains the effect of the compressible lift.

## 4. Scaling check

Under Navier–Stokes scaling,
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),
\]
we have \(a_\lambda=\lambda^2a\), \(\xi_\lambda=\lambda^2\xi\), and \(\eta_\lambda=\lambda^3\eta\). Each term in (1) and (3) scales as \(\lambda^5\):
- \(\partial_t\eta\);
- \(V\cdot\nabla_5\eta\) and \(\operatorname{div}_5(V\eta)\);
- \(\nu\Delta_5\eta\);
- \(\partial_z(\xi^2)\);
- \(2a\eta\).

The correction is dimensionally consistent.

## 5. Consequence for the energy identity

Multiplying (1) by \(\eta\) in the five-dimensional lifted measure, or equivalently multiplying (3) and integrating by parts, gives the same transport contribution:
\[
\int_{\mathbb R^5}\eta\,V\cdot\nabla_5\eta
=-\frac12\int_{\mathbb R^5}(\operatorname{div}_5V)\eta^2
=-\int_{\mathbb R^5}a\eta^2.
\]
Therefore the advective-form energy identity contains the strain contribution
\[
\frac12\frac{d}{dt}\|\eta\|_2^2
+\nu\|\nabla_5\eta\|_2^2
=\int\eta\,\partial_z(\xi^2)
+\int a\eta^2,
\tag{4}
\]
subject to smoothness, decay, and integrability sufficient for integration by parts. The same result follows from (3), because
\[
-\frac12\int(\operatorname{div}_5V)\eta^2
+\int 2a\eta^2
=-\int a\eta^2+2\int a\eta^2
=\int a\eta^2.
\]
This is a useful sign and coefficient check for any proposed coupled energy estimate.

## 6. Research significance and next gate

The source \(\partial_z(\xi^2)\) is not the only term in the conservative lift: the lift's compressibility also acts directly on \(\eta\). A proposed estimate for the time-integrated critical Lorentz norm of \(\eta\) must account for both terms and their signs.

This does not close the \(L_t^1L_X^{5,1}\) estimate and does not produce blow-up. It removes an algebraic ambiguity before attempting that difficult estimate.

**Verification status:** the product-rule identity and divergence calculation are exact. The accompanying checker tests the algebraic coefficient/sign identities with rational arithmetic; it is a regression check, not a PDE proof.
