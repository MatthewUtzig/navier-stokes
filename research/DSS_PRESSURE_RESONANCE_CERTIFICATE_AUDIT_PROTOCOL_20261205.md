# Validated DSS pressure-resonance audit protocol

**Date:** 2026-12-05  
**Status:** derived error bound and audit procedure; no candidate certificate data have been evaluated.

## 1. First-derivative source representation

Write
\[
W_a(s,r\theta)=r^{-1-2a}F_a(\eta,\theta),
\qquad \eta=\log r-s/2.
\]
For an ambient vector coefficient \(F_a\), define the dimensionless gradient matrix
\[
B_a(\eta,\theta)
=(\partial_\eta-1-2a)F_a\otimes\theta
 +\nabla_{\mathbb S^2}F_a,
\]
where \((v\otimes\theta)_{ij}=v_i\theta_j\), and the surface derivative acts on the Cartesian components of \(F_a\). Then
\[
\nabla W_a=r^{-2-2a}B_a.
\]

For divergence-free coefficients,
\[
\partial_i\partial_j(W_{a,i}W_{b,j})
=\partial_jW_{a,i}\,\partial_iW_{b,j}
= r^{-4-2(a+b)}\operatorname{tr}(B_aB_b).
\]
Therefore the complete order-\(k\) pressure source is
\[
\boxed{
\mathcal S_k(\eta,\theta)
=\sum_{a+b=k}\operatorname{tr}(B_aB_b).
}
\]
This avoids second derivatives of the quadratic tensor and is the preferred computational form.

## 2. Resonant functional

Let \(l=2k+1\). For trivial relative rotation, choose a real orthonormal basis \(Y_{l,m}\) of degree-\(l\) spherical harmonics and define
\[
\mathfrak R_{k,m}
=\frac1\tau\int_0^\tau\int_{\mathbb S^2}
\mathcal S_k(\eta,\theta)Y_{l,m}(\theta)\,d\Omega\,d\eta.
\]
A strictly DSS periodic pressure coefficient requires
\[
\mathfrak R_{k,m}=0\quad\text{for every }m.
\]
For relative rotation, retain only the harmonics in the fixed subspace of the degree-\(l\) representation; equivalently, project onto the adjoint zero-Floquet kernel of the twisted pressure operator.

The complete sum over all ordered pairs \(a+b=k\) is essential. A nonzero contribution from one pair alone does not rule out cancellation by the remaining pairs.

## 3. Error bound for approximate coefficient fields

Suppose a validated computation supplies approximate gradient matrices \(\widehat B_a\) and rigorous bounds
\[
\sup_{\eta\in[0,\tau]}
\|B_a-\widehat B_a\|_{L^2(\mathbb S^2)}\le\epsilon_a,
\qquad
\sup_{\eta\in[0,\tau]}
\|\widehat B_a\|_{L^2(\mathbb S^2)}\le M_a.
\]
Let \(\widehat{\mathfrak R}_{k,m}\) be the resonant projection computed from
\(\widehat{\mathcal S}_k=\sum_{a+b=k}\operatorname{tr}(\widehat B_a\widehat B_b)\).
Using
\(|\operatorname{tr}(AB)|\le\|A\|_F\|B\|_F\) and Cauchy–Schwarz gives
\[
\boxed{
|\mathfrak R_{k,m}-\widehat{\mathfrak R}_{k,m}|
\le
\|Y_{l,m}\|_{L^\infty}
\sum_{a+b=k}
\left(\epsilon_aM_b+M_a\epsilon_b+\epsilon_a\epsilon_b\right).
}
\]
The bound is uniform in \(\eta\), so it also bounds the period average. If an orthonormal basis or a different sphere-measure normalization is used, apply the corresponding normalization factor consistently to both the projection and the bound.

The \(\epsilon_a\) must include every relevant uncertainty: profile-coefficient error, derivative error, angular/Fourier truncation, quadrature error, aliasing control, and any validated remainder contribution. An approximate profile residual alone is not a bound on the true coefficient error; that requires a validated inverse/stability argument.

## 4. Decision rule

Let \(E_{k,m}\) denote the right-hand side of the error bound.

- If \(|\widehat{\mathfrak R}_{k,m}|>E_{k,m}\), then the true resonant projection is rigorously nonzero. This rules out a strictly periodic pressure coefficient for the assumed DSS profile expansion.
- If \(|\widehat{\mathfrak R}_{k,m}|\le E_{k,m}\), the result is inconclusive. Increase precision, improve the profile enclosure, or refine the spectral truncation.
- A numerical value close to zero is not proof of cancellation.
- A validated zero requires an exact identity or a rigorous enclosure that establishes zero, not merely a small residual.

## 5. Required certificate inputs

A reproducible audit needs:
1. Machine-readable enclosures for \(F_0,\ldots,F_k\) and their \(\eta\)/angular derivatives.
2. The DSS period and the relative rotation, if any.
3. The normalization and basis convention for spherical harmonics.
4. Rigorous bounds for truncation, quadrature, aliasing and the asymptotic remainder.
5. A validated link from the approximate profile to an actual profile (or a theorem enclosing the true coefficients).

No certificate or coefficient data are assumed available in this note. The protocol is a target for independently auditing a proposed discretely self-similar blow-up construction; it does not establish blow-up.
