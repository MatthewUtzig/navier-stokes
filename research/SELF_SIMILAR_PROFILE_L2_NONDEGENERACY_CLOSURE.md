# Self-similar profile \(L^2\) nondegeneracy: quantitative closure

**Date:** 2026-12-05  
**Status:** quantitative profile lower bound proved under the stated uniform vorticity-tail estimate; construction-specific tracking remains to be audited.

## 1. Quantitative profile-gradient mass from enstrophy

Let
\[
B=\frac1S\int_0^S\int_{\mathbb R^3}|\omega(s,y)|^2\,dy\,ds>0.
\]
For a nonzero divergence-free profile decaying at infinity, \(B>0\); otherwise \(\omega=0\), \(\Delta W=0\), and harmonic decay forces \(W=0\).

DSS periodicity up to orthogonal rotation makes \(f(s)=\|\omega(s)\|_2^2\) continuous and \(S\)-periodic. Thus some phase \(s_0\) has \(f(s_0)\ge B\).

If the certificate supplies
\[
|\omega(s,y)|\le C_\omega(1+|y|)^{-2},
\]
then
\[
\int_{|y|>R}|\omega(s_0,y)|^2dy
\le4\pi C_\omega^2\left(
\frac1{1+R}-\frac1{(1+R)^2}+\frac1{3(1+R)^3}
\right).
\]
The parenthesized factor is at most \((1+R)^{-1}\). Hence any
\[
R\ge\max\{0,8\pi C_\omega^2/B-1\}
\]
makes the tail at most \(B/2\), and so
\[
\int_{B_R}|\omega(s_0,y)|^2dy\ge B/2.
\]
Since \(|\nabla W|_F^2\ge|\omega|^2/2\),
\[
\|\nabla W(s_0)\|_{L^2(B_R)}\ge\sqrt B/2.
\]
The orthogonal DSS rotation preserves this norm on \(B_R\), so the same lower bound holds at every \(s_n=s_0+nS\).

## 2. Corrected tracking threshold

The previous closure audit correctly observed that \(L^2\) profile nondegeneracy alone does not imply pointwise gradient blow-up. However, pointwise blow-up is not required to rule out a smooth extension. The local \(L^p\) criterion in LP_TRACKING_TO_SMOOTH_BREAKDOWN.md shows that it suffices to have
\[
\limsup_{n\to\infty}\|\nabla E(s_n)\|_{L^2(B_R)}<\sqrt B/2.
\]
Then for some \(c>0\),
\[
\|\nabla_xu(t_n)\|_{L^2(B_{R\sqrt{\tau_n}})}
\ge c\,\tau_n^{-1/4}\to\infty.
\]
A decaying \(H^1\) tracking error is sufficient; a uniform error bound strictly below \(\sqrt B/2\) is also sufficient.

## 3. Remaining application-specific obligation

The vorticity-tail constant \(C_\omega\), the period enstrophy \(B\), and the resulting radius \(R\) must come from a validated profile certificate, not a sampled grid. The Alpöge–Buckmaster perturbation theorem must then be checked for a local gradient \(L^2(B_R)\) tracking error below \(\sqrt B/2\). Until that exact estimate and the numerical certificate are independently verified, this remains a conditional proof bridge rather than a verified blow-up construction.

The rational tail-integral regression is check_enstrophy_tail_radius.py.
