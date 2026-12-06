# A DSS decay-constant compatibility obstruction

**Date:** 2026-12-06
**Classification:** conditional necessary inequality; not a profile construction.

## Hypotheses

Let \(W(s,y)\) be a smooth, divergence-free, similarity-periodic profile on \([0,P]\times\mathbb R^3\). Put
\[
\Omega=\nabla\times W,\quad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
B(s)=\|\Omega(s)\|_2^2,\quad
A(s)=\|\nabla\Omega(s)\|_2^2.
\]
Assume uniform decay bounds in Frobenius norm
\[
|\Omega(s,y)|\le C_\Omega(1+|y|)^{-2},\qquad
|\nabla W(s,y)|_F\le C_1(1+|y|)^{-2},
\]
and a phase-uniform nontriviality bound \(B(s)\ge b_*>0\). Assume also
\[
|\nabla^2W(s,y)|_F\le C_2(1+|y|)^{-3}.
\]
The Hessian estimate implies \(A(s)\le4\pi C_2^2/15\), by the Hessian-to-enstrophy lemma. Suppose the period-averaged enstrophy identity is justified:
\[
\int_0^P\!\int\Omega\cdot S\Omega
=\nu\int_0^P A(s)\,ds+\tfrac14\int_0^P B(s)\,ds.
\tag{1}
\]

Define
\[
R=\max\left\{1,\frac{176}{7}\frac{C_\Omega^2}{b_*}\right\},
\qquad \gamma=\frac1{8R^2},
\qquad m=\frac14+\nu\gamma.
\tag{2}
\]
The tail-localized Hardy lemma gives \(A(s)\ge\gamma B(s)\).

## Necessary compatibility inequality

For every vector \(z\), \(z\cdot Sz\le |S|_{op}|z|^2\le|S|_F|z|^2\). Since symmetrization is contractive in Frobenius norm,
\[
|S|_F\le|\nabla W|_F.
\]
Consequently,
\[
\Omega\cdot S\Omega
\le C_1C_\Omega^2(1+|y|)^{-6}.
\]
The exact radial integral is
\[
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy
=4\pi\int_0^\infty\frac{r^2}{(1+r)^6}\,dr
=\frac{2\pi}{15}.
\]
Thus the left side of (1) is at most \((2\pi/15)PC_1C_\Omega^2\). On the other hand, the Hardy gap and \(B(s)\ge b_*\) make the right side at least \(mPb_*\). Cancelling \(P>0\) yields
\[
\boxed{\left(\frac14+\nu\gamma\right)b_*
\le\frac{2\pi}{15}C_1C_\Omega^2
<\frac{44}{105}C_1C_\Omega^2.}
\tag{3}
\]
Therefore the fully rational certificate test
\[
\boxed{\left(\frac14+\nu\gamma\right)b_*
\le\frac{44}{105}C_1C_\Omega^2}
\tag{4}
\]
is necessary. If certified upper/lower bounds violate (4), no profile satisfying all the stated hypotheses and identity can exist.

Equivalently,
\[
C_1C_\Omega^2
\ge\frac{105}{44}\left(\frac14+\nu\gamma\right)b_*.
\]
This combines the vorticity-tail localization, Hessian-based finite enstrophy dissipation, and strain production identity into a single inexpensive pre-screen for candidate DSS certificates.

## Scope and proof obligations

This is only a necessary compatibility condition. Satisfying (4) does not imply a profile exists. Violating it rules out only profiles satisfying all the stated decay, nontriviality, and averaged-identity hypotheses. The actual candidate must still establish the Hessian and gradient envelopes, phase-uniform enstrophy lower bound, and all cutoff/pressure flux limits. No unforced blow-up conclusion follows from this inequality alone.
