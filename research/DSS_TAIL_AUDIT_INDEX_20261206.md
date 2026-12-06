# DSS far-field tail audit — research index

**Date:** 2026-12-06  
**Scope:** Conditional analysis of the far-field tail of a backward discretely self-similar 3D Navier–Stokes profile.

## Results in this branch

1. [Critical-tail norm trichotomy](DSS_CRITICAL_TAIL_NORM_TRICHOTOMY_20261206.md) — derives the physical (L^2), (dot H^1), (L^3), and general (L^p) scaling from a (1/r) profile tail; includes the uniform-(H^1) perturbation transfer lemma.
2. [Leading-tail stationarity](DSS_LEADING_1_OVER_R_TAIL_STATIONARITY_20261206.md) — under explicit asymptotic hypotheses, proves the leading (r^{-1}A(	heta)) coefficient is stationary in similarity time, rotation-equivariant, and constrained by divergence-free angular structure.
3. [Endpoint non-integrability constraint](DSS_ESS_NONINTEGRABLE_TAIL_CONSTRAINT_20261206.md) — uses the (L^infty_tL^3_x) endpoint criterion to identify where critical-norm divergence must occur and quantifies slowly varying tail thresholds.
4. [Sharp dot-H1-to-physical-L3 transfer threshold](DSS_DOT_H1_ENDPOINT_L3_TRANSFER_THRESHOLD_20261206.md) — proves the expanding-annulus transfer threshold is kappa >= 1/4 and gives a divergence-free norm-level family showing sharpness for every kappa < 1/4, even with bounded physical L2 error.

## Proof dependency chain

[
	ext{profile asymptotic expansion}
Longrightarrow
	ext{pressure-tail constraint}
Longrightarrow
partial_s A=0
Longrightarrow
	ext{angular tail certificate}
Longrightarrow
	ext{logarithmic }L^3	ext{ divergence}
]

The final transfer to the exact solution additionally requires a localization estimate controlling the physical (L^3) error on expanding annuli. A uniform physical (H^1) error is sufficient by Gagliardo–Nirenberg. Theorem 1.1's similarity (dot H^1) convergence rate is stated with 0 < kappa < 1/4, below the sharp expanding-annulus L3 transfer threshold; see the fourth result above. The core and outer cutoff contributions must also be bounded.

## Status

These are conditional analytic reductions and consistency checks. They do not construct a nonzero DSS profile, reproduce the numerical certificate, establish the localization theorem, or prove Navier–Stokes blowup. The next concrete dependency is to recover the profile certificate and verify the asymptotic expansion, pressure remainder, nonzero angular tail, and expanding-annulus error bounds.
