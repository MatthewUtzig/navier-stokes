# Weighted Neumann certificate for interval-matrix invertibility

**Date:** 2026-12-05
**Classification:** proved finite-dimensional lemma with exact-rational weights and interval bounds.
**Target:** strengthen the two-sided Neumann certificate for nonnormal matrices in computer-assisted Navier–Stokes profile verification.

## 1. Weighted induced infinity norm

Let \(w=(w_1,\ldots,w_n)\) have strictly positive rational entries and set \(D=\operatorname{diag}(w)\). Define

\[
\|A\|_{\infty,w}:=\|D^{-1}AD\|_\infty
=\max_i\frac{1}{w_i}\sum_j |A_{ij}|w_j.
\]

For an interval matrix \(R\), the checker computes the rigorous upper bound

\[
q_w=\max_i\frac{1}{w_i}
\sum_j \sup_{r\in R_{ij}}|r|\,w_j.
\]

All endpoints and weights are rational, so the row sums, divisions and comparisons are exact.

## 2. Weighted Neumann theorem and conversion to the ordinary norm

Suppose \(q_w\geq\|D^{-1}RD\|_\infty<1\). Then the Neumann series converges and

\[
(I-R)^{-1}=\sum_{k=0}^{\infty}R^k.
\]

Let \(\kappa_w=w_{\max}/w_{\min}\). For every \(k\geq1\),

\[
\|R^k\|_\infty
=\|D(D^{-1}RD)^kD^{-1}\|_\infty
\leq \kappa_w q_w^k.
\]

Keeping the identity term separate gives the ordinary induced-norm bound

\[
\|(I-R)^{-1}\|_\infty
\leq 1+\kappa_w\frac{q_w}{1-q_w}.
\]

For either matrix-product orientation, this yields

\[
\|V^{-1}\|_\infty
\leq \|B\|_\infty
\left(1+\kappa_w\frac{q_w}{1-q_w}\right).
\]

When all weights equal one, \(\kappa_w=1\) and this reduces to the ordinary Neumann bound \(\|B\|_\infty/(1-q_w)\).

The verifier checks the unweighted and supplied weighted criteria for both \(I-VB\) and \(I-BV\), then selects the smallest valid ordinary infinity-norm inverse bound. A bad weight vector cannot invalidate a valid unweighted certificate.

## 3. Exact example where weighting helps

Take

\[
V=I,\qquad
B=\begin{pmatrix}1&-11/10\\-1/100&1\end{pmatrix},
\qquad
w=(10,1).
\]

Then

\[
R=I-VB=I-B=
\begin{pmatrix}0&11/10\\1/100&0\end{pmatrix}.
\]

The ordinary infinity norm is

\[
\|R\|_\infty=11/10>1,
\]

so the unweighted Neumann test is inconclusive.

The weighted bound is

\[
q_w=\max(11/100,1/10)=11/100<1,
\qquad \kappa_w=10.
\]

Since \(\|B\|_\infty=21/10\), the certified inverse bound is

\[
\|V^{-1}\|_\infty
\leq\frac{21}{10}
\left(1+10\frac{11/100}{89/100}\right)
=\frac{4179}{890}.
\]

The exact inverse here is \(V^{-1}=I\), so the bound is valid. The example demonstrates that a rational diagonal weight can certify a matrix for which the unweighted row-sum test fails.

## 4. Certificate and implementation requirements

Weights are optional input. If omitted, the checker uses the all-ones vector. If supplied, there must be exactly one strictly positive canonical rational weight per matrix dimension. Zero, negative, malformed, noncanonical, oversized or dimension-mismatched weights are rejected.

The result records:
- the actual weight vector and its condition ratio;
- unweighted and weighted residual bounds for both orientations;
- the selected orientation and norm;
- the selected ordinary infinity-norm inverse bound.

The verifier does not trust a caller-supplied residual norm or condition ratio.

## 5. Scope and limitations

This is a finite-dimensional theorem conditional on the supplied interval enclosure. It does not optimize weights, validate the source of the interval box, map the matrix to a specific Appendix B/Lean field, reproduce the missing certificate, or prove a DSS profile or Navier–Stokes blow-up. Weight optimization may be performed externally, but only the supplied positive rational vector and checker-computed bounds are trusted.
