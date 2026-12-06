# Necessary radial-compression threshold for axisymmetric DSS swirl

Date: 2026-12-06 UTC

Status: conditional maximum-principle lemma for smooth axisymmetric
backward discretely self-similar profiles. It is not an existence result.

## 1. Physical swirl equation

For an axisymmetric incompressible velocity with swirl, define
`xi = u^theta/r`, `a = u^r/r`. The swirl equation is
```
partial_t xi + u^r partial_r xi + u^z partial_z xi + 2 a xi
    = nu (partial_rr + 3/r partial_r + partial_zz) xi.
```
The diffusion operator is the radial five-dimensional Laplacian
`Delta_5` on `(X',z) in R^4 x R`.

## 2. Backward DSS variables

Let `tau=T-t`, `s=-log(tau)`, `y=(X',z)/sqrt(tau)`, and write
```
u(t,x) = tau^(-1/2) U(s,y),
xi(t,x) = tau^(-1) Xi(s,y),
A(s,y) = U^r(s,y)/rho,   rho=|y'|.
```
The rescaled meridional transport field is
`V=(A y', U^z)`. Direct differentiation gives
```
partial_s Xi + (V + y/2).grad_5 Xi + (1+2A) Xi
    = nu Delta_5 Xi.
```
The coefficient `+1` is fixed by the critical swirl scaling
`xi ~ (T-t)^(-1)`; it is not a free parameter.

## 3. Compression lemma

Assume:
1. `Xi` is `C^{1,2}` and periodic in `s`;
2. `Xi` is not identically zero;
3. `Xi(s,y) -> 0` as `|y| -> infinity`, uniformly over one period;
4. `A,V` are regular enough for the displayed equation to hold pointwise.

Then `|Xi|` attains a positive global maximum on one period times
`R^5`. Replacing `Xi` by its sign times `Xi`, take the maximum to be
positive. At the maximum `(s_0,y_0)`,
```
partial_s Xi = 0,  grad_5 Xi = 0,  Delta_5 Xi <= 0.
```
Evaluating the rescaled equation there yields
```
(1 + 2 A(s_0,y_0)) Xi(s_0,y_0)
    = nu Delta_5 Xi(s_0,y_0) <= 0.
```
Since the maximum is positive, the equation gives the sharper identity
```
A(s_0,y_0)
  = -1/2 + (nu/2) * Delta_5 Xi(s_0,y_0)/Xi(s_0,y_0)
  <= -1/2.
```
At a nondegenerate maximum, `Delta_5 Xi/Xi<0`, so the inequality is
strict. The curvature ratio quantifies the compression margin required by
viscous diffusion; it should be recorded alongside the peak strain in any
candidate-profile audit.

In physical variables, the radial strain at the swirl maximum must satisfy
`u^r/r <= -1/[2(T-t)]`, with a stricter bound when the rescaled peak has
strictly negative Laplacian.

**Corollary:** A smooth, decaying, time-periodic backward DSS axisymmetric
profile with nonzero swirl cannot exist if its rescaled radial strain
satisfies `A > -1/2` everywhere.

## 4. Research use

This supplies a concrete falsification test for candidate axisymmetric DSS
profiles: locate the maximum of `|Xi|` and verify that the rescaled radial
strain reaches at most `-1/2` there. A candidate with weaker compression
cannot satisfy the swirl equation.

The threshold is consistent with the physical mechanism: radial compression
(`a<0`) stretches swirl and must offset both the self-similar damping and
viscosity at the peak.

## 5. Limitations

- The result is conditional on existence, smoothness, periodicity, and
  uniform spatial decay of `Xi`.
- It applies to axisymmetric profiles with nonzero swirl, not arbitrary
  three-dimensional DSS profiles.
- It does not prove that the required compression can coexist with the
  meridional vorticity equation, pressure, incompressibility, and global
  profile decay.
- If the profile has non-decaying swirl or a non-attained supremum, the
  maximum-point argument does not apply without a separate cutoff argument.
- It does not establish finite-energy physical initial data or a blow-up
  solution.

## 6. Next proof obligation

Couple this threshold to
`partial_t eta + V.grad_5 eta = partial_z(xi^2) + nu Delta_5 eta`
and the elliptic relation `-Delta_5 phi=eta`. Determine whether the
required negative strain at the swirl peak can be generated and maintained
by a self-consistent meridional vorticity profile over a full DSS period.
