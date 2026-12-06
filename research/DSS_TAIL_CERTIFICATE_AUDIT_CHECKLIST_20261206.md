# DSS profile tail — certificate and proof-audit checklist

**Date:** 2026-12-06  
**Parent analysis:** [DSS tail audit index](DSS_TAIL_AUDIT_INDEX_20261206.md)  
**Status:** Open; all items below are proof obligations, not assumed facts.

## A. Profile asymptotics

- [ ] Recover the actual approximate profile and all numerical coefficient data.
- [ ] Establish a uniform expansion (W(s,r	heta)=r^{-1}A(s,	heta)+R(s,r,	heta)).
- [ ] Bound (R) uniformly in (s,	heta), with enough radial/angular derivatives for the profile equation.
- [ ] Verify (
abla W=O(r^{-2})) and the derivative bounds used in the pressure Poisson estimate.
- [ ] Determine whether (A) is nonzero. If (A=0), quantify the next tail, including any slowly varying/logarithmic factor.

## B. Pressure and angular constraints

- [ ] Verify the pressure convention/gauge and exclude an added non-decaying harmonic pressure component.
- [ ] Bound (f=-partial_iW_jpartial_jW_i) in (L^1) uniformly over one DSS period.
- [ ] Reproduce the Newtonian-potential estimate (
abla q=O(r^{-2})), or prove the required pressure expansion directly.
- [ ] Verify the divergence-free angular identity (A_r+operatorname{div}_{S^2}A_T=0).
- [ ] Verify (int_{S^2}A_r=0).
- [ ] Verify DSS rotation-equivariance and the allowed vector-spherical-harmonic modes.

## C. Critical-norm lower bound

- [ ] Prove (a_3=int_{S^2}|A(	heta)|^3,d	heta>0), if using a nonzero (1/r) leading coefficient.
- [ ] Use interval arithmetic to establish a uniform angular lower bound over the relevant radial tail.
- [ ] If (A=0), prove a lower tail integral (int^infty L(r)^3,dr/r=infty), or identify another source of (L^3) divergence.
- [ ] Verify a nonzero fixed-annulus gradient mass (g_0>0) if claiming the two-sided (|
abla u(t)|_2asymp(T-t)^{-1/4}) rate.

## D. Localization and exact-solution transfer

- [ ] Identify the exact norm in which the localized solution tracks the DSS profile.
- [ ] Prove a uniform physical (H^1) error bound, or directly prove a uniform (L^3) error bound on expanding annuli.
- [ ] Record the actual similarity (dot H^1) decay exponent kappa; if kappa < 1/4, obtain a direct expanding-annulus (L^3) or weighted error estimate rather than inferring uniform physical (L^3) control.
- [ ] Exclude the intermediate-scale divergence-free concentration family in DSS_DOT_H1_ENDPOINT_L3_TRANSFER_THRESHOLD_20261206.md by a PDE-derived or weighted-annular estimate.
- [ ] Do not identify similarity-space (dot H^1) convergence with a uniform physical (H^1) error bound.
- [ ] Check that the comparison covers (Rledelta/sqrt{T-t}), not only fixed similarity balls.
- [ ] Bound the similarity core and outer physical cutoff contributions to (L^3).
- [ ] Bound the core and exterior contributions to kinetic energy independently of the tail estimate.

## E. Reproducibility and formalization

- [ ] Recover the missing numerical certificate and verify its hash.
- [ ] Re-run interval arithmetic independently with documented precision and rounding mode.
- [ ] Preserve the complete input data, interval outputs, tool versions and deterministic commands.
- [ ] Formalize only the exact conditional implications actually established.
- [ ] Compare every formal theorem statement against the corresponding paper statement and hypotheses.

## F. Decision rules

- **Continue the (1/r) branch** if (A
e0) and the expanding-annulus localization estimate transfers its angular lower bound.
- **Switch to a slowly varying tail analysis** if (A=0) but (W) is not known to be (L^3).
- **Re-audit the localization theorem** if the profile is uniformly (L^3) but the perturbation is not uniformly (H^1).
- **Flag a proof inconsistency** if the profile and error are both uniformly (L^3) while the exact solution is claimed to blow up.
- **Do not claim a blowup proof** until the numerical certificate, analytical localization, exact-solution transfer and all theorem hypotheses are independently verified.
