# Exact polynomial audit of the axisymmetric 5D streamfunction lift

Date: 2026-12-06 UTC
Status: exact algebraic regression for smooth polynomial streamfunctions; not a PDE existence result or blow-up proof.

## Purpose

The 5D lift is useful only if its transport and energy identities are exact. The existing pointwise derivation can be checked more strongly than by substituting random point values: choose arbitrary rational bivariate polynomials for the streamfunction and verify the resulting identities as polynomial identities, coefficient by coefficient.

## Definitions

For a polynomial streamfunction \(\phi(r,z)\), set
\[
u^r=-r\phi_z,\qquad u^z=2\phi+r\phi_r,
\qquad a=u^r/r=-\phi_z,
\]
and define the 5D radial lift \(V=(aX',u^z)\), with \(r=|X'|\) and \(X'\in\mathbb R^4\).

The exact identities to audit are
\[
u^r_r+u^r/r+u^z_z=0,
\qquad \operatorname{div}_5V=4a+ra_r+u^z_z=2a,
\]
\[
V\cdot\nabla_5\phi+\phi\operatorname{div}_5V=0,
\]
and
\[
r\big((u^r)^2+(u^z)^2\big)
-r^3\big(\phi_r^2+\phi_z^2\big)
=2\partial_r(r^2\phi^2).
\]

The last identity shows that the difference between the lifted meridional Dirichlet energy and the physical meridional kinetic energy is a radial boundary term. It vanishes only when the axis and infinity boundary traces justify it.

## Verification method

The accompanying checker represents bivariate polynomials by exact rational coefficients, differentiates and multiplies them algebraically, and compares all coefficients. It uses no floating-point arithmetic and does not infer an identity from a finite set of point samples.

## Scope and limitations

This is an exact algebraic regression of the streamfunction formulas. It does not establish:
- existence or regularity of a Navier–Stokes solution;
- vanishing of boundary terms for a particular solution;
- validity of the integrations by parts for weak solutions;
- a new coercive estimate or finite-time blowup.

The research value is narrower but important: it prevents a sign, dimension, or radial-weight error in the lifted formulation from contaminating later estimates.
