# Research session: peak strain cap / enstrophy tradeoff

**Date:** 2026-12-05  
**Branch:** `research/explicit-sobolev-strain-profile-audit-20261205`  
**Status:** conditional necessary estimate; exact algebraic regression passed.

## Result

At the time (s_*) maximizing (X(s)=\|\nabla W(s)\|_2), the Betchov identity and the pointwise trace-free eigenvalue inequality give

`sup_y lambda_max(S(s_*,y)) >= 3/8 + (3/2) nu (Y_*/X_*)^2 > 3/8`.

Consequently every nontrivial smooth polynomial-tail DSS profile in the stated class has global principal-strain supremum strictly greater than (3/8), improving the earlier period-averaged (1/4) floor.

If a candidate has a certified global cap (M_{cap}), the same estimate bounds (r=Y_*/X_*) from above. Combining this with the Betchov/Sobolev amplitude estimate gives the piecewise cap-dependent lower bound in `PEAK_STRAIN_CAP_AMPLITUDE_TRADEOFF.md`. The lower bound diverges as (M_{cap}\downarrow3/8).

## Proof checks

- Exact factorization:
  `lambda_1 |S|^2 + tr(S^3) = lambda_1 (lambda_1-lambda_2)(2 lambda_1+lambda_2) >= 0`.
- At the peak time, `-integral tr(S^3) = (3/4)(nu Y_*^2 + X_*^2/4)`.
- The strain norm identity is `||S||_2^2 = X_*^2/2`.
- The cap-to-ratio relation is `r^2 <= 2(M_cap-3/8)/(3 nu)`.
- The branch point is `M_cap-3/8=9/8`, where the cap-constrained optimizer meets the unconstrained optimizer.

## Regression

```bash
python3 -B research/check_peak_strain_cap_amplitude_tradeoff.py
```

Observed: 61 exact trace-free eigenvalue cases, 15 cap/frequency-ratio reductions, the piecewise envelope matching, and monotonicity region all passed.

## Limits

The checker verifies algebra only. It does not prove the profile PDE identities, the missing interval certificate, profile existence, or finite-time blow-up. A sampled strain maximum is not a certified global cap; candidate rejection requires rigorous enclosures.


## Additional concentration consequence

At the same peak time, for every threshold \(\theta\) below a certified
global cap \(M_{cap}\),
`integral (lambda_max(S)-theta)_+ |S|^2`
is bounded below by
`(3/4) nu Y_*^2 + (3/16-theta/2) X_*^2`.
At \(\theta=3/8\), this reduces to
`(3/4) nu Y_*^2`. Hence the fraction of strain energy in
\(\{\lambda_{max}>3/8\}\) is at least
`3 nu r^2 / (2(M_cap-3/8))`.
The exact-rational checker now also verifies the superlevel-mass reductions.


## Biaxial-extension structure

Because `det(S)=tr(S^3)/3`, the peak-time identity also forces
`integral (-det(S))_+ >= (1/4)(nu Y_*^2 + X_*^2/4)`.
The set `det(S)<0` has two positive strain eigenvalues and one negative
eigenvalue. Under a certified global principal-strain cap (M_{cap}), at
least the fraction
`3 (nu r^2 + 1/4)/(2 M_cap)`
of the strain energy must lie in this biaxial-extension region. The
algebraic checker now tests this fraction and its equality case at the
minimal cap.


## Certificate interval-audit utility

Added `dss_profile_obstruction_audit.py` and its schema/interpretation
note. The CLI uses exact rational input endpoints and dyadic integer-root
enclosures for irrational constants. It reports REJECT only when certified
intervals contradict a necessary inequality; otherwise it distinguishes
PASS, INCONCLUSIVE, and NOT_REJECTED_BY_NECESSARY_TESTS. Its synthetic
self-tests pass. No actual Appendix B certificate was available or evaluated.


## Kato refinement obstruction

Added an explicit divergence-free polynomial velocity field, localized by
taking the curl of a compactly supported vector-potential cutoff, for which
`|grad |S||^2 = |grad S|^2` at every point in an interior ball where
`S != 0`. This proves that no uniform pointwise Kato factor below one
is available even in the divergence-free symmetric-gradient class. The
exact-rational sample checker passes. Any improved strain Sobolev estimate
must exploit global compatibility/decay or the DSS equation, not a
pointwise Kato refinement.
