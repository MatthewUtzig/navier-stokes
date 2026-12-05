# Exact interval-matrix nonsingularity witness for Appendix B

**Status:** reusable exact-rational verifier primitive; not yet wired into the external certificate schema. No actual Appendix B certificate or V-matrix data are available to test.

## 1. Why this matters

In Section 7.2, the paper requires a real invertible \(n\times n\) matrix \(V\). The fixed-point argument uses invertibility to infer from
\[
V_j\cdot(\beta^a(\alpha)+\beta)=0\quad (1\leq j\leq n)
\]
that \(\beta^a(\alpha)+\beta=0\). This is a substantive hypothesis, not a cosmetic field. See the [preprint PDF](https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf), Section 7.2 and equation (7.30).

The independent verifier [JCMax1A1/ns-cert-verifier](https://github.com/JCMax1A1/ns-cert-verifier) currently accepts V_invertible: true as an input assertion; its dummy certificate sets this flag directly. Its [open PR #1](https://github.com/JCMax1A1/ns-cert-verifier/pull/1) improves interval comparison semantics and CI coverage, but its VERIFIER_SCOPE.md still lists matrix invertibility as an outstanding input assertion. A Boolean flag does not verify the matrix.

## 2. Exact interval Neumann criterion

Let [A] be a nonempty square matrix whose entries are closed rational intervals. Let \(A_0\) be the entrywise midpoint matrix. If \(A_0\) is invertible, compute its inverse \(R=A_0^{-1}\) exactly over \(\mathbb Q\).

Use exact interval arithmetic to enclose
\[
B=I-R[A].
\]
Choose positive rational weights \(w_i>0\) (the default is \(w_i=1\)) and define the induced weighted infinity norm by
\[
\|x\|_{\infty,w}=\max_i\frac{|x_i|}{w_i},\qquad
q_w=\max_i\frac{1}{w_i}\sum_j w_j\sup\{|b|:b\in B_{ij}\}.
\]
If
\[
\boxed{q_w<1,}
\]
then every point matrix \(A\in[A]\) is invertible. Setting all weights to one recovers the ordinary infinity-norm test.

**Proof.** For every represented matrix \(A\), the interval enclosure gives
\(\|I-RA\|_\infty\leq q<1\). Hence
\(RA=I-(I-RA)\) is invertible by the Neumann series. Since \(R=A_0^{-1}\) is invertible, \(A\) is invertible. All calculations of \(A_0^{-1}\), interval products, absolute endpoint bounds and \(q\) are exact rational operations.

This is a sufficient test, not a necessary one. If the midpoint is singular (and no usable preconditioner is supplied) or \(q_w\geq1\), the result is **inconclusive**, not a proof that the true matrix is singular.

For example, with \(A=\begin{pmatrix}1&-10\\-1/1000&1\end{pmatrix}\) and the exact preconditioner \(R=I\), the ordinary infinity-norm bound is 10 and is inconclusive. The rational weights \(w=(100,1)\) give \(q_w=1/10<1\), certifying invertibility. This illustrates why weighted norms are useful for badly scaled certificate matrices.

## 3. Implementation and regression coverage

interval_matrix_nonsingularity.py implements the criterion with fractions.Fraction; binary floats and booleans are rejected. It computes the midpoint inverse by exact Gauss–Jordan elimination and uses signed interval scaling, addition and the induced infinity-norm bound.

The seven regression tests cover:
- exact identity;
- a small interval box around identity;
- a nontrivial rational preconditioner;
- an interval box containing a singular matrix;
- a singular midpoint (which must not produce a false pass);
- rejection of binary floats;
- malformed dimensions and reversed endpoints.

The checker deliberately prefers an inconclusive result over an unsupported invertibility claim.

## 4. Integration contract for the certificate

When the actual certificate is available, the verifier should:
1. parse every entry of \(V\) as an outward enclosure with exact rational endpoints (or convert Arb balls to certified rational endpoint bounds);
2. call this checker on the complete square \(V\)-matrix;
3. accept the \(V\)-invertibility obligation only when the returned status is certified;
4. report \(q\), the exact rational preconditioner and the residual enclosure in the verification receipt;
5. reject a bare V_invertible Boolean as evidence.

If the test is inconclusive, refine the entry enclosures or supply a better rational preconditioner; do not silently accept the input flag.

## 5. Scope

This closes one verifier-design gap by supplying a sound sufficient criterion. It does not reconstruct the missing matrix \(V\), verify the remaining Appendix B inequalities, or validate the profile. A passing synthetic regression is not a run of the paper's certificate.
