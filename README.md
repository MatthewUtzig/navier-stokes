# Finite-time blow-up for the Navier–Stokes equations

This repository holds the paper *Finite-time blow-up for the Navier–Stokes equations* by L. Alpöge and
T. Buckmaster and the Lean 4 formalization that accompanies it.

## Contents

- `paper/finite-time-blow-up-navier-stokes.pdf`: the paper (79 pages, version of 20 November 2026).
- `lean/`: the Lean package (Lean v4.33.1 with Mathlib, at the revision pinned in `lean/lakefile.toml`).
  - `lean/README.md` explains how the formal statements relate to Theorem 1.1, Theorem 7.1, Corollary 7.2
    and Appendix B of the paper, and where the formal proofs differ from the proofs of the paper.
  - `lean/NOTICE` says in words what each statement file contains and what is proved.

## The Lean package

The statement files at the top of `lean/` give the definitions and state the theorems with `sorry` in
place of their proofs; `Solution.lean` proves them from the library `lean/Breakdown/`. Each
`comparator*.json` pairs a statement file with `Solution.lean`, names the theorems whose statements must agree,
and permits only the axioms `propext`, `Quot.sound` and `Classical.choice`.

To build, from `lean/`:

```bash
lake exe cache get
```

```bash
lake build
```

The library is large (about 2,270 files and 600,000 lines), and a full build needs a great deal of memory and
time.

## What is and is not here

The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the
paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by
a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through
FLINT), which is not part of the formalization and is not in this repository either.

The source of the paper is not in this repository.

## State of the Lean text

The package is the one of the paper's working repository, with one patch of 20 November 2026 applied to the
cell-layer statements and to the library proofs that depend on them: the weight of one bound becomes
$(|m|+\tfrac12)^2$ in place of $m^2+\tfrac14$, one constant of a cell may be zero, and the set of the harmonics
of the model in a cell is restricted to those that do not vanish there. Appendix B of the paper states the
conditions in this patched form. The patched package was not rebuilt when this repository was assembled.

## Independent research notes

The `research/` directory contains supplementary audit notes that do not alter the paper or Lean proofs:

- `research/INTERFACE_JUMP_AUDIT.md` derives the distributional Hessian surface term for continuous piecewise-C2 multipliers and gives an explicit compactly supported divergence-free witness.
- `research/FORMAL_JOIN_REQUIREMENTS.md` records the join predicates found in the Lean cell-layer input schema and lists the remaining paper/certificate/verifier reconciliation steps.

These notes are diagnostics, not claims that the announced theorem is false or independently verified.
- `research/INDEPENDENT_VERIFIER_AUDIT.md` statically audits a separately published Arb/FLINT certificate verifier. It records coverage limitations and interval-arithmetic concerns; it does not evaluate the unavailable proof certificate.
- `research/CRITICAL_MIXED_NORM_SCALING_AUDIT.md` derives the mixed space-time norm scaling of discretely self-similar profiles, identifies the critical Serrin line and distinguishes the `L^3` endpoint. `research/check_critical_mixed_norm_scaling.py` provides exact-rational regression checks for the exponents and integrability thresholds.
- `research/DERIVATIVE_MIXED_NORM_SCALING_AUDIT.md` extends self-similar mixed-norm scaling to arbitrary spatial derivative order; `research/check_derivative_mixed_norm_scaling.py` checks the exponents and terminal-time integrability thresholds with exact rational arithmetic, including rejection of non-Banach spatial exponents below one. This is a scaling audit, not a regularity theorem.
- `research/STRAIN_STRETCHING_SHARP_BOUND.md` derives a strain-form sharpening using the Betchov identity, the sharp trace-free symmetric-matrix cubic inequality, and exact strain norm relations; `research/check_strain_stretching_bound.py` checks the matrix bound and a manufactured periodic Betchov regression. The resulting conditional amplitude threshold improves the generic estimate by a factor of (3\sqrt3).
- `research/AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md` simplifies the conditional periodic-profile enstrophy lower bound to the exact factor `(4 nu / 3)^(3/4) / C_GN^3`; `research/check_amplitude_threshold_simplification.py` verifies the minimizer and simplification with exact rational arithmetic. This remains conditional on the profile hypotheses and a rigorously specified Gagliardo–Nirenberg constant.
- `research/PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md` derives a necessary period-averaged enstrophy balance for smooth, decaying, periodic self-similar profiles, including the exact positive `1/4 ||grad W||_2^2` drift contribution in three dimensions. `research/check_periodic_profile_enstrophy_balance.py` checks the dimension-dependent drift coefficient with exact rational arithmetic. This is a conditional identity and candidate-profile diagnostic, not a blow-up theorem.
- `research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md` extends the scalar enstrophy, dissipation, stretching, and amplitude identities to profiles that recur after any fixed orthogonal isometry in O(3), including reflections. It records the determinant sign in the curl (axial-vector) transformation and matches the full isometry hypothesis in the Lean profile interface. `research/check_relative_periodic_profile_invariance.py` checks O(3) covariance and the integrated identities using exact Fourier arithmetic, including an orientation-reversing reflection. The extension remains conditional on smoothness and spatial-decay hypotheses; it does not establish profile existence or blow-up.
- `research/PROFILE_ENSTROPHY_CUTOFF_JUSTIFICATION.md` proves that the formal profile's derivative bounds through order two justify the period-averaged vorticity enstrophy identity using radial cutoffs, with explicit O(R^-1) drift and O(R^-3) transport/diffusion errors. No finite kinetic-energy assumption on W is used. `research/check_profile_enstrophy_cutoff_justification.py` verifies the exact radial integrals and shell exponents. The result is for the smooth profile class; the weaker profile class still needs a separate approximation argument.
- `research/WEAK_PROFILE_ENSTROPHY_IDENTITY.md` extends the period-averaged identity to the weak profile class using local time regularity, the Lions–Magenes energy lemma and radial cutoffs. It needs only W in L-infinity L6, grad W in L-infinity L2, and grad-squared W in spacetime L2; the weak-class drift error is an L2 tail, while transport and diffusion errors are O(R^-1). The periodic trace condition is interpreted distributionally and upgraded locally. `research/check_weak_profile_enstrophy_identity.py` checks the interpolation and Hölder exponents. This remains conditional on existence of the weak profile.
