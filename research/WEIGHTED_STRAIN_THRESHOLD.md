# Necessary weighted strain threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** exact conditional consequence of the periodic enstrophy identity; not a profile existence or blow-up theorem.

## 1. Setup

Let $W(s,y)$ be a smooth, divergence-free, spatially decaying solution of the three-dimensional unforced self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0.
\]
Assume $W$ is periodic in $s$ with period $S>0$ and all integrations by parts below are justified. Define
\[
G(s)=\|\nabla W(s)\|_2^2,\quad
D(s)=\|\Delta W(s)\|_2^2,\quad
\sigma(s)=\|\nabla W(s)\|_\infty.
\]
The previously derived enstrophy identity is
\[
\tfrac12G'(s)+\nu D(s)+N(s)+\tfrac14G(s)=0,
\]
where
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
Period averaging removes $G'$ and gives
\[
-\langle N\rangle=\nu\langle D\rangle+\tfrac14\langle G\rangle.
\]

## 2. Pointwise cubic bound

For a matrix $A=\nabla W(y)$, write the cubic contraction as
\[
C(A)=\sum_{i,j,k} A_{jk}A_{ik}A_{ji}
=\langle AA^{\mathsf T},A\rangle_F.
\]
The equality follows by summing first over $k$:
$\sum_k A_{jk}A_{ik}=(AA^{\mathsf T})_{ji}$.
Frobenius Cauchy--Schwarz and Schatten-norm submultiplicativity then give
\[
|C(A)|\leq\|AA^{\mathsf T}\|_F\|A\|_F
\leq\|A\|_F^2\|A\|_F=\|A\|_F^3.
\]
This matrix argument is dimension-independent and does not require $A$ to be symmetric or trace-free. Consequently,
\[
|N(s)|\leq\int |\nabla W|^3dy
\leq\|\nabla W(s)\|_\infty
       \int|\nabla W|^2dy
=\sigma(s)G(s).
\]
Combining this with the averaged identity yields the necessary inequality
\[
\boxed{
\langle\sigma G\rangle
\geq \nu\langle D\rangle+\tfrac14\langle G\rangle.
}
\]
If $\langle G\rangle>0$, division gives
\[
\boxed{
\frac{\langle\sigma G\rangle}{\langle G\rangle}
\geq \frac14+
\nu\frac{\langle D\rangle}{\langle G\rangle}.
}
\]
The left side is the similarity-time average of the $L^\infty$ strain magnitude weighted by enstrophy. Thus a nontrivial smooth, decaying, periodic profile must sustain at least a quarter-unit weighted strain in similarity time, with an additional strictly positive viscous penalty unless $D$ vanishes almost everywhere.

## 3. Interpretation and limits

This is a necessary condition, not a contradiction. The strain can be large, and the estimate is not known to be incompatible with the profile hypotheses in the paper. It supplies a compact diagnostic for any proposed profile or numerical certificate:

1. Compute $G(s)$, $D(s)$, $\sigma(s)$ over a complete similarity period.
2. Independently compute $N(s)$ from its cubic-gradient expression.
3. Verify the signed period identity and the boxed weighted-strain inequality with outward-rounded error bounds.
4. If a rigorously certified upper bound on $\langle\sigma G\rangle$ lies below a rigorous lower bound on $\nu\langle D\rangle+\frac14\langle G\rangle$, that candidate profile is excluded under these hypotheses.
5. Passing the inequality does not establish existence, stability, or a solution from admissible initial data.

The hypotheses are stronger than the bare pointwise critical tail bound $|W(y)|=O(|y|^{-1})$: spatial decay must justify the enstrophy integrations by parts. This result must not be applied to a profile with an uncontrolled far-field boundary term.

## 4. Proof status

The only new step beyond the period-averaged enstrophy identity is the elementary estimate $|N(s)|\leq\sigma(s)G(s)$. The inequality is exact under the stated regularity and integrability assumptions. No numerical certificate is claimed, and no unforced blow-up theorem follows from it.
