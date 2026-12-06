# Compactly supported axisymmetric data with bounded energy/enstrophy and large eta Lorentz norm

Date: 2026-12-06 UTC

Status: exact kinematic construction and scaling obstruction. This is not a
Navier--Stokes blow-up example and makes no claim about the subsequent
evolution.

## 1. Streamfunction realization

Let `phi_0(X',z)` be any nonzero, smooth, compactly supported function on
`R^4 x R`, radial in `X'in R^4`, and not harmonic. Write
`r=|X'|` and define an axisymmetric meridional velocity in three dimensions
by
```
u_0^r(r,z) = -r partial_z phi_0(r,z),
u_0^z(r,z) = 2 phi_0(r,z) + r partial_r phi_0(r,z),
u_0^theta = 0.
```
The field is smooth at the axis and compactly supported. Direct calculation
gives
```
partial_r(r u_0^r) + r partial_z u_0^z = 0,
omega_0^theta = -r Delta_5 phi_0,
eta_0 := omega_0^theta/r = -Delta_5 phi_0.
```
Thus the lifted scalar is not an arbitrary radial test function: it is
realized as the rescaled azimuthal vorticity of an actual smooth,
compactly supported, divergence-free axisymmetric velocity.

## 2. Concentration family

For 0<epsilon<1 set
```
phi_epsilon(r,z) = epsilon^(-1/2)
                   phi_0(r/epsilon,z/epsilon).
```
The induced velocity and lifted vorticity satisfy
```
u_epsilon(x) = epsilon^(-1/2) u_0(x/epsilon),
eta_epsilon(X) = epsilon^(-5/2) eta_0(X/epsilon).
```
Every `u_epsilon` is smooth, compactly supported, axisymmetric,
divergence-free, and has finite kinetic energy.

## 3. Exact scaling consequences

The three-dimensional volume scales as `epsilon^3`; the lifted
five-dimensional volume scales as `epsilon^5`. Consequently,
```
||u_epsilon||_L2(R3)^2
    = epsilon^2 ||u_0||_L2(R3)^2,

||omega_epsilon||_L2(R3)^2
    = ||omega_0||_L2(R3)^2,

||eta_epsilon||_L2(R5)^2
    = ||eta_0||_L2(R5)^2,

||eta_epsilon||_L^(5,1)(R5)
    = epsilon^(-3/2) ||eta_0||_L^(5,1)(R5).
```
The Lorentz scaling follows from
`||f(. / epsilon)||_(L^(p,q)) = epsilon^(5/p)||f||_(L^(p,q))`.
Because `eta_0` is nonzero and smooth compactly supported, its
`L^(5,1)` norm is finite and strictly positive.

Therefore this admissible kinematic class contains data with kinetic energy
tending to zero, fixed enstrophy, and an arbitrarily large endpoint
`L^(5,1)` norm of the lifted `eta`. In particular, there is no uniform
static estimate of that endpoint norm in terms of kinetic energy and
enstrophy alone, even after imposing the axisymmetric divergence-free
streamfunction structure.

## 4. What this does not establish

- The data have zero swirl initially. The no-swirl evolution is globally
  regular; this sequence is not a blow-up construction.
- The sequence is not a single solution trajectory with growing
  `L^(5,1)` norm.
- The result does not rule out a time-integrated estimate using the coupled
  dynamics, additional norms, or structural cancellations.
- It does not invalidate the conditional endpoint potential estimate
  `||a||_infinity <= C ||eta||_(L^(5,1))`; it shows why energy and
  enstrophy alone cannot supply its right-hand side.

The next useful question is whether the swirl source
`partial_z(xi^2)` and the meridional transport can yield a time-integrated
concentration estimate that is unavailable from static energy/enstrophy
bounds.

## 5. Reproducible check

Run:
```bash
python3 -B research/check_axisymmetric_eta_compact_data_concentration.py
```
The checker verifies the streamfunction divergence/vorticity identities with
exact rational polynomial arithmetic and checks all scaling exponents using
`fractions.Fraction`. It does not numerically solve the PDE.
