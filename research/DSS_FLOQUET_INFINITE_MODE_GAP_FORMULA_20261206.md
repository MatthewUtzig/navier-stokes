# Exact formula for the infinite temporal-mode Floquet gap

Date: 2026-12-06

For a fixed skew-Hermitian generator with eigenvalues (i\kappa_j), the temporal Fourier modes are indexed by all (m\in\mathbb Z). The shifted resolvent gap is
[
\delta=\inf_{j,m}\sqrt{\lambda^2+(m\omega+\kappa_j)^2}.
]
Since the eigenvalue set is finite and (\omega>0), minimization over each integer lattice can be done exactly:
[
\boxed{\delta^2=\lambda^2+
\min_j\operatorname{dist}(\kappa_j,\omega\mathbb Z)^2.}
]
For rational (\kappa_j,\omega), the nearest lattice point is one of
(n=\lfloor-\kappa_j/\omega\rfloor) or (n+1). Thus the gap is exactly computable using rational arithmetic, without truncating the Fourier index.

## Consequences

1. (\delta=0) exactly when (\lambda=0) and some angular eigenfrequency belongs to (\omega\mathbb Z).
2. The gap is invariant under (\kappa_j\mapsto\kappa_j+n\omega), as expected from relabeling temporal Fourier modes.
3. A finite Fourier truncation can miss the minimizing mode unless the truncation includes the nearest lattice index. The closed formula avoids that failure mode.

The checker compares the closed formula with broad exact brute-force windows and tests negative frequencies, ties, integer-shift invariance, and resonance.

## Scope

This is an exact finite-dimensional spectral calculation for a constant skew-Hermitian generator. It does not certify a PDE coefficient expansion, an infinite-dimensional angular operator with continuous spectrum, or any Navier–Stokes singularity.
