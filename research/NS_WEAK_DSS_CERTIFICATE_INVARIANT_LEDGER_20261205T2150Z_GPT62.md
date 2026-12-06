# Weak DSS profile — necessary invariant ledger for certificate replay

**Updated:** 2026-12-05 22:15 UTC
**Status:** extended with a conditional weak-class cubic-strain upper bound and an outward-rounded certificate gate; certificate replay pending.

Let (W) be a nontrivial weak DSS profile over period (P), (omega=\nabla\times W), (S=(\nabla W+\nabla W^{\mathsf T})/2), and define
[
A_0=\overline{\|\nabla\omega\|_2^2},\qquad
B_0=\overline{\|\omega\|_2^2}.
]
Use (A_0,B_0) here to avoid confusion with the velocity gradient tensor.

## Exact weak-profile identities

[
\boxed{\overline{\int\omega\cdot S\omega}=A_0+\frac14B_0}
\]
[
\boxed{\overline{\int\operatorname{tr}(S^3)}
=-\frac34A_0-\frac3{16}B_0}
]
The first is the weak enstrophy identity. The second follows from the Betchov identity extended to the weak DSS Sobolev class.

## Necessary lower bounds

For every (p\ge1) and (c<1/4+A_0/B_0):
[
\boxed{
\overline{\int}(\lambda_{\max}(S)-c)_+^p|\omega|^2
\ge
\frac{[A_0+(\frac14-c)B_0]^p}{B_0^{p-1}}.
}
]

The cubic strain identities also give
[
\boxed{
\overline{\int}\lambda_{\max}(S)^3
\ge\frac18A_0+\frac1{32}B_0,
}
]
and the stronger compression-side bound
[
\boxed{
\overline{\int}(-\lambda_{\min}(S))^3
\ge A_0+\frac14B_0.
}
]

In particular, both the vorticity-weighted extensional strain and the unweighted compressive strain must carry nonzero mass. These are necessary consistency constraints, not a construction of the profile.

## Necessary upper bounds from the weak predicate

Let C be the common constant in WeakPeriodicSimilarityProfileExists, so that for every s the spatial integrals of |W(s)|^6 and the squared operator norm |G(s)|_op^2 are each bounded by C. The conditional weak enstrophy and Betchov identities, exact divergence-free strain norm identities, and sharp scalar fractional Sobolev/Kato inequality yield the additional period-averaged constraints

\[
\boxed{A_0\le\frac{C^3}{108\pi^4},\qquad B_0\le\frac{C^3}{256\pi^4}.}
\]

Here A_0=avg ||grad omega||_2^2 and B_0=avg ||omega||_2^2. The derivation is recorded in WEAK_DSS_CUBIC_STRAIN_GN_CLOSURE_20261205.md and its exact-rational regression checker. The factor 3 from operator-to-Frobenius conversion and the factor 1/2 in ||S||_2^2=||G||_F^2/2 are both included. These are upper bounds on period averages, not pointwise-in-time estimates and not a blow-up proof.

## Integrability needed by a verifier

The weak predicate gives
[
\nabla W\in L^\infty_sL^2_y\cap L^2_sL^6_y,
\qquad
\omega,S\in L^4_sL^3_y.
]
Thus the cubic quantities above are integrable over one period and all of space. The pressure gauge is fixed by the canonical Riesz pressure (q_0=R_iR_j(W_iW_j)\in L^\infty_sL^3_y); no (L^\infty_sL^{3/2}_y) pressure slice bound is assumed.

## Certificate replay checklist

When the actual certificate becomes available, compute outward enclosures for:
- the common weak-predicate bound (C);
- (A_0), (B_0), and the upper bounds C^3/(108 pi^4), C^3/(256 pi^4);
- (\overline{\int\omega\cdot S\omega});
- (\overline{\int\operatorname{tr}(S^3)});
- (\overline{\int}\lambda_{\max}(S)^3);
- (\overline{\int}(-\lambda_{\min}(S))^3);
- selected (p,c) strain-excess integrals.

Verify all equalities/inequalities with outward rounding and preserve the exact normalization, domain, and time period. A failed invariant is a certificate/schema/normalization warning requiring investigation; it is not automatically a counterexample to the theorem.

## Scope limitation

All statements are conditional on existence of a weak DSS profile satisfying the predicate. The numerical certificate remains unavailable, so none of these checks has been performed on the authors' data. No Lean formalization or numerical certificate replay is claimed.

Run the outward-rounded necessary-bound gate when certified endpoints are available:

```sh
python3 -B -m unittest research.test_weak_dss_cubic_strain_gn_bounds -v
python3 -B research/check_weak_dss_cubic_strain_gn_bounds.py path/to/certified-endpoints.json
```

The checker requires outward-certified C_upper, A_lower, and B_lower endpoints. It uses a fixed lower decimal bound for pi and 100-digit directed rounding. A violation is REJECTED; no violation is only NOT_REJECTED_INCONCLUSIVE. The committed example is intentionally certificate-unavailable and returns INCOMPLETE. Do not interpret an incomplete or inconclusive result as evidence that a profile exists.

## Compact-support localization rate (2026-12-05 follow-up)

The radial Bogovskii correction already gives an (O(R^{-1/2})) (dot H^1) approximation for an (O(r^{-1})) divergence-free profile tail. A nonzero homogeneous tail (r^{-1}A(omega)) makes this rate sharp: for every approximant supported in (B_{2R}),
[
|W-V_R|_{dot H^1}^2ge rac{1}{2R}int_{S^2}(|A|^2+|
abla_{S^2}A|^2),domega+o(R^{-1}).
]
See `DSS_RADIAL_CUTOFF_RATE_SHARPNESS_20261205.md` for the proof and an explicit smooth divergence-free example. This gives a quantitative radius cost (Rgtrsimepsilon^{-2}) for compact-support (dot H^1) error (epsilon); analytic tail representation is the only way around that support lower bound.
