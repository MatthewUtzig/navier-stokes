# Exact radial-pair reduction for the D19 resonant stress coefficient

**Date:** 2026-12-06  
**Status:** exact algebraic identity for the certificate-facing stress sum; not a profile-coefficient evaluation or a blow-up theorem.

## 1. Stress coefficient

For the D19 target \((L,M,n)=(39,38,0)\), write the resonant stress-Hessian coefficient as
\[
\mathcal R_{19}
=\sum_{a+b=19}\sum_{n\in\mathbb Z}
\int_{S^2}F_{a,n,j}F_{b,-n,i}K_{ij}\,d\omega,
\qquad
K_{ij}=\partial_i\partial_j\overline{H_{39,38}}.
\]
The only kernel property used below is
\[
K_{ij}=K_{ji}.
\]
This holds because \(K\) is the Hessian of a scalar harmonic polynomial. No reality, positivity, parity, or poloidal/toroidal assumption is needed for the radial-pair identity.

Define
\[
B_{a,b,n}
=\int_{S^2}F_{a,n,j}F_{b,-n,i}K_{ij}\,d\omega.
\]

## 2. Exact pairing identity

**Lemma.** For every \(a,b,n\),
\[
B_{b,a,-n}=B_{a,b,n}.
\]

**Proof.** By definition and symmetry of the Hessian,
\[
\begin{aligned}
B_{b,a,-n}
&=\int_{S^2}F_{b,-n,j}F_{a,n,i}K_{ij}\,d\omega\\
&=\int_{S^2}F_{a,n,j}F_{b,-n,i}K_{ji}\,d\omega\\
&=B_{a,b,n}.
\end{aligned}
\]
This is an algebraic transpose symmetry, not a Hermitian symmetry; no complex conjugation is inserted.

For a symmetric finite Fourier band \(|n|\le M\), the map \((a,b,n)\mapsto(b,a,-n)\) preserves the summation set. The same identity passes to the infinite sum whenever the stress series is absolutely convergent, or when the certificate defines it as the limit of these symmetric truncations.

## 3. General radial-order reduction

For total radial order \(k\), let
\[
\mathcal R_k=\sum_{a=0}^{k}\sum_{n\in\mathbb Z}B_{a,k-a,n}.
\]
Pairing \(a\) with \(k-a\), and reindexing \(n\mapsto -n\), gives
\[
\boxed{
\mathcal R_k
=
2\sum_{a=0}^{\lfloor(k-1)/2\rfloor}
\sum_{n\in\mathbb Z}B_{a,k-a,n}
+
\mathbf 1_{\{2\mid k\}}
\sum_{n\in\mathbb Z}B_{k/2,k/2,n}.
}
\]
The middle diagonal term for even \(k\) appears exactly once.

For the order-19 coefficient, \(k\) is odd, so
\[
\boxed{
\mathcal R_{19}
=
2\sum_{a=0}^{9}\sum_{n\in\mathbb Z}
\int_{S^2}F_{a,n,j}F_{19-a,-n,i}K_{ij}\,d\omega.
}
\]
Thus the twenty ordered radial splits are exactly ten independent unordered radial pairs, each with an exact factor of two.

## 4. Consequence for the D19 certificate

The certificate can evaluate the ten pairs
\[
(0,19),(1,18),\ldots,(9,10)
\]
and multiply their complete complex sum by two. This halves the number of independent radial-split contractions.

This does **not** remove any of the twenty coefficient fields \(F_0,\ldots,F_{19}\), any allowed angular or temporal Fourier mode, or any vector-field sector. The P-P, T-T, P-T and T-P contributions remain inside each full-vector contraction. The same pairing must be applied to the finite coefficient and its tail bound, with the factor two retained.

The Fourier truncation must be symmetric in \(n\). An asymmetric frequency cutoff is not invariant under the required \(n\mapsto -n\) reindexing.

## 5. Conjugate target harmonic

There is a separate output reduction. For a real time-averaged stress source \(S\), standard Condon-Shortley spherical harmonics satisfy
\[
S_{L,-M}=(-1)^M\overline{S_{L,M}}.
\]
The pressure coefficient has the same conjugacy because the Laplacian multiplier is real. Since \(M=38\) is even,
\[
\mathcal R_{39,-38}^{(0)}
=\overline{\mathcal R_{39,38}^{(0)}}.
\]
Consequently, a nonvanishing certificate for the \(M=38\) target also certifies its \(M=-38\) conjugate. This does not discard any source-mode pairs contributing to \(M=38\).

## 6. Exact-rational regression

The companion checker uses Gaussian-rational coefficients and a complex symmetric \(3\times3\) kernel. It verifies the full ordered sum against the reduced formula for every \(1\le k\le19\), for several symmetric finite Fourier bands. It also includes a nonsymmetric-kernel counterexample, showing that Hessian symmetry is an essential hypothesis.

Run the companion checker with:
python3 -B research/check_dss_d19_radial_split_symmetry.py

The checker validates only the finite algebraic identity. It does not recover any \(F_{a,n}\) from the Alpöge–Buckmaster certificate, evaluate the actual D19 stress coefficient, prove its nonvanishing, or establish profile existence.

**Classification:** exact certificate-bookkeeping reduction. The actual profile coefficient, complete spectral truncation, and all blow-up proof gates remain open.
