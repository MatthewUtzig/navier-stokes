# Pointwise Kato sharpness for divergence-free symmetric gradients

**Date:** 2026-12-05  
**Status:** exact local counterexample to any uniform pointwise Kato improvement.

## Result

There is no constant \(\kappa<1\) such that every smooth compactly
supported divergence-free velocity field in \(\mathbb R^3\), with
\(S=\operatorname{sym}\nabla u\), satisfies the pointwise estimate
\[
|\nabla |S||^2\leq\kappa |\nabla S|^2.
\]
The ordinary Kato constant one is pointwise sharp even in the
divergence-free symmetric-gradient class.

## Explicit construction

Choose constants \(a>0\), \(c\ne0\), and put
\(\phi(x_3)=a+cx_3\). Define the vector potential
\[
A(x)=\left(
0,\frac c2\left(x_1x_2^2-\frac{x_1^3}{3}\right),
x_1x_2(a+cx_3)
\right).
\]
Its curl is
\[
u=\nabla\times A
=\left(x_1\phi,-x_2\phi,
\frac c2(x_2^2-x_1^2)\right).
\]
Thus \(\nabla\cdot u=0\). Direct differentiation gives
\[
S=\operatorname{sym}\nabla u
=\begin{pmatrix}
\phi&0&0\\
0&-\phi&0\\
0&0&0
\end{pmatrix},
\qquad
\partial_1S=\partial_2S=0,
\qquad
\partial_3S=\begin{pmatrix}
c&0&0\\
0&-c&0\\
0&0&0
\end{pmatrix}.
\]
At every point where \(\phi\ne0\),
\[
|S|^2=2\phi^2,\qquad
|\nabla S|^2=2c^2,
\qquad
|\nabla |S||^2=2c^2.
\]
Hence equality holds in Kato's inequality.

To obtain a compactly supported example, take
\(\chi\in C_c^\infty\) equal to one on a ball and define
\(u_\chi=\nabla\times(\chi A)\). This field is smooth,
compactly supported and divergence-free, and agrees with \(u\) on
the ball where \(\chi=1\). The pointwise equality therefore persists
there.

## Consequence for the DSS Sobolev estimate

The strain Sobolev step
\[
\|S\|_6\leq C_S\|\nabla S\|_2
\]
cannot be improved by replacing Kato's pointwise factor one with a
uniform factor \(\sqrt\kappa<1\), even after imposing
divergence-free velocity and symmetric-gradient compatibility.

This does **not** prove that the global Sobolev constant is optimal on
the restricted class. A stronger inequality could still exploit global
integrability, decay, or the DSS profile equation. It does show that
the next improvement must be global rather than a pointwise Kato
refinement.

## Reproduction

Run:

```bash
python3 -B research/check_kato_sharpness_divfree_strain.py
```

The exact-rational checker verifies the divergence, strain, derivative
norms, and equality in the pointwise Kato quotient at several rational
points. The compact-support conclusion follows from the explicit curl
cutoff construction above.
