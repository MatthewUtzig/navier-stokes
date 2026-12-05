# Sharp constant in the canonical Riesz-pressure \(\dot H^{-1}\) estimate

**Date:** 2026-12-05  
**Status:** functional-analytic lemma under the stated canonical pressure and \(L^4\) hypotheses. This is not a profile-existence or blow-up theorem.

## Statement

Let \(W\in L^4(\mathbb R^3;\mathbb R^3)\), and define the canonical pressure by
\[
\widehat q(\xi)=-\frac{\xi_i\xi_j}{|\xi|^2}\widehat{W_iW_j}(\xi),\qquad \xi\ne0.
\]
Use the standard homogeneous vector norm
\[
\|F\|_{\dot H^{-1}}^2=\int_{\mathbb R^3}|\xi|^{-2}|\widehat F(\xi)|^2\,d\xi,
\]
with the corresponding full Frobenius norm for \(\nabla\varphi\) in the dual definition. Then
\[
\boxed{\|\nabla q\|_{\dot H^{-1}}=\|q\|_2\le\|W\otimes W\|_2=\|W\|_4^2.}
\]
The constant is one, not \(\sqrt3\).

## Proof

At each nonzero frequency, write \(\omega=\xi/|\xi|\) and \(P=\omega\otimes\omega\). The matrix \(P\) has Frobenius norm one. Hence
\[
|\widehat q(\xi)|=|P:\widehat{W\otimes W}(\xi)|
\le |\widehat{W\otimes W}(\xi)|_F.
\]
Plancherel gives \(\|q\|_2\le\|W\otimes W\|_2=\|W\|_4^2\).

For the negative-Sobolev norm, the Fourier transform of the gradient is \(i\xi\widehat q\), so the weight cancels exactly:
\[
\|\nabla q\|_{\dot H^{-1}}^2
=\int |\xi|^{-2}|\xi|^2|\widehat q(\xi)|^2\,d\xi
=\|q\|_2^2.
\]
Equivalently, the dual estimate follows from \(|\xi\cdot\widehat\varphi(\xi)|\le |\xi||\widehat\varphi(\xi)|\), which is the Fourier form of \(\|\nabla\cdot\varphi\|_2\le\|\nabla\varphi\|_2\) when the full Frobenius gradient is used. A \(\sqrt3\) factor results only from the coarser pointwise componentwise estimate \(|\nabla\cdot\varphi|\le\sqrt3|\nabla\varphi|_F\); it is unnecessary.

## Scope and obligations

The result assumes \(W\otimes W\in L^2\), supplied by \(W\in L^4\), and the canonical double-Riesz pressure representative. It does not identify an arbitrary pressure in a profile equation with that representative; the Poisson equation and exclusion of nonconstant harmonic pressure gradients remain separate obligations. For a uniform \(W=O(r^{-1})\) tail and bounded smooth core, the \(L^4\) hypothesis follows by radial integration.

This sharper constant improves the bookkeeping in the pressure term of the zero-trace DSS bootstrap. It does not establish the bootstrap's other hypotheses, profile existence, stability, or finite-time blow-up.

## Reproducibility

`check_riesz_pressure_hminus1_sharp_constant.py` checks the rank-one projector contraction inequality on exact rational samples. The checker is a finite algebraic regression; Plancherel and the Fourier multiplier argument above are the mathematical proof.
