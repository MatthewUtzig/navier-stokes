# Axisymmetric strain-amplification audit: the integrated-strain threshold

**Date:** 2026-12-06  
**Status:** proved scalar lemma; PDE application remains open.

## Lemma (integrable strain gives finite scalar amplification)

Let $M:[0,T)\to[0,\infty)$ be absolutely continuous and suppose
\[
M'(t)\le 2a(t)M(t)\quad\text{for a.e. }t\in[0,T),
\]
where $a\ge0$ and $a\in L^1(0,T)$. Then
\[
M(t)\le M(0)\exp\!\left(2\int_0^t a(s)\,ds\right)
\le M(0)e^{2\|a\|_{L^1(0,T)}}.
\]
This is the integrating-factor form of Gronwall's inequality. In particular, this scalar amplification channel cannot make a finite initial $M$ diverge at $T$ when the controlling strain envelope is time-integrable.

For the equality $M'=2aM$ with $M(0)>0$, the exact solution is
\[
M(t)=M(0)\exp\!\left(2\int_0^t a(s)\,ds\right).
\]
Thus this equality model diverges precisely when the accumulated nonnegative strain integral diverges.

## Power-law threshold

For $a(t)=c(T-t)^{-\beta}$ with $c>0$:

- $\beta<1$: $\int_0^T a(t)\,dt<\infty$, so the equality model has finite amplification.
- $\beta=1$: $M(t)=M(0)(T/(T-t))^{2c}$, a power-law divergence.
- $\beta>1$: the equality model grows like $\exp(C(T-t)^{1-\beta})$ for a positive constant $C$.

This is a threshold for the scalar comparison model, not a Navier--Stokes blow-up criterion.

## Exact rational regression

The piecewise-constant test profile uses slabs
\[
(\Delta t_j,a_j)\in\left\{
(1/3,2/5),(1/7,3/4),(0,9/10)
\right\}.
\]
Its accumulated exponent is
\[
2\sum_j\Delta t_j a_j=\frac{101}{210}.
\]
The zero-duration slab contributes exactly zero. The test also checks the integrability threshold for representative rational exponents.

## PDE boundary: what this does not prove

The calculation does **not** establish a Navier--Stokes strain lower bound, a closed evolution inequality for a PDE norm, a dynamically invariant axisymmetric-swirl class, or finite-time singularity. A PDE blow-up argument would still need a quantity $M$ tied to the actual solution and a justified lower-growth mechanism (or another mechanism forcing loss of regularity), while accounting for pressure, transport, diffusion, geometry, and boundary terms.

Conversely, if the available PDE estimate is only $M'\le2aM$ with $a\in L^1$, it is a regularity/obstruction estimate for this channel, not evidence of blow-up.

## Reproduction

Run:
```sh
python3 research/check_axisymmetric_strain_integrability_obstruction_20261206.py
```
