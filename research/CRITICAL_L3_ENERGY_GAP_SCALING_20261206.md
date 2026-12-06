# Critical L3 scaling versus the periodic energy estimate

**Date:** 2026-12-06  
**Status:** exact scaling audit and functional obstruction; not a solution construction or blow-up theorem.  
**Parent:** `DSS_PHYSICAL_SLOW_TIME_CONTRACTION_20261206.md`.

## 1. Critical norm under the moving-torus pullback

Let `τ=T-t`, `s=-log(τ/T)`, `y=x/sqrt(τ)`, and
`u(t,x)=τ^(-1/2)W(s,y)` on a physical torus of side length `L`. Its similarity period is
`ell(s)=(L/sqrt(T)) exp(s/2)`. Set `z=y/ell(s)=x/L`,
`q(s,z)=W(s,ell(s)z)`, and `r(s,z)=exp(s/2)q(s,z)=sqrt(T)u(t,Lz)`.

The three-dimensional critical norm is exactly
```
||u(t)||_{L3(T_L)} = (L/sqrt(T)) ||r(s)||_{L3(T_1)}.
```
Equivalently, `||W(s)||_{L3(T_ell)} = ell(s)||q(s)||_{L3(T_1)}`. Thus boundedness of the physical critical norm is equivalent to boundedness of `||r||_3), not `||q||_3) alone.

## 2. What the energy identity actually controls

The renormalized field satisfies ordinary periodic Navier–Stokes in slow time `theta=1-exp(-s)`. Its energy equality is
```
(1/2) d/dtheta ||r||_2^2
 + (nu T/L^2)||∇r||_2^2 = 0.
```
This controls the L2 norm and the time integral of the H1 seminorm squared. It does not provide a uniform-in-time H1 bound, and therefore does not directly control the critical L3 norm.

## 3. Sharp function-space obstruction to an energy-only L3 bound

Choose a nonzero smooth compactly supported divergence-free vector field `φ` in a ball in R3, and embed its rescalings into a small coordinate ball of the unit torus:
```
r_N(z) = N^(3/2) φ(N(z-z0)).
```
For all sufficiently large N, the support remains inside the coordinate chart. Exact change of variables gives
```
||r_N||_2 = ||φ||_2,
||r_N||_3 = N^(1/2)||φ||_3,
||∇r_N||_2 = N||∇φ||_2.
```
Hence bounded kinetic energy alone cannot bound the critical L3 norm, even within smooth divergence-free fields. The growing gradient is consistent with why the energy identity only controls its time integral.

This sequence is **not** asserted to be a Navier–Stokes trajectory or initial data producing blow-up. It is a functional obstruction: any regularity proof must use more than the energy bound and the mean-free L2 contraction.

## 4. Research consequence

The next decisive estimate must control a scale-critical quantity (for example L3, weak-L3 with an appropriate endpoint criterion, or a suitable critical Besov norm) using the nonlinear evolution, pressure structure, and dissipation. The fixed-cell spectral-gap lemma is not such an estimate.

## 5. Exact-scaling regression

Run `python3 -B -W error research/check_critical_l3_energy_gap_scaling.py`. The checker verifies the exponents for Lp and one derivative using rational arithmetic. It does not numerically construct φ and is not a PDE proof.
