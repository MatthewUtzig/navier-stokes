# DSS coefficient ODE: periodic-forcing Fourier regression
Date: 2026-12-05
Status: exact-rational coefficient-level lemma and regression; not a PDE profile result.

## Purpose
The asymptotic stationarity induction for a discretely self-similar profile requires each coefficient forcing `F_m(s,omega)` to be independent of similarity time. Periodicity of a coefficient alone is insufficient. This note isolates that logical boundary in the scalar model

`c'(s) + lambda c(s) = F(s)`.

## Exact Fourier calculation
For `F(s)=A cos(omega s)+B sin(omega s)` and `c(s)=a cos(omega s)+b sin(omega s)`, coefficient comparison gives

`lambda*a + omega*b = A`,
`-omega*a + lambda*b = B`.

For `lambda^2+omega^2 > 0`,

`a=(lambda*A-omega*B)/(lambda^2+omega^2)`,
`b=(omega*A+lambda*B)/(lambda^2+omega^2)`.

Thus nonzero periodic forcing has a periodic, generally nonstationary response even when `lambda != 0`. At resonance `lambda=0`, a periodic solution exists for this single Fourier mode and is nonconstant unless `A=B=0`; its coefficients are `a=-B/omega`, `b=A/omega`.

For a general periodic forcing, integrating over a period yields the necessary compatibility condition `lambda * mean(c) = mean(F)`. In particular, at `lambda=0`, the forcing must have zero mean. This condition does not imply `F=0`.

## Consequence for a DSS expansion
A proof that every algebraic coefficient is stationary must establish, order by order, that the right-hand side `F_m` is stationary. It is not enough to know that the profile and coefficients are periodic in similarity time. The pressure coefficients must be fixed by one global pressure reconstruction/normalization, and lower-order coefficient identities must genuinely imply time-independence of the next forcing.

## Regression
`check_dss_periodic_coefficient_ode.py` uses exact rational arithmetic to check the drift eigenvalues, radial Laplacian coefficients, constant-forcing stationary solutions, nonresonant Fourier responses, and resonant mean-zero Fourier responses. It does not approximate trigonometric functions or numerically solve an ODE.

## Scope
This is a scalar coefficient ODE audit. It neither establishes the existence of a DSS asymptotic expansion nor rules out or constructs a Navier–Stokes blow-up profile. The full PDE obligations remain pressure matching, differentiated remainder control, divergence constraints, and convergence/validity of the asymptotic expansion.
