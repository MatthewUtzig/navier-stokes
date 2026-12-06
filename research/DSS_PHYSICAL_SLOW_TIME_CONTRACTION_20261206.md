# Physical-time interpretation of mean-free DSS contraction

**Date:** 2026-12-06  
**Status:** exact renormalization identity plus conditional spectral-gap estimate; not a blow-up or global-regularity theorem.  
**Parent:** `DSS_MEAN_FREE_SPECTRAL_GAP_RECURRENCE_20261206.md` and `MOVING_TORUS_PHYSICAL_ENERGY_RENORMALIZATION.md`.

## 1. Remove the similarity damping

For the fixed-cell pullback equation
```
q_s + (1/2)q + L^(-1) exp(-s/2) (q·∇)q
 = -L^(-1) exp(-s/2) ∇π + ν L^(-2) exp(-s) Δq,
div q = 0,
```
set `r(s,z)=exp(s/2)q(s,z)` and `Π=exp(s)π`. Direct substitution gives
```
r_s + L^(-1) exp(-s) (r·∇)r
 = -L^(-1) exp(-s) ∇Π + ν L^(-2) exp(-s) Δr.
```
With slow time `θ=1-exp(-s)`, so `dθ/ds=exp(-s)`, this becomes the ordinary constant-coefficient periodic Navier–Stokes equation
```
r_θ + L^(-1)(r·∇)r
 = -L^(-1)∇Π + ν L^(-2)Δr.
```
Thus the `exp(-T/2)` contraction of q is exactly removed by the amplitude renormalization; it is not an independent physical decay mechanism.

## 2. Mean-free contraction in physical slow time

The spatial mean of r is constant. If `r_perp` is mean-free, Poincare on the unit torus gives
`||∇r_perp||_2² ≥ 4π²||r_perp||_2²`. The energy identity in θ therefore yields
```
||r_perp(θ+Δθ)||_2
 ≤ exp(-4π²ν L^(-2) Δθ) ||r_perp(θ)||_2.
```
For a similarity-time increment T>0,
`Δθ=exp(-s)(1-exp(-T))`, hence
```
||r_perp(s+T)||_2
 ≤ exp(-κ(s)(1-exp(-T))) ||r_perp(s)||_2,
κ(s)=4π²ν L^(-2) exp(-s).
```
For general data the orthogonal mean/fluctuation decomposition gives
```
||r(s+T)||_2²
 ≤ ||r_bar(s)||_2²
   + exp(-2κ(s)(1-exp(-T))) ||r_perp(s)||_2².
```

## 3. What this changes

- It identifies the mean-free gain in the q-variable as ordinary viscous Poincare decay over the physical slow-time interval.
- The universal `exp(-T/2)` factor in q cancels exactly against `r=exp(s/2)q`.
- The remaining mean-free decay is real viscosity, but its available slow-time interval shrinks like `exp(-s)`; the gain is not uniform as `s→∞`.
- The spatial mean is neutral in r and must not be treated as mean-free.
- This result applies to the smooth periodic fixed-cell equation and its exact renormalization. It does not transfer to an R³ DSS profile without a proved domain/periodicity bridge.

## 4. Exact-rational regression

Run `python3 -B -W error research/check_dss_physical_slow_time_contraction.py`. The checker verifies the rational slow-time interval and the exact cancellation of the artificial damping exponents. It does not numerically approximate exponentials and is not a PDE proof.
