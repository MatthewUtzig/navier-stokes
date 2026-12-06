# Mean-free DSS contraction: sharpened recurrence defect

**Date:** 2026-12-06  
**Status:** conditional analytic estimate for the exact smooth fixed-cell pullback; not a profile-existence or blow-up theorem.  
**Parent:** `FIXED_CELL_DSS_ENERGY_RIGIDITY.md`.

## 1. Setting

Let `q(s,z)` be a smooth divergence-free solution on the unit three-torus of
```
q_s + (1/2) q + ell(s)^(-1) (q·∇)q
  = -ell(s)^(-1) ∇pi + nu ell(s)^(-2) Δq,
ell(s) = L exp(s/2).
```
Write `q_bar(s) = ∫_{T^3} q(s,z) dz` and `q_perp=q-q_bar`. The mean satisfies
`q_bar' + q_bar/2=0`, because the mean of the divergence-free transport, pressure gradient, and Laplacian terms vanishes. Thus mean-free data remain mean-free.

## 2. Spectral-gap energy inequality

The L2 energy identity is
```
(1/2) d/ds ||q||_2^2 + (1/2)||q||_2^2
  + nu ell(s)^(-2)||∇q||_2^2 = 0.
```
For mean-free q, the first nonzero eigenvalue of `-Δ` on the unit torus with Fourier convention `exp(2π i n·z)` is `4π²`. Hence
`||∇q||_2² ≥ 4π² ||q||_2²`, and
```
d/ds ||q||_2²
 + [1 + 8π² nu L^(-2) exp(-s)] ||q||_2² ≤ 0.
```
Integrating from s to s+T and taking square roots gives
```
||q(s+T)||_2
 ≤ exp(-T/2 - κ(s)(1-exp(-T))) ||q(s)||_2,
κ(s) = 4π² nu L^(-2) exp(-s).
```
This is strictly stronger than the universal damping estimate. It is not uniform in late similarity time: κ(s) tends to zero as s tends to infinity.

## 3. Sharpened recurrence obstruction

Let R be an orthogonal spatial action, acting on vector values as well, and define
`δ_T(s)=||q(s+T)-R q(s,R^{-1}·)||_2`. Since R preserves the L2 norm, reverse triangle gives
```
δ_T(s) ≥ [1-exp(-T/2-κ(s)(1-exp(-T)))] ||q(s)||_2.
```
For a fully rational lower bound, use `exp(-x) ≤ 1/(1+x)` for x≥0 twice:
```
exp(-T/2) ≤ 1/(1+T/2),
exp(-κ(1-exp(-T))) ≤ 1/(1+κ T/(T+1)).
```
Therefore
```
δ_T(s) ≥ [1 - 1/((1+T/2)(1+κ(s) T/(T+1)))] ||q(s)||_2.
```
For every T>0 and κ(s)>0 the bracket is positive and strictly exceeds the earlier universal rational factor `T/(T+2)`. The exact exponential bound is sharper still.

## 4. Mean/fluctuation decomposition

For general data, the mean and mean-free parts are L2-orthogonal. The mean contracts exactly by `exp(-T/2)`; the mean-free part contracts by the stronger factor above. Consequently
```
||q(s+T)||_2²
 ≤ exp(-T)||q_bar(s)||²
 + exp(-T-2κ(s)(1-exp(-T)))||q_perp(s)||².
```
This decomposition identifies precisely where the extra spectral-gap gain comes from. It does not justify applying the mean-free estimate to a profile with nonzero spatial mean.

## 5. Interpretation and limitations

- This strengthens only the conditional fixed-cell energy lemma.
- It does not show that an R³ backward DSS profile induces a periodic fixed-cell field.
- It does not apply to the expanding similarity lattice unless the exact coordinate pullback and periodicity hypotheses are proved.
- The gain decays as `exp(-s)`; it cannot by itself rule out asymptotic recurrence as `s→∞`.
- No conclusion about critical L3, H1 blow-up, or the Alpöge–Buckmaster certificate follows without additional hypotheses.

The most useful next step is to test whether a proposed periodic-profile construction has zero spatial mean and whether its actual recurrence norm controls this fixed-cell L2 norm. This note must not be cited as a contradiction to the unforced blow-up preprint absent that bridge.
