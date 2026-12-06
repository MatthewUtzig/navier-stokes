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
- `research/TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md` derives the first subleading renormalized energy-flux term for a conditional two-term far-field expansion; `research/check_two_term_remainder.py` checks the rational cutoff coefficient and prefactors.
- `research/PERIODIC_PROFILE_FAR_FIELD_MODE_OBSTRUCTION.md` matches asymptotic coefficients in the unforced profile equation and rules out nonzero pure-power corrections with exponents `0 < delta < 2` under explicit differentiated-tail hypotheses and the profile's discrete isometric equivariance.
- `research/LOG_PERIODIC_FAR_FIELD_TRACE.md` derives a log-periodic leading tail with an `O(r^-3)` remainder from the periodic profile equation and proves period-averaged cancellation of the leading cutoff flux.
- `research/SIMILARITY_DRIFT_FLUX_CANCELLATION.md` corrects the cutoff-energy interpretation by proving that the leading order-`R` volume and dilation terms cancel.
- `research/RESONANT_CUBIC_FAR_FIELD_EQUATION.md` derives the degree-`-3` resonant coefficient equation where pressure, viscosity, and quadratic convection enter at the same order.
- `research/PRESSURE_RESONANCE_FAR_FIELD_COMPATIBILITY.md` derives the degree-one pressure resonance and proves its source orthogonality for a homogeneous divergence-free leading velocity; `research/check_pressure_resonance.py` checks the exact spectral and logarithmic coefficients.
- `research/RESONANT_CUBIC_PRESSURE_SYMMETRY_CLOSURE.md` uses the certificate's two exact spatial symmetries to eliminate the remaining degree-one pressure dipole, fix the cubic velocity coefficient, and exclude cubic logarithms under the differentiated expansion; `research/check_resonant_cubic_symmetry_closure.py` checks the exact coefficients and periodic ODE algebra.
- `research/LOG_PERIODIC_FAR_FIELD_TRANSPORT.md` derives an S/2-periodic log-radius leading tail from the profile equation, full-periodicity, and explicit pointwise bounds; `research/check_log_periodic_far_field_transport.py` checks the scaling and geometric-series identities.
- `research/BORDERLINE_LOGLOG_REMAINDER_SHARPNESS.md` shows that a bare little-o two-term tail yields only an o(log R) remainder, not O(1); `research/check_borderline_loglog_remainder.py` illustrates the log-log counterexample.
- `research/RENORMALIZED_REMAINDER_L1_CRITERION.md` states a direct L1 condition on the angularly integrated renormalized density that suffices for bounded (convergent) renormalized cutoff energy.
- `research/DIVERGENCE_FREE_LOGLOG_TAIL_OBSTRUCTION.md` realizes the log-log obstruction with a smooth globally divergence-free kinematic field; it is not a Navier–Stokes profile.
