# Floquet-shifted periodic resolvent for skew-adjoint mode coupling

Date: 2026-12-05
Status: exact finite-dimensional coefficient lemma; conditional application to relative-periodic DSS expansions. Not a profile existence or blow-up theorem.

## Motivation

A scalar periodic coefficient equation has Fourier denominators lambda + i k omega. In a co-moving frame with a residual spatial rotation/isometry, angular modes can acquire an additional skew-adjoint phase generator. Treating that term as if it were absent can create a false nonresonant gap. The correct denominator is shifted by the generator's eigenfrequency.

## Lemma

Let S>0, omega=2 pi/S, lambda in R, and K be a constant skew-Hermitian n-by-n matrix. Write its unitary spectral decomposition as K v_j = i kappa_j v_j, with kappa_j real. Let c,F be S-periodic C^n-valued functions satisfying

  c'(s) + (lambda I + K)c(s) = F(s).

For Fourier coefficients at integer mode m,

  c_{j,m} = F_{j,m} / (lambda + i(m omega + kappa_j))

whenever the denominator is nonzero.

Define the Floquet gap

  delta = inf_{j,m in Z} sqrt(lambda^2 + (m omega + kappa_j)^2).

If delta>0, then for every r>=0,

  ||c||_{H^r_per} <= delta^(-1) ||F||_{H^r_per}.

The constant delta^(-1) is the exact operator norm of the inverse on H^r, with equality on a minimizing eigenmode/Fourier mode when the infimum is attained. The derivative obeys

  ||c'||_{H^r_per} <= (1 + kappa_max/delta) ||F||_{H^r_per},

where kappa_max=max_j |kappa_j|.

## Resonant case

If lambda=0 and m omega + kappa_j=0 for some pair (j,m), periodic solvability requires F_{j,m}=0 for every resonant pair. The corresponding homogeneous coefficient c_{j,m} is free. On the orthogonal complement of the resonant subspace, replace delta by the infimum over nonresonant pairs; a bounded inverse exists exactly when that reduced gap is positive.

If lambda != 0, delta>=|lambda|, so no exact resonance occurs. However, the sharper scalar nonzero-mode bound sqrt(lambda^2+omega^2) does not automatically survive: a shifted angular frequency kappa_j can cancel m omega. The correct gap is the distance of the shifted spectrum to zero.

## Proof

Since K is skew-Hermitian, it is unitarily diagonalizable with eigenvalues i kappa_j. Expand c and F in the orthonormal eigenbasis and in periodic Fourier modes. The equation becomes

  (lambda + i(m omega + kappa_j)) c_{j,m}=F_{j,m}.

Taking absolute values gives |c_{j,m}| <= delta^(-1)|F_{j,m}|. Multiply by the common H^r Fourier weight, square, and sum over j,m. Parseval yields the estimate. The operator norm is the supremum of the reciprocal denominators, hence delta^(-1).

For the derivative, use
|m omega| <= |m omega + kappa_j| + |kappa_j|
<= |lambda+i(m omega+kappa_j)| + kappa_max.
Dividing by the denominator and using its lower bound delta gives the stated estimate.

At a zero denominator, the coefficient equation reduces to 0=F_{j,m}; this is the exact solvability condition, and c_{j,m} is unconstrained. Removing those modes gives the reduced inverse statement.

## DSS interpretation

For a relative-periodic profile whose return map includes a fixed spatial rotation, angular Fourier/spherical-harmonic sectors may carry a skew-adjoint phase generator. The scalar estimate from the untwisted coefficient equation must then be replaced by this Floquet-shifted gap. Before using periodicity to infer coefficient stationarity or bounded response, identify the co-moving frame and calculate the angular phase spectrum.

This lemma is a coefficient-level diagnostic only. It does not establish that a relative-periodic Navier–Stokes profile exists, that its asymptotic expansion converges, that the pressure hierarchy closes, or that any solution blows up. It supplies a precise resonance test for a class of finite-dimensional periodic coefficient systems.
