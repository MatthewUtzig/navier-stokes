# Axisymmetric 5D swirl: the finite-p critical-strain threshold

Date: 2026-12-06 UTC

Status: conditional estimate derived from the exact smooth finite-p identity; not a regularity or blow-up theorem.

## 1. Starting point

For the five-dimensional lift `partial_t xi + div_5(V xi) = nu Delta_5 xi`, with `div_5 V = 2a` and `a = u^r/r`, the exact finite-p identity (for `2 <= p < infinity`, under sufficient smoothness and decay) is

`d/dt ||xi||_p^p + [4 nu (p-1)/p] ||grad(|xi|^(p/2))||_2^2 = -2(p-1) int a |xi|^p`.

Write `f = |xi|^(p/2)` and `a_- = max(-a,0)`. Then the production term is bounded by

`2(p-1) int a_- f^2`.

## 2. Critical five-dimensional Sobolev absorption

Let `S_5` denote a valid homogeneous Sobolev constant in

`||f||_(L^(10/3)(R^5)) <= S_5 ||grad f||_(L^2(R^5))`.

Hölder and Sobolev give

`int a_- f^2 <= ||a_-||_(L^(5/2)) ||f||_(L^(10/3))^2 <= S_5^2 ||a_-||_(L^(5/2)) ||grad f||_2^2`.

Consequently,

`d/dt ||xi||_p^p + (p-1)[4 nu/p - 2 S_5^2 ||a_-||_(5/2)] ||grad f||_2^2 <= 0`.

Thus this direct absorption closes only under the exponent-dependent sufficient condition

`S_5^2 ||a_-||_(L^(5/2)) < 2 nu/p`.

At `p=2`, this reduces to the previously recorded threshold `S_5^2 ||a_-||_(5/2) < nu`. For increasing p, the sufficient threshold decays like `1/p`.

## 3. Consequence and correction of scope

The `p=2` critical absorption estimate is a legitimate conditional L2 dissipation barrier. It must not be described as a uniform-in-p barrier: this particular Sobolev/Hölder argument loses its absorption margin as `p -> infinity` unless the negative-strain norm has additional smallness that scales with p (or a different estimate improves the p-dependence).

The exact finite-p production identity remains valid and its production coefficient after division by the dissipation coefficient is scale-independent in p. That fact alone does **not** make the critical L^(5/2) absorption threshold scale-independent. These are distinct statements.

## 4. What this does not establish

- It does not show that `a_-` has the required critical norm along a Navier–Stokes trajectory.
- It does not show that the threshold holds for all p.
- It does not imply an L-infinity estimate by sending p to infinity.
- It does not prove persistence of compression, blow-up, or global regularity.

## 5. Next falsifiable question

Can the coupled meridional-vorticity/streamfunction system yield a stronger estimate than direct Hölder plus the five-dimensional Sobolev inequality, with enough p-uniformity to control the `p -> infinity` limit? Any proposed improvement must account for the actual `eta` source `partial_z(xi^2)`, pressure nonlocality, and the same solution trajectory. Otherwise this route remains conditional.
