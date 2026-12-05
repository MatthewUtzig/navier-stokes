# Exact octahedral harmonic-gap computation for a DSS radial tail

**Date:** 2026-12-05
**Status:** exact finite-dimensional representation-theory result; conditional application only.

## Result

Let O be the 24-element rotational octahedral group, represented by signed permutation matrices Q in SO(3). If a scalar function a on S^2 is O-invariant, then its spherical-harmonic component of degree ell belongs to the invariant subspace H_ell^O.

The first nonconstant O-invariant spherical harmonic has degree four. In particular,
\[
\dim \mathcal H_1^O=\dim \mathcal H_2^O=\dim \mathcal H_3^O=0,\qquad \dim \mathcal H_4^O=1.
\]
An explicit generator of the degree-four invariant line is
\[
H_4(x,y,z)=x^4+y^4+z^4-\frac35(x^2+y^2+z^2)^2.
\]
It is harmonic because \(\Delta(x^4+y^4+z^4)=12r^2\) and \(\Delta(r^4)=20r^2\), hence \(\Delta H_4=0\).

## Exact computational method

The group consists of all signed coordinate-permutation matrices with determinant +1. There are exactly 24. On homogeneous polynomials of degree ell, each group element permutes the monomial basis up to signs. The Reynolds operator
\[
\Pi_\ell=\frac1{24}\sum_{Q\in O}\rho_\ell(Q)
\]
is an exact rational projection onto the invariant polynomial subspace. Its rank is the invariant homogeneous-polynomial dimension d_ell.

The Fischer decomposition is O-equivariant:
\[
\mathcal P_\ell=\mathcal H_\ell\oplus r^2\mathcal P_{\ell-2}.
\]
Consequently the invariant harmonic dimension is h_ell=d_ell-d_(ell-2), with d_j=0 for j<0. Exact rational row reduction gives:

| ell | invariant homogeneous dimension | invariant harmonic dimension |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 0 | 0 |
| 4 | 2 | 1 |
| 5 | 0 | 0 |
| 6 | 3 | 1 |
| 7 | 0 | 0 |
| 8 | 4 | 1 |

Reproduce with python3 -B research/check_octahedral_harmonic_invariants.py. The checker constructs the 24 matrices, builds each Reynolds projection over exact fractions, computes exact ranks, and checks the first nonconstant invariant harmonic degree and the Laplacian cancellation in H4.

## Conditional Navier–Stokes consequence

If an actual discretely self-similar vector profile W is equivariant under this same group, W(r,Q omega)=QW(r,omega), then its scalar radial component A_r(omega)=omega dot W(r,omega) is O-invariant. Therefore its mean-zero radial angular spectrum has no degrees 1, 2, or 3. The parent quintic-cutoff estimate can then use L=4, giving the sharp conditional coefficient
\[
\frac{10}{7}+\frac{40}{4\cdot5}=\frac{24}{7}
\]
instead of the unrestricted L=1 coefficient 150/7.

This conclusion is only conditional on the actual profile having octahedral equivariance with the stated action. No claim is made that the Alpöge–Buckmaster profile has this symmetry. Its coefficient data and symmetry group must be obtained from the primary certificate and independently verified before using the improved constant.

## Scope and limitations

- Exact group enumeration and exact rational invariant dimensions are verified by the accompanying checker.
- The Fischer decomposition converts polynomial invariant dimensions into harmonic invariant dimensions.
- This is not a profile existence result, a numerical-certificate verification, or a Navier–Stokes blow-up proof.
- The spectral-envelope application also requires the parent cutoff identity and all of its decay/integration-by-parts hypotheses.
