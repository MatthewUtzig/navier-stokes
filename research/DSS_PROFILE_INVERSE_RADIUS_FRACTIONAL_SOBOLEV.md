# Fractional Sobolev membership of a smooth inverse-radius DSS profile

**Date:** 2026-12-05  
**Status:** conditional functional-analytic lemma; no PDE profile or blow-up solution is constructed.  
**Motivation:** discharge the profile-side finiteness/nondegeneracy hypothesis in FRACTIONAL_DSS_SOBOLEV_TRACKING_CRITERION.md from the standard inverse-radius profile decay.

## 1. Statement

Let \(f:\mathbb R^3\to\mathbb R^m\) be smooth and satisfy
\[
|f(x)|\le C(1+|x|)^{-1},\qquad
|\nabla f(x)|\le C(1+|x|)^{-2}.
\tag{1}
\]
Then
\[
\boxed{f\in\dot H^\sigma(\mathbb R^3)\quad\text{for every }1/2<\sigma<1.}
\tag{2}
\]
Also \(\nabla f\in L^2\), so \(f\in\dot H^1\). If \(f\not\equiv0\), its homogeneous Sobolev seminorm is strictly positive for every \(\sigma\in(1/2,1]\).

The result is componentwise and applies uniformly to a similarity-periodic profile when the constants in (1) are uniform over one period.

## 2. Dyadic proof

Fix a smooth inhomogeneous low-frequency cutoff and a homogeneous Littlewood–Paley decomposition \(\Delta_j\), \(j\in\mathbb Z\). The compact spatial part of \(f\) is smooth and contributes a finite amount to every \(\dot H^\sigma\) norm with \(0<\sigma<1\).

For the exterior, choose a smooth physical-space annular partition \(f_{\mathrm{ext}}=\sum_{k\ge0}f_k\), where \(f_k\) is supported on \(|x|\simeq2^k\). From (1) and the derivative of the annular cutoff,
\[
\|f_k\|_{L^1}\le C_1 2^{2k},\qquad
\|\nabla f_k\|_{L^2}\le C_2 2^{-k/2}.
\tag{3}
\]
The constants absorb the finite overlap of the partition.

For \(j\le0\), split the annuli into \(k\le-j\) and \(k>-j\).

For \(k\le-j\), the Bernstein estimate \(L^1\to L^2\) gives
\[
\|\Delta_j f_k\|_2
\le C 2^{3j/2}\|f_k\|_1.
\]
Therefore
\[
\sum_{0\le k\le-j}\|\Delta_j f_k\|_2
\le C2^{3j/2}\sum_{0\le k\le-j}2^{2k}
\le C2^{-j/2}.
\tag{4}
\]

For \(k>-j\), frequency localization and one derivative give
\[
\|\Delta_j f_k\|_2
\le C2^{-j}\|\nabla f_k\|_2.
\]
Hence
\[
\sum_{k>-j}\|\Delta_j f_k\|_2
\le C2^{-j}\sum_{k>-j}2^{-k/2}
\le C2^{-j/2}.
\tag{5}
\]
Combining (4) and (5),
\[
\|\Delta_j f\|_2\le C2^{-j/2},\qquad j\le0.
\tag{6}
\]

For \(j\ge0\), (1) implies \(\nabla f\in L^2\): the tail integral is bounded by a constant times \(\int_1^\infty r^{-2}\,dr\). The derivative Bernstein estimate yields
\[
\|\Delta_j f\|_2\le C2^{-j}\|\nabla f\|_2,\qquad j\ge0.
\tag{7}
\]

The homogeneous Littlewood–Paley characterization now gives
\[
\begin{aligned}
\|f\|_{\dot H^\sigma}^2
&\simeq \sum_{j\in\mathbb Z}2^{2j\sigma}\|\Delta_j f\|_2^2\\
&\le C\sum_{j\le0}2^{j(2\sigma-1)}
 +C\sum_{j\ge0}2^{2j(\sigma-1)}.
\end{aligned}
\tag{8}
\]
The low-frequency series converges exactly when \(\sigma>1/2\); the high-frequency series converges when \(\sigma<1\). This proves (2). The endpoint \(\sigma=1\) follows directly from \(\nabla f\in L^2\).

If \(f\not\equiv0\), its \(\dot H^\sigma\) seminorm cannot vanish: vanishing means that its Fourier transform is supported at zero, so \(f\) is a polynomial distribution; the decay in (1) forces that polynomial to be zero, a contradiction.

## 3. Endpoint interpretation

The inverse-radius tail is critical at low frequency for \(\dot H^{1/2}\): (6) gives a scale-independent contribution \(2^{j/2}\|\Delta_jf\|_2=O(1)\), whose squared dyadic sum need not converge as \(j\to-\infty\). Thus the pointwise bounds (1) do not generally give \(\dot H^{1/2}\).

At the high-frequency endpoint \(\sigma=1\), the direct gradient estimate supplies \(\dot H^1\), even though the upper dyadic estimate (7) alone is borderline.

## 4. Consequence for a DSS profile

Suppose a smooth profile \(W(s,\cdot)\) satisfies (1) uniformly in \(s\) over one similarity period, and is nonzero at some phase \(s_*\). Then
\[
0<\|W(s_*)\|_{\dot H^\sigma}<\infty
\quad\text{for every }1/2<\sigma\le1.
\]
If the DSS recurrence is an orthogonal isometry, the \(\dot H^\sigma\) norm is preserved from phase to phase. This supplies the nonzero recurrent profile-norm hypothesis in the fractional tracking lemma.

It does **not** supply the other hypothesis: global convergence of the perturbation \(E=U-W\) to zero in the same \(\dot H^\sigma\) norm. That stability estimate must be read from and proved using the actual localization/perturbation theorem.

## 5. Evidence boundary

- **Proved here:** the inverse-radius pointwise bounds plus their first-derivative bounds imply profile membership in \(\dot H^\sigma\) for \(1/2<\sigma<1\), and in \(\dot H^1\).
- **Not proved:** the candidate profile satisfies these bounds with uniform constants.
- **Not proved:** the perturbation converges globally in any fractional \(\dot H^\sigma\) norm.
- **Not proved:** a numerical certificate, profile existence, or finite-time blow-up.

The result closes only the profile-side norm-finiteness gap for the fractional tracking route.
