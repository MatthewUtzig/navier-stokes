# Weak-DSS Gaussian residual prototype

This directory contains exact-rational polynomial/Gaussian algebra used to
assemble finite-mode weak-DSS profile residuals and their local curl norms.

## Representation contract

A vector field has three spatial components. Each component may be represented
as either a real polynomial dictionary (legacy real-only interface) or a
`(real_polynomial, imaginary_polynomial)` pair (native complex basis
interface). The local L2 moment assembler normalizes both forms and computes
`Re(a) Re(b) + Im(a) Im(b)` componentwise, retaining cross terms between
Gaussian scales.

The monomial moment API exposes exact rational coefficient/power data through
`monomial_r4_gaussian`; `evaluate_monomial_r4_gaussian` is only a floating-point
convenience wrapper. Likewise, incomplete-gamma and Gaussian-expression
float evaluators are not outward-rounded interval certificates. Exact
rational coefficient assembly is not, by itself, a proof that a candidate
Navier-Stokes profile exists or blows up.

## Scope

This is a software correctness improvement to the finite-mode residual
pipeline. It fixes a representation mismatch that prevented native complex
Hermite-Laguerre curl modes from reaching the local L2 Gaussian moment
calculator. It does not establish a PDE estimate, a DSS profile, or a
Navier-Stokes singularity theorem.

## Tests

Run `python3 -B -m unittest discover -v` from this directory.

## Rational twist-frequency enclosures

`interval_constants.py` uses Machin's identity and alternating-series bounds
to enclose pi with exact `Fraction` endpoints. It propagates these enclosures
through the DSS twist frequency `(2*pi*j - ell*alpha)/period`, provided the
caller supplies certified rational intervals for `alpha` and a strictly
positive period. The output endpoints are exact rationals; this does not
certify the provenance or validity of the supplied parameter intervals.
