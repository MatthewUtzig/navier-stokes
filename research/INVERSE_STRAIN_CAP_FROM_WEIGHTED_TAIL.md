# Inverting the vorticity-weighted strain-tail test

**Date:** 2026-12-05  
**Status:** exact necessary bound under the periodic-profile enstrophy identity and a certified weighted tail fraction; not a profile construction or blow-up theorem.

Let \(S=(\nabla W+\nabla W^T)/2\), \(\lambda=\lambda_{\max}(S)\), and let \(d\mu=|\Omega|^2\,ds\,dy/(PB)\) be the normalized vorticity-weighted measure over one similarity period. Write
\[
a=\nu A/B,\qquad A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}>0.
\]
The averaged vorticity identity and Rayleigh inequality imply
\[
\mathbb E_\mu[(\lambda-1/4)_+]\ge a.
\]

Fix \(\tau\ge0\), and suppose a validated computation gives
\[
p=\mu\{\lambda>1/4+\tau\}.
\]
If a global bound \(\lambda\le M\) holds, then
\[
(\lambda-1/4)_+\le
\tau+(M-1/4-\tau)\mathbf1_{\{\lambda>1/4+\tau\}}
\]
almost everywhere. Therefore
\[
a\le \tau+(M-1/4-\tau)p.
\]
For \(0\le\tau<a\) and \(p>0\), rearrangement gives the inverse necessary condition
\[
\boxed{M\ge \frac14+\tau+\frac{a-\tau}{p}.}
\]
If \(p=0\) while \(a>\tau\), the profile hypotheses are inconsistent. This is a lower bound on the global principal-strain cap required by a measured tail fraction. For interval computation, use a certified lower bound a_L≤a and upper bound p≤p_U; monotonicity gives the conservative lower bound M≥1/4+τ+(a_L−τ)/p_U whenever τ<a_L and p_U>0. It is useful when a validated profile computation encloses the weighted tail mass more sharply than it encloses the pointwise strain maximum.

The inequality is sharp using only the mean constraint and the two-level distribution with excess equal to \(\tau\) off the tail and equal to \(\tau+(a-\tau)/p\) on the tail, provided that value is the cap. It does not assert realizability by a Navier–Stokes profile.

The tail probability must be certified with respect to the vorticity weight, not ordinary volume. A sampled grid estimate is insufficient without rigorous interpolation, quadrature, and far-field error bounds. The result is a diagnostic/consistency test, not evidence of singularity by itself.

Run python3 research/check_inverse_strain_cap_from_tail.py for exact-rational regression checks.
