# Cutoff proof of the divergence-free curl/gradient L2 identity

**Date:** 2026-12-05  
**Status:** conditional functional-analytic identity under homogeneous Sobolev assumptions; no profile existence or blow-up theorem.

## 1. Statement

Let W be a smooth vector field on R³ with
\[
W\in L^6(\mathbb R^3),\qquad
\nabla W\in L^2(\mathbb R^3),\qquad
\nabla\cdot W=0
\]
in distributions. Then
\[
\boxed{\|\nabla W\|_2^2=\|\nabla\times W\|_2^2.}
\]
More generally, without the divergence-free condition,
\[
\|\nabla W\|_2^2
=\|\nabla\times W\|_2^2+\|\nabla\cdot W\|_2^2.
\]
The identity is valid even when W itself is not in L². This matters for the borderline DSS tail W=O(|y|^{-1}), which is generally not square-integrable but is in L⁶.

## 2. Compactly supported identity

For V∈C_c∞(R³;R³), expansion of the curl gives
\[
\|\nabla\times V\|_2^2
=\|\nabla V\|_2^2
-\sum_{i,j}\int_{\mathbb R^3}
(\partial_iV_j)(\partial_jV_i)\,dx.
\]
Integrating by parts twice, with no boundary term,
\[
\sum_{i,j}\int(\partial_iV_j)(\partial_jV_i)
=-\sum_{i,j}\int V_j\partial_j\partial_iV_i
=\int(\nabla\cdot V)^2.
\]
Therefore
\[
\|\nabla V\|_2^2
=\|\nabla\times V\|_2^2+\|\nabla\cdot V\|_2^2.
\tag{1}
\]

## 3. Cutoff convergence without assuming W∈L²

Choose χ∈C_c∞(B₂), χ=1 on B₁, and set χ_R(x)=χ(x/R), V_R=χ_RW. Then
\[
\nabla V_R-\nabla W
=(\chi_R-1)\nabla W+W\otimes\nabla\chi_R.
\]
The first term tends to zero in L² by the L² tail of ∇W.

For the annular term A_R={R<|x|<2R}, Hölder gives
\[
\begin{aligned}
\|W\nabla\chi_R\|_2^2
&\le \frac{C_\chi^2}{R^2}\int_{A_R}|W|^2\\
&\le \frac{C_\chi^2}{R^2}|A_R|^{2/3}
\left(\int_{A_R}|W|^6\right)^{1/3}\\
&\le C_\chi'\left(\int_{|x|>R}|W|^6\right)^{1/3}
\longrightarrow0.
\end{aligned}
\]
Here |A_R|≤C R³. Thus ∇V_R→∇W in L², and consequently curl V_R→curl W in L².

Since div W=0,
\[
\nabla\cdot V_R=\nabla\chi_R\cdot W.
\]
The same estimate shows div V_R→0 in L². Applying (1) to V_R and taking R→∞ proves the stated identity.

## 4. Explicit rate for the critical DSS envelope

If additionally
\[
|W(x)|\le C_0(1+|x|)^{-1},\qquad
|\nabla W(x)|\le C_1(1+|x|)^{-2},
\]
then for R≥1,
\[
\|(1-\chi_R)\nabla W\|_2^2
\le4\pi C_1^2\int_R^\infty\frac{r^2}{(1+r)^4}\,dr
\le\frac{4\pi C_1^2}{R}.
\]
Also, since |∇χ_R|≤Cχ/R and r²/(1+r)²≤1,
\[
\|W\nabla\chi_R\|_2^2
\le\frac{4\pi C_0^2C_\chi^2}{R^2}
\int_R^{2R}\frac{r^2}{(1+r)^2}\,dr
\le\frac{4\pi C_0^2C_\chi^2}{R}.
\]
Hence
\[
\|\nabla(\chi_RW-W)\|_2
\le 2\sqrt{\frac{\pi}{R}}\,
(C_1+C_0C_\chi).
\]
The same cutoff proves convergence of divergence to zero. This is an explicit O(R^{-1/2}) approximation rate in homogeneous H¹.

## 5. Consequence for the DSS enstrophy floor

For a smooth profile satisfying the displayed DSS tails, W∈L⁶ and ∇W∈L². Thus the exact identity
\[
\|\nabla W(s)\|_2=\|\Omega(s)\|_2
\]
used in the explicit enstrophy floor and physical gradient-rate arguments is justified without assuming W∈L². The identity is purely spatial and does not require the profile equation; only divergence-free structure and the stated integrability are used.

This closes a functional-analytic justification for the curl/gradient equality in the quantitative enstrophy chain. It does not establish the profile's existence, its numerical certificate, the enstrophy evolution identity, or the physical blow-up solution.

**Classification:** proved cutoff identity under the stated Sobolev hypotheses; no blow-up theorem.
