# Exact weighted physical-norm classification for periodic DSS profiles

**Date:** 2026-12-05  
**Status:** exact measure-theoretic lemma conditional on a periodic profile representation; not a profile construction or blow-up theorem.

## Statement

Let $g:\mathbb R\to[0,\infty)$ be measurable and $P$-periodic, with
$0<M=\int_0^P g(r)\,dr<\infty$. For a similarity-time starting point $s_0$ and real weight exponent $\gamma$, set
\[
I_N(\gamma)=\int_{s_0}^{s_0+NP}e^{\gamma s}g(s)\,ds.
\]
Writing
\[
A_\gamma(s_0)=\int_0^P e^{\gamma r}g(s_0+r)\,dr,
\]
periodicity gives the exact identity
\[
I_N(\gamma)=e^{\gamma s_0}A_\gamma(s_0)
\begin{cases}
\displaystyle\frac{1-e^{\gamma NP}}{1-e^{\gamma P}},&\gamma\ne0,\\[6pt]
N,&\gamma=0.
\end{cases}
\]
For $\gamma<0$, monotone convergence yields
\[
\int_{s_0}^\infty e^{\gamma s}g(s)\,ds
=\frac{e^{\gamma s_0}A_\gamma(s_0)}{1-e^{\gamma P}}<\infty.
\]
For $\gamma=0$, the integral diverges linearly as $NM$. For $\gamma>0$, it diverges geometrically; the weighted contribution of each successive period is multiplied by $e^{\gamma P}$.

## Navier--Stokes interpretation

For $u(t,x)=(T-t)^{-1/2}W(-\log(T-t),x/\sqrt{T-t})$, the physical mixed-norm identity for $D^k u\in L^a_tL^m_x$ has weight
\[
\gamma=\frac a2\left(k+1-\frac dm\right)-1.
\]
If $W$ is periodic (or relative-periodic under a fixed norm-preserving spatial isometry), take $g(s)=\|D_y^kW(s)\|_m^a$. The lemma gives the exact terminal-time integrability classification:
- subcritical side $\gamma<0$: the weighted tail is finite if one-period mass is finite;
- critical side $\gamma=0$: it diverges linearly when the period mass is positive;
- supercritical side $\gamma>0$: it diverges geometrically.

This is a change-of-variables statement, not a regularity contradiction. In particular, critical-norm divergence is compatible with a candidate singularity and does not establish that such a profile exists. A regularity theorem can only be invoked after proving membership in its exact physical function class.

## Proof

Split the integral into periods and write $s=s_0+jP+r$, $0\le r<P$. Then
\[
I_N=e^{\gamma s_0}A_\gamma(s_0)
\sum_{j=0}^{N-1}e^{\gamma jP}.
\]
The finite geometric-series identity gives the formula. The three cases follow from the geometric series and $M>0$.

## Verification boundary

The result assumes measurability, nonnegativity, periodicity of the norm profile, and finite positive period mass. It does not prove any PDE profile bounds, pressure estimates, profile existence, or blow-up.
