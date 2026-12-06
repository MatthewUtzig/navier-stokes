# Nonzero-swirl compact initial data with bounded energy/enstrophy and large eta endpoint norm

Date: 2026-12-06 UTC

Status: exact kinematic construction and scaling obstruction in the
axisymmetric-with-swirl class. It is not a Navier--Stokes blow-up example.

## Construction

Choose nonzero smooth compactly supported functions
`phi_0(X',z)` and `xi_0(X',z)` on `R^4 x R`, both radial in
`X' in R^4`. Let `r=|X'|`. Define
```
u^r_0 = -r partial_z phi_0,
u^z_0 = 2 phi_0 + r partial_r phi_0,
u^theta_0 = r xi_0.
```
The meridional part is divergence-free because
`partial_r(r u^r_0) + r partial_z u^z_0 = 0`. The swirl part does not
contribute to divergence for an axisymmetric field. All components are
smooth at the axis and compactly supported.

The lifted meridional vorticity is
```
eta_0 = omega^theta_0/r = -Delta_5 phi_0.
```
The swirl scalar is `xi_0=u^theta_0/r`, and is nonzero by construction.

## Concentration scaling

For `0<epsilon<1`, set
```
phi_epsilon(X) = epsilon^(-1/2) phi_0(X/epsilon),
xi_epsilon(X)  = epsilon^(-3/2) xi_0(X/epsilon).
```
Then
```
u^r_epsilon, u^z_epsilon, u^theta_epsilon
    scale as epsilon^(-1/2) in amplitude,

eta_epsilon(X) = epsilon^(-5/2) eta_0(X/epsilon).
```
Each velocity is smooth, compactly supported, axisymmetric,
divergence-free, and has nonzero swirl.

## Energy and enstrophy

Three-dimensional volume scales as `epsilon^3`; the lifted
five-dimensional measure scales as `epsilon^5`. Hence:
```
||u_epsilon||_L2(R3)^2                 ~ epsilon^2,
||omega^theta_epsilon||_L2(R3)^2       ~ 1,
||xi_epsilon||_L2(R5)^2                ~ epsilon^2,
||grad_5 xi_epsilon||_L2(R5)^2         ~ 1,
||eta_epsilon||_L2(R5)^2               ~ 1,
||eta_epsilon||_L^(5,1)(R5)            ~ epsilon^(-3/2).
```
For the swirl contribution, the standard radial integration-by-parts
identity (with vanishing axis/infinity boundary flux) is
```
integral r[(partial_z u^theta)^2
          +(partial_r u^theta + u^theta/r)^2] dr dz
    = integral r^3[(partial_r xi)^2+(partial_z xi)^2] dr dz.
```
Thus the swirl enstrophy is bounded as well. The meridional enstrophy is
equivalent, up to the angular constant, to `||eta||_L2(R5)^2`.

The family therefore has nonzero swirl, kinetic energy tending to zero,
bounded total enstrophy, and an unbounded `L^(5,1)` norm of `eta`.
This rules out a uniform static estimate of that endpoint Lorentz norm from
kinetic energy and enstrophy alone, even within the smooth compactly
supported axisymmetric-with-swirl initial-data class.

## Interpretation and limitation

This is an initial-data concentration sequence, not one solution trajectory.
It does not show that the large endpoint norm persists under Navier--Stokes
evolution, nor that it causes blow-up. The scaling is deliberately
subcritical in the velocity amplitude: diffusion and the coupled swirl source
must be analyzed dynamically. The useful next problem is to determine whether
the `partial_z(xi^2)` source can sustain or amplify the concentrated eta
profile over the parabolic time scale `epsilon^2`.

## Exact checker

Run:
```bash
python3 -B research/check_axisymmetric_nonzero_swirl_concentration.py
```
The script verifies divergence/vorticity formulas and scaling exponents using
rational polynomial arithmetic. It does not solve the PDE or verify boundary
decay for a solution.
