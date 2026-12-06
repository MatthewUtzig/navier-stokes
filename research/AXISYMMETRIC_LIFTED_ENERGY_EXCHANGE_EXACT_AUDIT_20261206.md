# Exact audit of the axisymmetric five-dimensional energy exchange

Date: 2026-12-06 UTC

Status: exact pointwise algebraic identities for smooth axisymmetric fields,
plus conditional integration-by-parts energy equality. This is not a new
regularity theorem or a blow-up construction.

## Lifted variables

For an axisymmetric velocity with swirl, write
```
xi = u^theta/r,   eta = omega^theta/r,   phi = psi/r^2,
u^r = -r phi_z,   u^z = 2 phi + r phi_r,
a = u^r/r = -phi_z.
```
Lift to `X' in R^4, z in R`, with `r=|X'|`, and set
```
V = (a X', u^z),   div_5 V = 2a,   -Delta_5 phi = eta.
```
The lifted equations are
```
partial_t xi + div_5(V xi) = nu Delta_5 xi,
partial_t eta + V.grad_5 eta = partial_z(xi^2) + nu Delta_5 eta.
```

## Exact transport cancellation

Using the streamfunction formulas,
```
V.grad_5(phi)
  = u^r phi_r + u^z phi_z
  = -r phi_z phi_r + (2 phi + r phi_r) phi_z
  = 2 phi phi_z.
```
Since `div_5 V = -2 phi_z`,
```
V.grad_5(phi) + phi div_5(V) = 0
```
pointwise. Therefore the apparent transport remainder in the eta/phi
energy pairing is identically zero, not an uncontrolled source.

## Exact radial energy flux identities

The meridional velocity satisfies
```
r[(u^r)^2+(u^z)^2] - r^3[(phi_r)^2+(phi_z)^2]
    = 2 partial_r(r^2 phi^2).
```
For the swirl velocity `u^theta=r xi`,
```
r[(partial_r u^theta)^2+(partial_z u^theta)^2+(u^theta/r)^2]
    - r^3[(xi_r)^2+(xi_z)^2]
    = partial_r(r^2 xi^2).
```
If the corresponding boundary fluxes vanish at the axis and infinity, these
identities identify the lifted kinetic energy and viscous dissipation with
the ordinary three-dimensional quantities.

With `|S^3|=2 pi^2` and the three-dimensional angular factor `2 pi`, the
combined lifted energy is `pi` times the usual 3D kinetic energy:
```
1/2 (||xi||_{L2(R5)}^2 + ||grad_5 phi||_{L2(R5)}^2)
    = pi * [1/2 ||u||_{L2(R3)}^2].
```
The corresponding lifted dissipation is likewise `pi` times
`nu ||grad u||_2^2`. Thus the combined lifted balance is exactly the
standard Navier--Stokes kinetic-energy equality in different variables.

## Reproducible exact check

Run:
```bash
python3 -B research/check_axisymmetric_lifted_energy_identities_exact.py
```
The checker uses rational-coefficient bivariate polynomials and exact
`Fraction` arithmetic to verify the pointwise cancellation and both radial
flux identities on several nontrivial profiles. It checks algebra only;
the boundary decay and integration-by-parts hypotheses remain analytical
obligations.

## Research consequence

This removes a false source of apparent energy production: radial strain and
swirl exchange energy internally, while total kinetic energy remains governed
by the standard energy law. A blow-up route must therefore concentrate
higher derivatives, vorticity, or critical norms while respecting bounded
kinetic energy. The lifted identity itself does not provide that concentration
mechanism.
