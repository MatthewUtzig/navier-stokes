# Divergence-free realization of the borderline log-log tail obstruction

**Date:** 2026-12-05
**Status:** exact kinematic construction; not a solution or profile of Navier–Stokes.

## Objective

Strengthen the log-log remainder example by showing that the obstruction is not caused merely by violating incompressibility. Construct a smooth divergence-free vector field on \(\mathbb R^3\) whose far-field expansion has a remainder \(o(r^{-2})\) but whose renormalized cutoff-energy remainder grows like \(\log\log R\).

## Angular field

Fix a nonzero constant vector \(e\in\mathbb R^3\) and define
\[
V(\theta)=e\times\theta,\qquad \theta\in S^2.
\]
This is tangential to the sphere and is a rotational Killing field, hence
\[
V\cdot\theta=0,\qquad \operatorname{div}_{S^2}V=0.
\]
For any radial scalar function \(g(r)\), the field \(g(r)V(\theta)\) is divergence-free on \(r>0\): its radial component is zero and its tangential surface divergence is zero. In particular, both \(r^{-1}V\) and \(r^{-2}(\log r)^{-1}V\) are divergence-free.

Choose \(1<r_1<r_0\) and a smooth radial function \(\phi\) with \(\phi=0\) for \(r\le r_1\) and \(\phi=1\) for \(r\ge r_0\). This keeps the support away from the logarithmic singularity at \(r=1\). Set
\[
W(x)=\phi(|x|)\left(|x|^{-1}
+\frac{|x|^{-2}}{\log |x|}\right)V\left(\frac{x}{|x|}\right),
\]
interpreting the expression as zero near the origin. Then \(W\in C^\infty(\mathbb R^3;\mathbb R^3)\) and \(\nabla\cdot W=0\).

## Exact angular cross moment

Take \(A=C=V\) and \(B=0\). Rotating coordinates so \(e=|e|e_3\),
\[
|V(\theta)|^2=|e|^2\sin^2\vartheta.
\]
Therefore
\[
c=\int_{S^2}A\cdot C\,d\theta
=|e|^2\int_0^{2\pi}\!d\varphi
\int_0^\pi\sin^3\vartheta\,d\vartheta
=\frac{8\pi}{3}|e|^2>0.
\]

For \(r\ge r_0\),
\[
W=r^{-1}A+r^{-2}B+q,\qquad
q=\frac{r^{-2}}{\log r}C=o(r^{-2}).
\]
The cross term between the leading tail and \(q\), after the radial volume factor, is exactly
\[
2\int_{r_0}^{R}r^2\int_{S^2}r^{-1}A\cdot q\,d\theta\,dr
=2c\int_{r_0}^{R}\frac{dr}{r\log r}
=\frac{16\pi}{3}|e|^2
\bigl(\log\log R-\log\log r_0\bigr).
\]
The \(|q|^2\) contribution is integrable because its radial density is proportional to \(r^{-2}(\log r)^{-2}\). The fixed smooth cutoff transition contributes a bounded term. Thus the renormalized remainder is unbounded although the field is smooth, divergence-free, and has the stated two-term-plus-little-o far-field expansion.

## Scope and consequence

This proves that incompressibility alone does not repair the invalid implication
\[
q=o(r^{-2})\quad\Longrightarrow\quad
E_R+D_R=2a\log R+O(1).
\]
The obstruction survives within smooth divergence-free vector fields. It is still only a kinematic/asymptotic example: this field is not asserted to solve the stationary or self-similar Navier–Stokes profile equation, satisfy its pressure equation, or meet any certificate hypotheses.

Accordingly, a candidate-profile proof must obtain the L1 renormalized-density condition from the profile PDE and its estimates; divergence-free structure alone is insufficient.
