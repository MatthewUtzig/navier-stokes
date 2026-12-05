# Rigorous Neumann certificate for interval-matrix invertibility

**Date:** 2026-12-05
**Classification:** proved finite-dimensional lemma with an exact-rational implementation.
**Evidence boundary:** the lemma does not verify the missing Alpöge–Buckmaster certificate or identify the paper's intended matrix.

## 1. The theorem

Let \(\mathcal V\subset\mathbb R^{n\times n}\) be the set of all real matrices whose entries lie in a supplied closed rational interval matrix. Let \(B\in\mathbb Q^{n\times n}\) be a rational approximate inverse. Use outward interval arithmetic to enclose every entry of

\[
R(V)=I-VB.
\]

Suppose the computed interval enclosure yields

\[
q:=\max_i\sum_j\sup_{r\in R_{ij}}|r|<1.
\]

Then every \(V\in\mathcal V\) is invertible and

\[
\boxed{\|V^{-1}\|_\infty\leq
\frac{\|B\|_\infty}{1-q}.}
\]

Here \(\|\cdot\|_\infty\) is the induced matrix infinity norm.

## 2. Proof

For each admissible \(V\), interval inclusion gives

\[
\|I-VB\|_\infty\leq q<1.
\]

Thus \(VB=I-R(V)\) is invertible by the norm-convergent Neumann series

\[
(VB)^{-1}=\sum_{k=0}^{\infty}R(V)^k,
\qquad
\|(VB)^{-1}\|_\infty\leq\frac{1}{1-q}.
\]

Since \(V\) and \(B\) are square and their product is invertible, both factors are invertible. Also

\[
V^{-1}=B(VB)^{-1}.
\]

Submultiplicativity gives the asserted inverse bound. The same \(q\) works uniformly for every matrix in the interval box, so this certifies the entire box rather than only its midpoint.

The checker computes the residual enclosure and \(q\) itself. It does not accept a caller-supplied residual norm.

## 3. Exact rational interval arithmetic

For an interval \(X=[a,b]\) and rational scalar \(c\),

\[
cX=
\begin{cases}
[ca,cb],&c\geq0,\\
[cb,ca],&c<0.
\end{cases}
\]

Interval addition is endpointwise. Therefore every entry of \(VB\) and \(I-VB\) is enclosed exactly when the input endpoints and \(B\) are rational. The row-sum maximum of endpoint absolute values is a rigorous upper bound for the induced infinity norm.

The checker uses reduced canonical rational strings, exact Fraction arithmetic, strict JSON keys, finite bounded input sizes, and a maximum dimension of 32. The dimension cap is an implementation resource limit, not a mathematical restriction.

## 4. Worked example

Take

\[
V_0=\begin{pmatrix}2&1\\1&1\end{pmatrix},
\qquad
B=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}=V_0^{-1},
\]

and let every entry of \(V\) vary independently by at most \(1/1000\) from the corresponding entry of \(V_0\). Exact interval multiplication gives two row-sum bounds, each equal to

\[
q=\frac{1}{200}<1.
\]

Since \(\|B\|_\infty=3\),

\[
\|V^{-1}\|_\infty
\leq\frac{3}{1-1/200}
=\frac{600}{199}.
\]

The pack's regression test reproduces these fractions exactly. A zero approximate inverse gives \(q=1\) and is rejected as inconclusive.

## 5. Why nonzero and inequality predicates must be separate

For a closed interval \(D=[a,b]\), a proof that \(D\) excludes zero requires

\[
b<0\quad\text{or}\quad a>0.
\]

The statement \(D\neq[0,0]\) is not enough: \([-1,1]\neq[0,0]\), but the first interval contains zero. Touching zero is also not strict separation.

This matters when a certificate uses nonzero coefficients, determinants, or invertibility predicates. An interval wrapper must expose explicit disjointness/zero-exclusion operations, not implement interval inequality as the complement of point equality.

## 6. Relevance to the Navier–Stokes certificate

The public Lean crosswalk records a square frame matrix with a frame_unit obligation. The third-party verifier audit also records a boolean-style V_invertible field. The source-to-certificate mapping between those objects has not been established; they must not be identified by guesswork.

The repository's 2026-12-05 verifier re-audit (ALPOGE_VERIFIER_REAUDIT_20261205.md) reports that upstream revision 6a7d031 fixed a prior Arb constructor defect, but proof-critical binary64 equality, uncertain endpoint ordering, incomplete tree checks, empty-adjoint vacuity, and the asserted V_invertible flag remain audit targets. The actual certificate is still unreleased.

This Neumann certificate is a reusable primitive once the exact matrix, basis, normalization, and theorem field have been mapped. It replaces an asserted boolean with matrix data and a checker-computed strict contraction; it does not by itself fix the other verifier gaps.

## 7. Validation and limits

The Moana pack is under moana-kernel/packs/navier_stokes/interval_matrix_neumann/.

Validation covers:
- exact 2x2 interval example and the bound \(600/199\);
- exact point-matrix case;
- zero/bad approximate inverse;
- strict rejection of the boundary case \(q=1\) as a certificate;
- non-square matrices, reversed intervals, noncanonical rationals, duplicate JSON keys, NaN, oversized inputs, and malformed evidence.

The result is conditional on the supplied interval matrix enclosing the intended real matrix. It does not independently validate the interval source, rehash external evidence, prove a paper-to-Lean correspondence, verify Appendix B as a whole, instantiate the missing certificate, construct a DSS profile, or prove Navier–Stokes blow-up.

A failed \(q<1\) test is inconclusive; it is not evidence that the target matrix is singular.
