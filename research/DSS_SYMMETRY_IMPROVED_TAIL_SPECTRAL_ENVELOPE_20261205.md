# Symmetry-improved DSS tail cutoff envelope
**Date:** 2026-12-05 20:20 UTC  
**Parent:** `DSS_TAIL_SPECTRAL_CUTOFF_ENERGY_ENVELOPE_20261205.md`  
**Status:** exact conditional estimate; depends only on angular spectral support.

## Statement
Let the mean-zero radial coefficient of a degree -1 divergence-free homogeneous tail have spherical-harmonic expansion
\[
A_r(\omega)=\sum_{\ell\geq 1}\sum_m a_{\ell m}Y_{\ell m}(\omega),
\qquad \lambda_\ell=\ell(\ell+1).
\]
For the quintic radial cutoff and the explicit tangential correction in the parent note,
\[
R\|\nabla z_R^{lead}\|_2^2
=\sum_{\ell,m}\left(\frac{40}{\lambda_\ell}+\frac{10}{7}\right)|a_{\ell m}|^2.
\]

Suppose the actual angular symmetry/representation constraints force
\[
a_{\ell m}=0\quad\text{for }1\leq\ell< L,
\]
where L is the first permitted nonzero degree. Then
\[
\boxed{
\frac{10}{7R}\|A_r\|_2^2
\leq\|\nabla z_R^{lead}\|_2^2
\leq\frac1R\left(\frac{10}{7}+\frac{40}{L(L+1)}\right)\|A_r\|_2^2.
}
\]
The upper constant is sharp among fields supported in degrees ell >= L: equality occurs for a single degree-L mode. The lower constant remains the high-frequency infimum.

## Proof
For every permitted degree ell >= L, lambda_ell=ell(ell+1) >= L(L+1). Therefore
\[
\frac{10}{7}
<\frac{40}{\lambda_\ell}+\frac{10}{7}
\leq\frac{40}{L(L+1)}+\frac{10}{7}.
\]
Multiply by |a_ellm|^2, sum, and apply Parseval. Equality in the upper bound is attained when all angular mass lies in degree L. The strict lower inequality for each finite degree becomes the non-strict lower envelope after summation; the infimum is approached by moving mass to high degrees.

## Quantitative benefit
For L=1 this recovers 150/7. If representation theory or the exact symmetry group excludes degree one, the coefficient improves:
- L=2: 10/7 + 20/3 = 170/21.
- L=3: 10/7 + 10/3 = 100/21.
- L=4: 10/7 + 2 = 24/7.

If a stability theorem allows an energy-topology perturbation of at most epsilon and the angular coefficient has certified L2 norm at most M, it is sufficient for the leading correction that
\[
R\geq \frac{M^2}{\varepsilon^2}
\left(\frac{10}{7}+\frac{40}{L(L+1)}\right).
\]
The faster-decaying remainder and the truncation error must still be added using the parent quantitative estimate.

## Crucial caveat
L must be proved from the actual symmetry representation and coefficient convention. It cannot be inferred from visual symmetry, an assumed axis, or a numerical approximation. If the group action mixes vector components, derive its induced action on the scalar radial coefficient A_r before claiming any missing harmonic degrees. No actual Alpöge–Buckmaster coefficient data or symmetry decomposition is verified in this note.

## Evidence classification
This is a sharp spectral inequality conditional on an angular spectral gap. It is not evidence that the published profile has L>1, does not verify the numerical certificate, and is not a blow-up theorem.

## 6. How to obtain L from a finite rotation group (conditional application)

If the homogeneous vector profile is equivariant under a finite subgroup G of SO(3),
\[
W_{lead}(r,Q\omega)=QW_{lead}(r,\omega),\qquad Q\in G,
\]
then its scalar radial component is invariant:
\[
A_r(Q\omega)=(Q\omega)\cdot Q A(\omega)=A_r(\omega).
\]
Thus its degree-ell harmonic coefficient belongs to the G-invariant subspace of the degree-ell spherical-harmonic representation. Define
\[
L_G=\min\{\ell\geq1: \mathcal H_\ell^G\ne\{0\}\},
\]
where \(\mathcal H_\ell\) is the degree-ell harmonic representation. If the scalar component is nonzero, this is the first degree permitted by symmetry, and the preceding envelope applies with L=L_G. This is an exact representation-theoretic criterion, not an inference from visual symmetry.

For example, if G is the rotational octahedral group, the first nonconstant invariant harmonic occurs in degree four. A representative is
\[
H_4(x,y,z)=x^4+y^4+z^4-\frac35(x^2+y^2+z^2)^2,
\]
which is harmonic since \(\Delta(x^4+y^4+z^4)=12r^2\) and \(\Delta(r^4)=20r^2\), and is invariant under signed coordinate permutations of determinant one. The absence of invariant harmonics in degrees one, two and three follows by averaging those representations over the octahedral rotation group (equivalently, by checking the invariant polynomial spaces). Hence an octahedrally invariant nonzero scalar radial tail has L_G=4 and the sharp envelope coefficient 24/7 rather than 150/7.

This example is only conditional. The symmetry group and its action must be read from the actual profile/certificate; no claim is made here that the Alpöge–Buckmaster construction uses octahedral symmetry. For a general G, compute the Reynolds projector
\[
\Pi_G^{(\ell)}=\frac1{|G|}\sum_{Q\in G}D^{(\ell)}(Q)
\]
and determine the first ell for which its rank is positive. This provides a finite exact route to L_G once the group matrices and representation convention are certified.
