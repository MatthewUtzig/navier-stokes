# C1 dilation bound for the annular Bogovskii correction

**Date:** 2026-12-05
**Status:** conditional operator estimate under standard fixed-annulus Bogovskii bounds and profile decay; not a PDE solution or blow-up result.
**Parent:** finite-annulus divergence-free cutoff; moving-cutoff similarity-time derivative budget.

## 1. Purpose

The moving-cutoff derivative estimate previously required a C1 dilation-compatible selection of Bogovskii corrections. This note constructs that selection from one fixed reference-annulus operator and derives the required derivative bound. The key point is to pull every radius-R problem back to the same annulus before differentiating.

## 2. Fixed reference annulus

Let A={1<|xi|<2} in R^3 and let B be a fixed linear Bogovskii right inverse on mean-zero data:
\[
\nabla_\xi\cdot Bh=h,\qquad
\|Bh\|_{H^1(A)}\le C_B\|h\|_{L^2(A)}.
\]
Take a radial cutoff chi_R(y)=chi(|y|/R), with chi=1 for |y|<=R and chi=0 for |y|>=2R. For divergence-free W, set
\[
g_R(y)=\nabla\chi_R(y)\cdot W(y).
\]
Since chi_R W is compactly supported, integral g_R=integral div(chi_R W)=0. Thus the fixed-annulus right inverse is applicable after dilation.

Assume on R<=|y|<=2R:
\[
|W(y)|\le A_0|y|^{-1},\qquad
|\nabla W(y)|\le A_1|y|^{-2}.
\]
Define the pulled-back source
\[
\widetilde g_R(\xi)=R^2g_R(R\xi)
=R\chi'(|\xi|)\frac{\xi}{|\xi|}\cdot W(R\xi).
\]
It has mean zero on A.

## 3. Uniform source and logarithmic derivative bounds

For 1<=|xi|<=2,
\[
|\widetilde g_R(\xi)|\le C A_0.
\]
Differentiating at fixed xi with respect to log R gives
\[
\partial_{\log R}\widetilde g_R
=R\chi'(|\xi|)\frac{\xi}{|\xi|}\cdot W(R\xi)
+R^2\chi'(|\xi|)\frac{\xi}{|\xi|}\cdot
[(\xi\cdot\nabla)W](R\xi).
\]
The first term is O(A0), and the second is O(A1), since |R xi| is comparable to R on A. Consequently
\[
\|\widetilde g_R\|_2+
\|\partial_{\log R}\widetilde g_R\|_2
\le C(A_0+A_1),
\]
uniformly in R. Differentiation is justified if W is C1 on the annular region and the displayed bounds hold uniformly.

## 4. Dilation-compatible correction

Define on the physical annulus A_R={R<|y|<2R}
\[
\widetilde z_R=-B\widetilde g_R,\qquad
z_R(y)=R^{-1}\widetilde z_R(y/R),
\]
and extend z_R by zero. The scaling gives
\[
\nabla_y\cdot z_R(y)
=R^{-2}\nabla_\xi\cdot\widetilde z_R(y/R)
=-g_R(y).
\]
Therefore V_R=chi_R W+z_R is divergence-free. Moreover,
\[
\|z_R\|_2=R^{1/2}\|\widetilde z_R\|_2
\le C_B(A_0+A_1)R^{1/2}.
\]

Because B is fixed and linear,
\[
\|\partial_{\log R}\widetilde z_R\|_{H^1(A)}
\le C_B\|\partial_{\log R}\widetilde g_R\|_2
\le C(A_0+A_1).
\]
At fixed physical y, with xi=y/R,
\[
\partial_{\log R}z_R(y)
=R^{-1}\left[-\widetilde z_R(\xi)
+\partial_{\log R}\widetilde z_R(\xi)
-(\xi\cdot\nabla_\xi)\widetilde z_R(\xi)\right].
\]
Since |xi|<=2 on A and the H1 bounds control all three terms,
\[
\boxed{\|\partial_{\log R}z_R\|_{L^2(A_R)}
\le C(A_0+A_1)R^{1/2}.}
\]
Thus the C1 dilation-family hypothesis required by the moving-cutoff estimate follows from a fixed-annulus Bogovskii operator and the stated C1 profile decay.

## 5. Consequence for similarity-time motion

For differentiable R(s),
\[
\|\partial_s z_{R(s)}\|_2
\le C(A_0+A_1)\frac{|R_s|}{R}R^{1/2}.
\]
Combining with the explicit cutoff derivative yields
\[
\|\partial_s V_{R(s)}\|_2
\le C(A_0+A_1)\frac{|R_s|}{R}R^{1/2}.
\]
For R(s)=R0 exp(2 kappa s), this is O((A0+A1) kappa exp(kappa s)). The C1-family gap is therefore closed under these assumptions, but the unweighted similarity-L2 growth identified in the preceding note remains. This estimate alone does not make the moving cutoff a small perturbation.

## 6. Scope and remaining obligations

This proves a quantitative derivative bound for the canonical dilation of one fixed Bogovskii operator. It does not prove:
- that the actual candidate profile has the required uniform A0/A1 bounds;
- that the full moving-cutoff Navier–Stokes residual is small in a stability norm;
- that the nonlocal pressure and time derivative can be absorbed together;
- existence of a global finite-energy unforced solution with a singularity.

No blow-up theorem is claimed.
