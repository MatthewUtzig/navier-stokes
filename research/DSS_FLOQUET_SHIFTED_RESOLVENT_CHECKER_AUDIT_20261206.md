# Floquet-shifted resolvent: exact checker audit and strengthened regression

Date: 2026-12-06

## Result

The coefficient lemma in `DSS_FLOQUET_SHIFTED_RESOLVENT_20261205.md` is correct under its stated hypotheses: (K) is constant skew-Hermitian, the coefficient and forcing are periodic, and the shifted spectral gap is positive. Diagonalizing (K) reduces each eigenmode/Fourier mode to the scalar multiplier
[
(\lambda+i(m\omega+\kappa_j))^{-1}.
]
The sharp (H^r_{per}) inverse norm is the reciprocal of the infimum of the shifted denominators.

## Checker defect corrected

The earlier helper `check_triangle_bound` computed
[
x^2-y^2-(x+y)^2=-2y(x+y)
]
and then asserted equality of the squares of both sides. That assertion is an identity, not a test of the triangle inequality. It therefore supplied no regression coverage for the claimed inequality.

The replacement checker tests the actual rational inequality
[
x^2\le (|x+y|+|y|)^2
]
without floating-point arithmetic. It also checks the complex mode inverse, the exact squared-norm identity, derivative-multiplier triangle bound, resonance compatibility, shifted-gap reduction, and attainment of the minimum over a finite test set.

## Scope

The tests cover exact rational finite-mode fixtures. They do not certify an infinite Fourier spectrum, continuum Sobolev estimate implementation, any Navier–Stokes profile, pressure reconstruction, nonlinear stability, or blowup. The analytic proof of the infinite-dimensional lemma remains the eigenbasis/Fourier/Parseval argument in the companion note.

## Validation

Run:
```sh
python3 research/check_dss_floquet_shifted_resolvent_audit.py
```

Expected output consists of six PASS lines. This is a checker-quality improvement and a regression guard, not a new blowup theorem.
