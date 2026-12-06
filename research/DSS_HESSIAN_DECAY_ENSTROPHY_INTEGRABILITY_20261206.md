# Second-derivative decay implies finite DSS enstrophy dissipation

**Date:** 2026-12-06
**Classification:** conditional analytic bridge lemma; not a profile existence result.

## Statement

Let \(W:[0,P]\times\mathbb R^3\to\mathbb R^3\) be smooth and suppose its full spatial Hessian, measured in the Euclidean Frobenius norm, obeys the uniform bound
\[
|\nabla^2 W(s,y)|_F\le C_2(1+|y|)^{-3}
\quad (0\le s\le P,\ y\in\mathbb R^3).
\tag{1}
\]
With \(\Omega=\nabla\times W\) and \(A(s)=\|\nabla\Omega(s)\|_2^2\), one has
\[
\boxed{A(s)\le\frac{4\pi}{15}C_2^2
\quad\text{for every }s,}
\tag{2}
\]
and hence
\[
\boxed{\int_0^P A(s)\,ds\le\frac{4\pi P}{15}C_2^2<\infty.}
\tag{3}
\]
Thus a uniform \((1+|y|)^{-3}\) Hessian envelope is a sufficient, explicit condition for the finite enstrophy-dissipation hypothesis used in the tail-localized Hardy gap.

## Proof

For each spatial direction \(\ell\), the vector field \(\partial_\ell W\) satisfies
\[
\nabla\times(\partial_\ell W)=\partial_\ell\Omega.
\]
The pointwise curl estimate \(|\nabla\times v|^2\le2|\nabla v|_F^2\), summed over \(\ell\), gives
\[
|\nabla\Omega|_F^2
=\sum_\ell|\nabla\times(\partial_\ell W)|^2
\le2|\nabla^2W|_F^2.
\]
Using (1) and spherical coordinates,
\[
\begin{aligned}
A(s)
&\le2C_2^2\int_{\mathbb R^3}(1+|y|)^{-6}\,dy\\
&=8\pi C_2^2\int_0^\infty\frac{r^2}{(1+r)^6}\,dr\\
&=8\pi C_2^2 B(3,3)
=\frac{4\pi}{15}C_2^2,
\end{aligned}
\]
since \(B(3,3)=\Gamma(3)\Gamma(3)/\Gamma(6)=1/30\). Integrating in phase proves (3).

## Interaction with the tail-localized Hardy gap

If, in addition, the vorticity tail envelope, positive phase-uniform enstrophy, and justified averaged enstrophy identity in \(DSS_TAIL_LOCALIZED_HARDY_ENSTROPHY_GAP_20261206.md\) hold, then (3) supplies the finite-dissipation condition in that lemma. It does not by itself justify the cutoff passage in the averaged identity; pressure, transport, and boundary-flux terms still require their own estimates.

## Scope

This proves a sufficient implication from an explicit uniform Hessian decay estimate. It does not prove that the candidate discretely self-similar profile has such a bound, does not verify a numerical certificate, and does not establish a Navier–Stokes singularity. The next step is to compare the actual profile regularity theorem/certificate with (1), including uniformity in the similarity phase.
