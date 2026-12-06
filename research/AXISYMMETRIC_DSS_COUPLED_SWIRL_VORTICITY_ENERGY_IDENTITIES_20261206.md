# Coupled period-averaged swirl/vorticity energy identities for axisymmetric DSS profiles

Date: 2026-12-06 UTC

Status: conditional necessary identities for smooth periodic profiles with
sufficient integrability and vanishing cutoff flux. These are constraints for
profile verification, not an existence or blow-up theorem.

## 1. Rescaled coupled system

Let `tau=T-t`, `s=-log(tau)`, `y=(X',z)/sqrt(tau)`, and set
```
u = tau^(-1/2) U,
xi = tau^(-1) Xi,
eta = tau^(-3/2) H,
A = U^r/rho,
V = (A y', U^z),
B = V + y/2.
```
The lifted axisymmetric equations become
```
partial_s Xi + B.grad_5 Xi + (1+2A)Xi = nu Delta_5 Xi,
partial_s H + B.grad_5 H + (3/2)H
    = partial_z(Xi^2) + nu Delta_5 H,
-Delta_5 Phi = H,
A = -partial_z Phi,
div_5 B = 2A + 5/2.
```

## 2. Swirl balance

Multiply the Xi equation by Xi and integrate over one DSS period and
`R^5`. Periodicity removes the time derivative; the transport divergence
contributes `-(A+5/4)Xi^2`, and the reaction contributes
`(1+2A)Xi^2`. Thus
```
nu integral |grad_5 Xi|^2
    + integral (A - 1/4) Xi^2 = 0.
```
All integrals in this note are over `[0,P] x R^5`.

## 3. Meridional-vorticity balance

Multiply the H equation by H. The transport divergence contributes
`-(A+5/4)H^2`; the similarity reaction contributes `(3/2)H^2`.
Integrating the swirl source by parts in z gives
```
nu integral |grad_5 H|^2
    + integral (1/4 - A) H^2
    = integral H partial_z(Xi^2)
    = -2 integral H Xi partial_z Xi.
```

## 4. Combined identity

Adding the two balances yields
```
nu integral (|grad_5 Xi|^2 + |grad_5 H|^2)
 + integral (A - 1/4)(Xi^2 - H^2)
 + 2 integral H Xi partial_z Xi = 0.
```
This is the exact period-averaged coupling constraint. It exposes the
three-way competition between viscous dissipation, meridional strain, and
the swirl-to-vorticity source. No term has a definite sign without further
structure.

## 5. Research use

For any proposed axisymmetric DSS profile, compute the three residual
contributions separately:
1. lifted viscous dissipation;
2. strain-weighted difference `(A-1/4)(Xi^2-H^2)`;
3. swirl transfer `2 H Xi Xi_z`.

Their sum must vanish to numerical and interval-certified precision. A
candidate that satisfies the swirl-only maximum or Lp constraints but fails
this coupled balance cannot solve the full axisymmetric system.

The identities also identify what a constructive blow-up mechanism must do:
the swirl source must transfer enough structure into H to coexist with the
compressive strain required at the Xi maximum, while the total period balance
pays the viscous dissipation.

## 6. Assumptions and limitations

Assume `Xi,H` are smooth and periodic, the displayed integrals are finite,
`A Xi^2` and `A H^2` are integrable, and all cutoff boundary terms vanish.
If the profile has non-integrable tails, repeat the derivation with explicit
cutoffs and retain every far-field flux. The identities do not establish
that a profile exists, that the pressure constraint can be solved, or that a
profile can be matched to smooth finite-energy initial data.
