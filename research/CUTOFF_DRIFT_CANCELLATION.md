# Leading-order cancellation in the localized self-similar energy identity

**Date:** 2026-12-05  
**Status:** conditional asymptotic identity; follows from a uniform r^(-1) velocity tail.

## Question
The cutoff-energy identity contains both the truncated energy E_R=integral chi_R^2 |W|^2 and the dilation boundary flux D_R=integral |W|^2 y dot grad(chi_R^2). The latter is order R for a critical r^(-1) tail. Does that order-R flux actually obstruct the identity, or does it cancel the order-R energy term?

## Calculation
Assume W(s,r theta)=r^(-1)A(s,theta)+o(r^(-1)) uniformly in angle and in the similarity-time interval being averaged, with sufficient domination to pass to the radial integrals. Then

E_R(s)=R (integral_0^infinity chi(rho)^2 d rho)(integral_S2 |A|^2 dtheta)+o(R).

Likewise, since integral rho(chi^2)' d rho = - integral chi^2,

D_R(s)=-R (integral_0^infinity chi(rho)^2 d rho)(integral_S2 |A|^2 dtheta)+o(R).

Therefore the leading terms in the profile energy identity cancel:

(-1/4 E_R) + (-1/4 D_R) = o(R).

For the specified quintic cutoff, both coefficients are explicit: E_R/R has coefficient 643/462 times the angular mass, while D_R/R has coefficient -643/462 times the angular mass. The sum is exactly zero.

## Interpretation
The dilation flux must not be discarded: it is essential at the same scale as the truncated kinetic energy. But it is also incorrect to treat it as an independent uncancelled order-R obstruction. Under the homogeneous critical tail, the energy and dilation terms cancel at leading order. The next-order remainder, convection, pressure and diffusion terms must be analyzed to obtain any further constraint.

This is a structural consistency check for a candidate profile, not a blow-up construction and not a regularity theorem. Uniformity of the asymptotic expansion and the passage through the integrals are explicit hypotheses.

## Reproduction
Run `python3 research/check_cutoff_drift_cancellation.py`. Exact Fraction arithmetic verifies the cutoff mass 643/462, the opposite dilation coefficient, and exact cancellation of the leading drift contribution.
