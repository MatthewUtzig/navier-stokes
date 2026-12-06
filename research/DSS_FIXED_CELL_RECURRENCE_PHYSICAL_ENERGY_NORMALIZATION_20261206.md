# Physical-time interpretation of the fixed-cell DSS recurrence defect

**Date:** 2026-12-06  
**Status:** exact coordinate/energy identity plus a conditional mean-free estimate; not a blow-up or regularity theorem.  
**Parent:** `DSS_FIXED_CELL_MEAN_FREE_SPECTRAL_GAP_RECURRENCE_20261206.md`.

## 1. Fixed-cell pullback

Let a smooth unforced solution be periodic on the physical torus
`T_L^3 = R^3/(L Z)^3`. Set
```
tau=T-t,  s=-log(tau/T),  y=x/sqrt(tau),
u(t,x)=tau^(-1/2) W(s,y),  p(t,x)=tau^(-1) P(s,y),
ell(s)=(L/sqrt(T)) exp(s/2),  z=y/ell(s)=x/L,
q(s,z)=W(s,ell(s)z),  r(s,z)=exp(s/2)q(s,z).
```
Then `r(s,z)=sqrt(T) u(t,Lz)`. The fixed-cell equation for q is
```
q_s + q/2 + ell^(-1)(q·∇)q
  = -ell^(-1)∇pi + nu ell^(-2) Δq.
```
Multiplying by exp(s/2) and using the pressure normalization `Pi=exp(s)pi` gives
```
r_s + alpha0 exp(-s)(r·∇)r
  = -alpha0 exp(-s)∇Pi + beta0 exp(-s)Δr,
alpha0=sqrt(T)/L,  beta0=nu T/L^2.
```
The pressure factor is required for the nonlinear and pressure coefficients to agree.

## 2. Slow physical time

Define `theta=1-exp(-s)=t/T`. Since `dtheta/ds=exp(-s)`, division by `exp(-s)` gives
```
r_theta + alpha0(r·∇)r
  = -alpha0∇Pi + beta0 Δr.
```
With `t_hat=alpha0 theta`, this is standard constant-viscosity Navier–Stokes on the unit torus:
```
r_t_hat + (r·∇)r = -∇Pi + nu_hat Δr,
nu_hat=beta0/alpha0=nu sqrt(T)/L.
```
Thus the exponentially decaying coefficients in similarity time are exactly a time reparameterization of the original periodic physical flow. They do not create a new asymptotic Euler regime.

## 3. Mean-free contraction in physical normalization

For mean-free r, the first unit-torus eigenvalue is 4 pi^2. The standard energy identity in `t_hat` and Poincare yield
```
||r(t_hat+Delta)||_2
  <= exp(-4 pi^2 nu_hat Delta)||r(t_hat)||_2.
```
For a similarity-time interval T_s>0 beginning at s, the corresponding slow-time increment is
```
Delta t_hat = (sqrt(T)/L) exp(-s)(1-exp(-T_s)).
```
Therefore
```
||r(s+T_s)||_2
 <= exp(-4 pi^2 nu T/L^2 exp(-s)(1-exp(-T_s))) ||r(s)||_2.
```
This is exactly the mean-free spectral-gap factor from the q-variable estimate after removing the trivial similarity damping.

For arbitrary data, the physical kinetic energy is nonincreasing:
```
||r(s+T_s)||_2 <= ||r(s)||_2.
```
Consequently, for any torus isometry R and the DSS-scaled recurrence comparison,
```
||r(s+T_s)-exp(T_s/2) Rr(s)||_2
 >= (exp(T_s/2)-1)||r(s)||_2.
```
For mean-free data the stronger bound is
```
||r(s+T_s)-exp(T_s/2) Rr(s)||_2
 >= [exp(T_s/2)-exp(-kappa(s)(1-exp(-T_s)))]||r(s)||_2,
kappa(s)=4 pi^2 nu T/L^2 exp(-s).
```
This is a physical-energy restatement of the fixed-cell recurrence defect, not an independent obstruction to a Euclidean DSS profile.

## 4. Consequence for proof audits

A proposed argument must not count the fixed-cell damping and the physical energy inequality as two independent sources of coercivity: they are the same identity in different time/velocity variables. In particular:
- the mean-free spectral-gap gain is ordinary periodic Poincare dissipation;
- it is not uniform as s tends to infinity in similarity time;
- a Euclidean backward DSS profile has not thereby been shown to induce a periodic physical-torus solution;
- any use of the recurrence defect must first establish the exact moving-lattice/fixed-cell pullback and all periodicity, pressure, mean, and boundary hypotheses.

This note clarifies the bookkeeping and blocks double-counting. It proves neither global regularity nor finite-time blow-up.
