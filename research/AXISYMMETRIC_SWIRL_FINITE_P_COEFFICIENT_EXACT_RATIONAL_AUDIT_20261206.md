# Exact-rational audit of the finite-p swirl transport coefficient

Date: 2026-12-06 UTC

Status: exact finite-dimensional regression of the integration-by-parts
identity. It validates the coefficient calculation on a smooth test field;
it is not a Navier--Stokes solution or a blow-up result.

## Test field

On the bounded interval [0,1], take
```
xi(x) = 1 + x,
V(x)  = x(1-x),
V'(x) = 1 - 2x.
```
The boundary flux vanishes because V(0)=V(1)=0. For integer p>=2,
```
I_p = integral xi^(p-1) (V xi)' dx
    = integral V' xi^p dx
      + integral V xi^(p-1) xi' dx.
```
Integration by parts gives
```
integral V xi^(p-1) xi' dx
    = (1/p) integral V (xi^p)' dx
    = -(1/p) integral V' xi^p dx,
```
hence
```
I_p = ((p-1)/p) integral V' xi^p dx.
```

## Exact arithmetic

The checker expands (1+x)^p by the binomial theorem and integrates each
monomial exactly with `fractions.Fraction`. It checks p=2,...,64 and rejects
the former 1/p coefficient for each p=3,...,64. No floating-point quadrature,
rounding tolerance, external symbolic package, or numerical PDE solver is
used.

Run:
```bash
python3 -B research/check_axisymmetric_swirl_finite_p_coefficient_exact.py
```

## Interpretation

This independently checks the algebraic transport coefficient in the
five-dimensional lifted swirl equation
```
partial_t xi + div_5(V xi) = nu Delta_5 xi,
div_5 V = 2a.
```
It does not verify the lifted PDE derivation, boundary hypotheses for a
Navier--Stokes solution, the meridional estimates needed to control a_-, or
any blow-up mechanism. Those remain separate proof obligations.
