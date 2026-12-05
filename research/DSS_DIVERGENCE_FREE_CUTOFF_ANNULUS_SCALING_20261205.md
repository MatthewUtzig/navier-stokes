# Divergence-free cutoff corrections are leading-order in the stress moments

**Date:** 2026-12-05
**Status:** exact vector-potential identity and homogeneous scaling; profile-specific cutoff remains open.

## 1. Why scalar truncation is invalid

For a divergence-free profile \(W\), the naive cutoff \(\chi(r/R)W\) satisfies
\[
\nabla\cdot(\chi W)=\frac1R\chi'(r/R)W\cdot\widehat r,
\]
which is generally nonzero in the annulus. A finite-energy approximation must preserve incompressibility, not merely truncate the pointwise tail.

## 2. Explicit vector potential for the leading axisymmetric swirl field

For the leading field
\[
a=r^{-1}\left(\alpha c e_r-\frac\alpha2h e_\theta+\sigma h e_\phi\right),
\]
an explicit smooth degree-zero vector potential on the sphere is
\[
\boxed{A=\sigma h e_\theta+\frac\alpha2h e_\phi
=\sigma(c e_r-e_z)+\frac\alpha2(e_z\times e_r).}
\]
The spherical curl formulas give \(\nabla\times A=a\):
\[
(\nabla\times A)_r=\frac1{rh}\partial_\theta(hA_\phi)=\frac{\alpha c}{r},
\quad
(\nabla\times A)_\theta=-\frac1r\partial_r(rA_\phi)=-\frac{\alpha h}{2r},
\quad
(\nabla\times A)_\phi=\frac1r\partial_r(rA_\theta)=\frac{\sigma h}{r}.
\]
For a radial cutoff \(\chi(r/R)\), the exactly divergence-free leading approximation is
\[
 a_R=\nabla\times(\chi A)
=\chi a+\frac{\chi'(r/R)}R\left(\sigma h e_\phi-\frac\alpha2h e_\theta\right).
\]
Thus its components are
\[
(a_R)_r=\frac{\alpha c}{r}\chi,\quad
(a_R)_\theta=-\frac{\alpha h}{2}\left(\frac\chi r+\frac{\chi'}R\right),\quad
(a_R)_\phi=\sigma h\left(\frac\chi r+\frac{\chi'}R\right).
\]
The identity \(\nabla\cdot a_R=0\) also follows directly: the radial divergence contribution is \(\alpha c(\chi+r\chi'/R)/r^2\), and the polar contribution is its negative.

For this leading cutoff, \((a_R)_r\) is odd in \(c\), while \((a_R)_\theta\) and \((a_R)_\phi\) are even. Consequently \(u_z=u_r c-u_\theta h\) and \(|u|^2\) are even. The rank-three STF moment kernel is proportional to
\[
K_3/r=\frac52u_z^2c-u_zu_r-\frac12|u|^2c,
\]
and the rank-five kernel is proportional to
\[
K_5/r^3=\frac{21}{4}u_z^2c^3-\frac{21}{4}u_zu_rc^2-\frac78|u|^2c^3
+\frac34u_zu_r+\frac38|u|^2c+\frac34u_r^2c.
\]
Both are odd in \(c\), so their angular integrals vanish exactly for every radial cutoff \(\chi\). Thus the leading field alone contributes zero rank-three and rank-five STF stress moments. Nonzero free \(P_3\) or \(P_7\) matching data, if present, must come from cross terms with higher profile corrections or from a different parity class; the rank-five \(P_5\) mode is excluded only within the conditional alternating parity class. The actual viscous first correction violates that class for \(\nu\sigma\ne0\), so the rank-five global moment remains open for the swirl profile.

## 3. General vector-potential cutoff identity

For a general exterior divergence-free field, assume it admits a vector potential \(A\) with \(\nabla\times A=W\), and fix a gauge and boundary normalization. Define
\[
W_R=\nabla\times\big(\chi(r/R)A\big).
\]
Then \(\nabla\cdot W_R=0\) identically and
\[
\boxed{
W_R=\chi(r/R)W+\frac1R\chi'(r/R)\widehat r\times A.
}
\]
If \(W\sim r^{-1}\) and \(A\sim r^0\), both terms are of size \(R^{-1}\) on the transition annulus \(r\asymp R\). The correction is not lower order than the naively truncated tail.

A vector potential is gauge-dependent: \(A\mapsto A+\nabla\phi\) changes the cutoff by \(R^{-1}\chi'(r/R)\widehat r\times\nabla\phi\), even though it leaves \(W\) unchanged. A concrete construction must therefore fix the gauge (or use a separately specified solenoidal extension operator) before its moments can be compared.

## 4. Energy and stress-moment size of the annulus

The annulus has volume \(O(R^3)\), and \(|W_R|=O(R^{-1})\) there. Hence
\[
\int_{R\lesssim |y|\lesssim 2R}|W_R|^2dy=O(R).
\]
For a stress moment of order \(m\),
\[
\int_{R\lesssim |y|\lesssim2R}|y|^m|W_R|^2dy=O(R^{m+1}).
\]
The free pressure harmonic at order \(n\) is controlled by \(m=2n-3\), so its annular contribution is
\[
\boxed{O(R^{2n-2}),}
\]
the same scale as the full-tail moment found in the global multipole calculation. The cross term between \(\chi W\) and the vector-potential correction and the correction-squared term are both of this order; neither can be discarded by radial power counting.

## 5. Consequence for global matching

The local profile tail alone does not determine the finite-energy pressure multipoles. The divergence-free transition annulus can contribute at leading order to the rank-three, rank-five, and higher STF stress moments. Different cutoff profiles or vector-potential gauges can therefore change the global matching coefficients unless a normalization or a cancellation theorem is established.

This does not show that a suitable cutoff cannot be found. It identifies what must be controlled: the exact annular field, its residual in the Navier-Stokes profile equation, and its STF moments. A cutoff that preserves divergence but creates an order-one residual is not an approximate solution.

## 6. Required next construction

For the candidate axisymmetric swirl profile:
1. construct a regular exterior vector potential in a fixed gauge;
2. choose a smooth radial cutoff and form \(W_R=\nabla\times(\chi_R A)\);
3. compute the annular correction explicitly and verify \(\nabla\cdot W_R=0\) symbolically;
4. estimate its \(L^2\) energy and the profile-equation residual uniformly in \(R\);
5. evaluate its rank-three and rank-five STF stress moments and compare across two gauge-fixed cutoff profiles.

The goal is a finite-energy approximate solution with a controlled residual, not just a divergence-free truncation.

## 7. Reproducibility

Run:

    python3 -B research/check_dss_divergence_free_cutoff_scaling.py
    python3 -B research/test_dss_divergence_free_cutoff_scaling.py

The exact-rational checks verify the annular exponents. They do not construct \(A\), prove its existence for the candidate profile, or bound the PDE residual.
