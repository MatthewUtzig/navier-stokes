# Periodic DSS resolvent: sharp mean-zero Sobolev bounds

Date: 2026-12-05
Status: exact functional estimate for the scalar constant-coefficient periodic ODE; conditional application to any DSS coefficient equation.

## Lemma

Let S>0, omega=2*pi/S, lambda in R, and let c,F be S-periodic with Fourier coefficients satisfying
  (lambda + i*k*omega)c_k = F_k.
Assume the equation holds distributionally and F belongs to the periodic Sobolev space H^r for r>=0. For every nonzero mode k,
  |c_k| <= |F_k| / sqrt(lambda^2 + omega^2).
Consequently, with mean-zero projections c_tilde=c-c_0 and F_tilde=F-F_0,
  ||c_tilde||_{H^r} <= (lambda^2+omega^2)^(-1/2) ||F_tilde||_{H^r}.
The constant is sharp: equality is attained by forcing supported on k=1 (or k=-1). Also,
  ||partial_s c||_{H^r} <= ||F_tilde||_{H^r},
since |k*omega|/sqrt(lambda^2+(k*omega)^2)<=1.

The estimates hold componentwise, and hence for finite-dimensional Euclidean vector coefficients.

## Proof

For k!=0, |lambda+i*k*omega|^2=lambda^2+k^2*omega^2 >= lambda^2+omega^2. Multiply the resulting coefficient inequality by the H^r Fourier weight (1+k^2*omega^2)^(r/2), square, and sum over k!=0. Parseval's identity gives the H^r estimate. Equality in the first estimate occurs at |k|=1, proving sharpness. For the derivative estimate, the Fourier multiplier from F_k to i*k*omega*c_k has modulus |k*omega|/sqrt(lambda^2+(k*omega)^2)<=1; square and sum.

The zero mode must be handled separately: if lambda!=0, c_0=F_0/lambda; if lambda=0, periodic solvability requires F_0=0 and c_0 is free. No mean-zero estimate controls this free/forced mean.

## DSS interpretation and limits

For lambda_m=(m+1)/2, this gives a quantitative bound on the oscillatory part of each coefficient once the coefficient equation and periodic Fourier representation are justified. It is stronger than merely observing that nonzero forcing modes produce nonzero coefficient modes: it controls the entire mean-zero H^r response with the optimal operator norm.

It does not prove that a DSS expansion exists, that the forcing coefficients arise from a genuine Navier–Stokes profile, that the pressure hierarchy closes, or that a singular solution exists. In particular, it is not a blow-up theorem and does not contradict regularity criteria.

## Reproducibility

Run `python3 -B research/check_dss_periodic_resolvent_sobolev.py`. The checker uses exact rational arithmetic on finite Fourier sums to verify the modewise estimate, sharpness at the first harmonic, and derivative multiplier bound.
