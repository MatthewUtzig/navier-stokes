# Mean-free fixed-cell DSS contraction: spectral-gap recurrence defect

**Date:** 2026-12-06  
**Status:** conditional analytic estimate; not a profile-existence or blow-up theorem.  
**Scope:** smooth divergence-free solutions on the fixed unit three-torus.

## 1. Equation and mean mode

Let q(s,z) be a smooth periodic divergence-free solution of
```
q_s + (1/2) q + ell(s)^(-1) (q·∇)q
  = -ell(s)^(-1) ∇pi + nu ell(s)^(-2) Δq,
ell(s) = L exp(s/2),  nu,L>0.
```
Write q_bar(s)=integral_{T^3}q(s,z) dz and q_perp=q-q_bar. Integrating the equation over the torus gives
```
q_bar' + q_bar/2 = 0,
```
since the transport, pressure-gradient, and Laplacian terms have zero spatial mean. Thus mean-free data remain mean-free. The decomposition is L2-orthogonal.

## 2. Mean-free spectral-gap contraction

For mean-free q, the Fourier convention exp(2 pi i n·z) gives the first eigenvalue 4 pi^2. The energy identity is
```
(1/2) d/ds ||q||_2^2 + (1/2)||q||_2^2
  + nu ell(s)^(-2)||∇q||_2^2 = 0.
```
Poincare's inequality therefore yields
```
d/ds ||q||_2^2
 + [1 + 8 pi^2 nu L^(-2) exp(-s)] ||q||_2^2 <= 0.
```
Integrating from s to s+T and taking square roots,
```
||q_perp(s+T)||_2
 <= exp(-T/2 - kappa(s)(1-exp(-T))) ||q_perp(s)||_2,
kappa(s)=4 pi^2 nu L^(-2) exp(-s).
```
The extra gain is strictly positive for every finite s and T>0, but decays as s tends to infinity. It is not a uniform late-time spectral gap.

For general data, the exact mean evolution and orthogonality give
```
||q(s+T)||_2^2
 <= exp(-T)||q_bar(s)||_2^2
  + exp(-T-2 kappa(s)(1-exp(-T)))||q_perp(s)||_2^2.
```
This formula prevents incorrectly applying the mean-free gain to the spatial mean.

## 3. Recurrence defect

Let R be an orthogonal symmetry that acts isometrically on the torus and on vector values. On the unit cubic torus, it is sufficient to require R in O(3,Z), i.e. a signed permutation matrix; an arbitrary element of O(3) does not generally descend to a symmetry of the fixed torus. Define
```
delta_T(s)=||q(s+T)-R q(s,R^{-1}·)||_2.
```
For mean-free q, norm preservation and reverse triangle imply
```
delta_T(s) >= [1-exp(-T/2-kappa(s)(1-exp(-T)))] ||q(s)||_2.
```
A rational lower bound follows from exp(-x)<=1/(1+x) and
1-exp(-T)>=T/(T+1):
```
delta_T(s) >= [1 - 1/((1+T/2)(1+kappa(s)T/(T+1)))] ||q(s)||_2.
```
For T>0 and kappa(s)>0, this is strictly stronger than the universal rational factor T/(T+2). As kappa tends to zero it converges exactly to T/(T+2).

## 4. Exact-rational regression

The companion script `check_dss_fixed_cell_spectral_gap_20261206.py` checks the rational comparison, strict gain, zero-gap limit, and monotonicity in kappa using Python Fraction arithmetic. It does not numerically approximate the PDE or certify a profile.

## 5. Limitations and required bridge

This is a conditional estimate for the stated smooth fixed-cell periodic equation only. It does **not** establish that a backward DSS profile on R^3 induces such a periodic fixed-cell field. In particular, a valid application must prove the exact coordinate pullback, periodicity/lattice invariance, mean condition, recurrence norm control, and compatibility of the transformed energy identity. The estimate alone gives no critical-L3 bound, no H1 blow-up obstruction, no profile existence, and no conclusion about the unforced blow-up claim.

The next useful test is to derive the exact pullback for a concrete candidate profile and verify each hypothesis before invoking this recurrence estimate.
