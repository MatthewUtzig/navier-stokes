# Spherical compatibility conditions at the cubic resonant tail

**Date:** 2026-12-05  
**Status:** necessary coefficient identities under a differentiated asymptotic expansion; not an existence or nonexistence theorem.

## 1. Ansatz and coefficient equation

For the unforced backward similarity profile equation

`partial_s W + (1/2)W + (1/2)(y dot grad)W + (W dot grad)W = -grad q + Delta W`,

assume a sufficiently differentiated far-field expansion

`a(y)=r^(-1) A(omega)`, `W=a+r^(-3) C(s,omega)+o(r^(-3))`, and `q=r^(-2) Q(omega)+o(r^(-2))`.

The degree -3 coefficient equation is

`partial_s C - C + (a dot grad)a = -grad(r^(-2)Q) + Delta a`.

If the leading coefficients are similarity-time independent and C is periodic in s, the periodic correction is forced to be

`C_* = (a dot grad)a + grad(r^(-2)Q) - Delta a`.

This coefficient must satisfy the divergence constraint independently of the pressure equation.

## 2. Spherical divergence constraint

For a vector field `F=r^alpha(F_r(omega) omega + F_T(omega))`, with `F_T` tangent to the unit sphere,

`div F = r^(alpha-1) ((alpha+2) F_r + div_S F_T)`.

Therefore the leading field must obey

`A_r + div_S A_T = 0`,

whereas the cubic correction must obey

`-C_r + div_S C_T = 0`.

The different radial weights matter: the correction constraint is not the same as the leading constraint. Any proposed angular coefficient must satisfy both after the pressure and viscous terms have been included.

## 3. Pressure Poisson equation and its degree-one resonance

Taking divergence of the unforced velocity equation gives

`-Delta q = partial_i W_j partial_j W_i`.

Let `G_A(omega)` denote the coefficient of `r^(-4)` in `partial_i a_j partial_j a_i`. Since

`Delta(r^beta Q_l(omega)) = r^(beta-2) [beta(beta+1)-l(l+1)] Q_l(omega)`,

at beta=-2 the pressure coefficient equation is

`-(Delta_S + 2) Q = G_A`.

On degree-l spherical harmonics, `-(Delta_S+2)` has eigenvalue `l(l+1)-2`. It has a kernel precisely at l=1. Consequently a necessary solvability condition is

`Pi_1 G_A = 0`,

where `Pi_1` is projection onto the three-dimensional degree-one spherical-harmonic subspace. This is a genuine compatibility condition on the leading velocity angular field, not a freely selectable pressure normalization.

If the degree-one component does not vanish, a pure `r^(-2)Q_1` pressure coefficient cannot solve the Poisson equation. The resonant correction is logarithmic because

`-Delta(r^(-2) log(r) Y_1) = 3 r^(-4) Y_1`.

Thus a nonzero degree-one source forces a log-tail term (with coefficient `1/3` times that source in the chosen normalization). Such a term must be fed back into the degree -3 momentum coefficient equation; it cannot be silently omitted while retaining a pure-power ansatz.

## 4. Audit consequences

A complete candidate-profile audit should therefore:

1. Compute `G_A` from the full Cartesian homogeneous extension of A, then project onto l=1.
2. If the projection is nonzero, include the logarithmic pressure tail and recompute the velocity correction and its divergence constraint.
3. If it vanishes, solve the pressure equation on the orthogonal complement of l=1, retaining the pressure gauge/normalization separately.
4. Substitute the resulting Q into `C_*` and test `-C_r + div_S C_T=0`.
5. Check the remaining angular regularity, symmetry, decay, and matching hypotheses from the actual profile theorem.

The operator calculation alone does not show that `Pi_1 G_A` is nonzero for every admissible A, nor that its vanishing is sufficient. It isolates a finite-dimensional obstruction that must be evaluated for the candidate's actual angular data.

## 5. Scope

All identities are conditional on the differentiated asymptotic expansion being strong enough to substitute into the PDE and pressure Poisson equation. The note does not establish existence of A, Q, or C, and does not prove blow-up. It supplies explicit necessary compatibility checks for the next independent audit of the unforced profile construction.
