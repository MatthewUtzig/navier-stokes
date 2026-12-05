# Riesz-pressure gradient in homogeneous \(H^{-1}\) from an \(L^4\) profile

**Date:** 2026-12-05
**Status:** unconditional functional-analytic lemma under the stated \(L^4\) and pressure-gauge hypotheses; not a profile construction or blow-up theorem.

## 1. Statement

Let \(W:\mathbb R^3\to\mathbb R^3\) be divergence-free and belong to
\(L^4(\mathbb R^3)\). Define the canonical Riesz pressure by
\[
q=\sum_{i,j=1}^3 R_iR_j(W_iW_j),
\]
where \(R_i\) are the \(L^2\)-bounded Riesz transforms (the overall sign
depends on the convention for the Fourier multiplier and is immaterial
for the estimate). Then
\[
q\in L^2(\mathbb R^3),\qquad
\|q\|_2\le \|W\otimes W\|_2=\|W\|_4^2,
\]
and
\[
\boxed{\|\nabla q\|_{\dot H^{-1}}\le \sqrt3\,\|q\|_2
\le \sqrt3\,\|W\|_4^2.}
\]
Here the vector \(\dot H^{-1}\) norm is defined by duality against
\(\dot H^1\) vector fields.

More precisely, for every \(\varphi\in C_c^\infty(\mathbb R^3;\mathbb R^3)\),
\[
|\langle\nabla q,\varphi\rangle|
=\left|\int q\,\nabla\cdot\varphi\,dx\right|
\le \sqrt3\,\|q\|_2\|\nabla\varphi\|_2.
\]
Density extends the estimate to \(\dot H^1\).

## 2. Proof

Since \(W\in L^4\), each tensor component \(W_iW_j\) belongs to \(L^2\).
The double Riesz transform is an order-zero Fourier multiplier with
operator norm at most one on \(L^2\). Hence
\[
\|q\|_2
\le \sum_{i,j}\|R_iR_j(W_iW_j)\|_2
\]
would give a non-sharp factor if estimated termwise. Instead use the
matrix multiplier
\[
\widehat q(\xi)
=-\frac{\xi_i\xi_j}{|\xi|^2}\widehat{(W_iW_j)}(\xi)
\]
with summation over \(i,j\). At each nonzero frequency this is the
contraction of the matrix \(\widehat{W\otimes W}\) against the
rank-one unit matrix \(\xi\otimes\xi/|\xi|^2\), whose Frobenius norm is
one. Therefore
\[
|\widehat q(\xi)|\le
|\widehat{W\otimes W}(\xi)|_F.
\]
Plancherel yields
\[
\|q\|_2\le\|W\otimes W\|_2=\|W\|_4^2.
\]
Finally, for a test vector field \(\varphi\),
\[
|\langle\nabla q,\varphi\rangle|
=|\langle q,-\nabla\cdot\varphi\rangle|
\le\|q\|_2\|\nabla\cdot\varphi\|_2
\le\sqrt3\|q\|_2\|\nabla\varphi\|_2.
\]
Thus the componentwise gradient estimate has a harmless \(\sqrt3\)
depending on the vector/tensor norm convention:
\[
\|\nabla q\|_{\dot H^{-1}(\mathbb R^3;\mathbb R^3)}
\le \sqrt3\,\|W\|_4^2.
\]
If the dual norm uses \(\|\nabla\cdot\varphi\|_2\) rather than
\(\|\nabla\varphi\|_2\), the constant is one.

## 3. Tail consequence for a \(r^{-1}\) DSS profile

Suppose \(W\) is uniformly bounded on \(B_{R_0}\) and satisfies
\[
|W(s,y)|\le C(1+|y|)^{-1}
\]
uniformly over one similarity period \(s\in[0,P]\). Then
\[
\sup_{s\in[0,P]}\|W(s)\|_4^4
\le |B_{R_0}|\sup_{s,|y|\le R_0}|W|^4
+4\pi C^4\int_{R_0}^\infty r^{-2}\,dr<\infty.
\]
Consequently the canonical Riesz pressure satisfies
\[
\sup_{s\in[0,P]}\|\nabla q(s)\|_{\dot H^{-1}}<\infty.
\]
The bound is uniform in the similarity phase and does not require
pointwise decay of \(q\) itself.

## 4. Gauge and scope

The conclusion is for the canonical pressure defined by the double-Riesz
formula. It does not by itself prove that an independently specified
pressure in a candidate profile equation equals this representative.
That identification requires the pressure Poisson equation and exclusion
of an additional harmonic component in the solution class.

For the canonical \(L^2\) representative, an \(L^2\) harmonic difference
must vanish. This follows from the Fourier support of a harmonic
distribution and the fact that an \(L^2\) function cannot have Fourier
support concentrated at the origin.

This lemma closes only the functional-analytic \(H^{-1}\) estimate once
the \(L^4\) velocity bound and canonical pressure identification are
available. It does not establish the required \(W=O(r^{-1})\) profile
tail, the profile existence theorem, the pressure-gauge identification
for a particular construction, or the nonlinear stability transfer.

## 5. Certificate-facing inputs

A profile certificate need only provide:
1. a uniform local \(L^\infty\) bound on the core;
2. an outward-rounded uniform \(C/r\) velocity tail;
3. the canonical double-Riesz pressure convention.

These imply a finite explicit \(L^4\) bound and hence a quantitative
\(\dot H^{-1}\) pressure-gradient bound. The estimate is independent of
the far-field pointwise decay rate of the pressure itself.
