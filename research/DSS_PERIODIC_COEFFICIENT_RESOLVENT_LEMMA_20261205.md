# Quantitative periodic DSS coefficient resolvent

Date: 2026-12-05
Status: exact coefficient lemma; conditional on a valid coefficient equation and periodic Fourier representation. Not a profile-existence or blow-up theorem.

## Statement

Let S>0, omega=2*pi/S, lambda in R, and let c,F be S-periodic scalar- or finite-dimensional vector-valued functions satisfying

    c'(s) + lambda*c(s) = F(s).

For Fourier modes k in Z, write

    c_k = (1/S) integral_0^S c(s) exp(-i*k*omega*s) ds,
    F_k = (1/S) integral_0^S F(s) exp(-i*k*omega*s) ds.

Integration by parts and periodicity give

    (lambda + i*k*omega) c_k = F_k.

Consequently, for every k with lambda^2+(k*omega)^2>0,

    |c_k| = |F_k| / sqrt(lambda^2+(k*omega)^2).

For vector coefficients this identity holds in the Euclidean norm because the scalar resolvent multiplies every component. In particular,

    |c_k| <= |F_k|/sqrt(lambda^2+(k*omega)^2),

with equality for the exact mode equation. For k != 0, a nonzero forcing mode forces a nonzero oscillatory coefficient mode. Thus a periodic coefficient can be stationary only if every nonzero Fourier mode of F vanishes.

At k=0:
- If lambda != 0, c_0=F_0/lambda.
- If lambda=0, periodic solvability requires F_0=0, and c_0 is unconstrained by this ODE.

This separates two logically different mechanisms: nonresonant damping/inversion of each oscillatory mode, and the resonant mean obstruction.

## Proof

Multiply the ODE by exp(-ik omega s), integrate over [0,S], and integrate the derivative term by parts. The boundary term vanishes because both c and the exponential are periodic. This yields (lambda+ik omega)c_k=F_k. Taking norms gives the formula. The k=0 cases follow directly.

## Application to the formal DSS hierarchy

For the homogeneous-degree coefficient equation

    partial_s c_m + lambda_m c_m = F_m,
    lambda_m=(m+1)/2,

the lemma gives a quantitative audit once F_m is known to be periodic and its Fourier coefficients are certified. It does NOT establish that F_m is stationary. In particular, stationarity of lower-order coefficients and a globally consistent pressure reconstruction remain separate obligations before the induction in FORMAL_DSS_ASYMPTOTIC_STATIONARITY_HIERARCHY.md can be applied.

A proposed certificate can compare each measured c_{m,k} with F_{m,k}/(lambda_m+i*k*omega), and can bound an oscillatory coefficient from a nonzero forcing mode without assuming pointwise stationarity.

## Evidence boundary

The companion checker validates the finite-mode algebra with exact rational arithmetic for rational lambda, omega, and real/imaginary Fourier coefficients. It does not validate continuum Fourier convergence, extraction of coefficients from a PDE profile, pressure stationarity, or any blow-up conclusion.
