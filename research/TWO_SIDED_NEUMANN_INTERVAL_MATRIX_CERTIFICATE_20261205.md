# Two-sided Neumann certificate for interval-matrix invertibility

**Date:** 2026-12-05
**Classification:** proved finite-dimensional lemma with exact-rational interval implementation.
**Target:** improve the independent matrix-invertibility check used by computer-assisted Navier–Stokes profile certificates.

## 1. The two orientations

Let \(V\in\mathbb R^{n\times n}\) range over a supplied interval matrix enclosure and let \(B\in\mathbb Q^{n\times n}\) be a rational approximate inverse. Compute outward interval enclosures of both

\[
R_R=I-VB,\qquad R_L=I-BV.
\]

Let

\[
q_R\geq\|R_R\|_\infty,
\qquad
q_L\geq\|R_L\|_\infty.
\]

If \(q_R<1\), then \(VB=I-R_R\) is invertible by the Neumann series. Since the matrices are square, \(V\) is invertible and

\[
V^{-1}=B(VB)^{-1},
\qquad
\|V^{-1}\|_\infty\leq\frac{\|B\|_\infty}{1-q_R}.
\]

If instead \(q_L<1\), then \(BV=I-R_L\) is invertible, so

\[
V^{-1}=(BV)^{-1}B,
\qquad
\|V^{-1}\|_\infty\leq\frac{\|B\|_\infty}{1-q_L}.
\]

Thus either orientation is sufficient. If both pass, select the smaller valid inverse bound, equivalently the smaller of \(q_R\) and \(q_L\). If neither is below one, report inconclusive.

## 2. Why checking both sides helps

The induced infinity norm is not invariant under swapping the order of two noncommuting matrices. The matrices \(VB\) and \(BV\) have the same nonzero eigenvalues, but their infinity norms can differ substantially.

For example, take exact point matrices

\[
V=\begin{pmatrix}10&0\\0&1/10\end{pmatrix},
\qquad
B=\begin{pmatrix}1/10&1\\0&10\end{pmatrix}.
\]

Then

\[
VB=\begin{pmatrix}1&10\\0&1\end{pmatrix},
\qquad
BV=\begin{pmatrix}1&1/10\\0&1\end{pmatrix}.
\]

Consequently,

\[
q_R=\|I-VB\|_\infty=10,
\qquad
q_L=\|I-BV\|_\infty=1/10.
\]

The right-sided test is inconclusive, but the left-sided test certifies invertibility. Since \(\|B\|_\infty=10\), it yields

\[
\|V^{-1}\|_\infty\leq
\frac{10}{1-1/10}=\frac{100}{9}.
\]

The actual inverse norm is 10, so the bound is valid.

The existing uncertain 2x2 regression also exercises the case where both sides pass but the right residual is tighter: \(q_R=1/200\) and \(q_L=3/500\).

## 3. Exact interval computation

The right product \(VB\) scales interval entries of \(V\) by rational entries of \(B\). The left product \(BV\) scales interval entries of \(V\) by the corresponding rational entries on the left. Both are computed with exact Fraction endpoints and outward closed-interval arithmetic.

The result reports:
- both residual norm upper bounds;
- both candidate inverse-norm bounds, where certified;
- the selected orientation;
- the selected residual and inverse-norm bound.

The selection is deterministic: the smaller certified inverse bound wins; ties select the right orientation.

## 4. Validation and limits

The Moana pack tests:
- both orientations on the synthetic interval example;
- exact point-matrix inversion;
- a left-only success where the right residual has norm 10;
- failure when both residual bounds equal one;
- malformed matrices, interval endpoints, rationals, JSON and evidence.

This proves a conditional finite-dimensional statement about every matrix in the supplied interval box. It does not validate the source of the interval enclosure, rehash external certificate evidence, map the matrix to a specific Appendix B/Lean field, reconstruct the missing profile certificate, or prove Navier–Stokes blow-up.
