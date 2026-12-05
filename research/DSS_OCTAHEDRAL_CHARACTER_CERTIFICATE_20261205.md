# Exact octahedral character certificate for the first invariant spherical harmonic

**Date:** 2026-12-05
**Parent:** `DSS_SYMMETRY_IMPROVED_TAIL_SPECTRAL_ENVELOPE_20261205.md`
**Status:** exact finite-group representation calculation; conditional application to a Navier–Stokes profile.

## Statement

Let G be the 24-element rotational octahedral group. For the degree-\ell irreducible spherical-harmonic representation \(\mathcal H_\ell\) of SO(3), the dimension of its G-invariant subspace is

\[
d_\ell^G=\frac1{24}\left[(2\ell+1)+6\chi_\ell(\pi/2)
+8\chi_\ell(2\pi/3)+9\chi_\ell(\pi)\right],
\]
where
\[
\chi_\ell(\theta)=\frac{\sin((\ell+1/2)\theta)}{\sin(\theta/2)}.
\]

For integer \(\ell\), the three nonidentity character values are exactly periodic:
\[
\chi_\ell(\pi/2)=(1,1,-1,-1)_{\ell\bmod4},
\quad
\chi_\ell(2\pi/3)=(1,0,-1)_{\ell\bmod3},
\quad
\chi_\ell(\pi)=(-1)^\ell.
\]
Consequently,
\[
d_1^G=d_2^G=d_3^G=0,\qquad d_4^G=1.
\]
Thus the first nonconstant invariant scalar spherical harmonic has degree four.

## Proof

The rotational octahedral group has conjugacy classes: identity (1 element), rotations by \(\pi/2\) (6), rotations by \(2\pi/3\) (8), and rotations by \(\pi\) (9). The character of the degree-\ell SO(3) representation depends only on the rotation angle and is the displayed sine quotient. Averaging the representation over G gives the projection onto invariant vectors; its trace, hence its rank, is the average character. Substitution gives the formula.

The exact-rational checker evaluates the periodic integer character values and verifies integrality and nonnegativity for degrees 0 through 256, along with the first-degree claims and the degree-four invariant. It also verifies the recurrence period and that the degree-four invariant is consistent with the harmonic polynomial
\[
H_4(x,y,z)=x^4+y^4+z^4-\frac35(x^2+y^2+z^2)^2.
\]

## Consequence for the DSS cutoff estimate

If (and only if) the actual vector profile is equivariant under this same rotational group, its scalar radial coefficient \(A_r(\omega)=\omega\cdot A(\omega)\) is G-invariant. Its mean-zero expansion then has no degrees 1, 2, or 3. The explicit quintic-cutoff correction therefore satisfies the sharp conditional upper envelope
\[
\|\nabla z_R^{lead}\|_2^2
\leq \frac{24}{7R}\|A_r\|_{L^2(S^2)}^2.
\]
This improves the unrestricted degree-one coefficient \(150/7\) by a factor \(25/4\).

## Verification boundary

The character calculation is exact. It does **not** establish that the Alpöge–Buckmaster profile has octahedral equivariance. That symmetry must be read from the actual construction and certificate, including the induced action on the scalar radial coefficient. No profile coefficients, numerical certificate, stability threshold, or blow-up theorem are supplied here.

## All-degree invariant multiplicities

The character values have common period 12, while the identity character increases by 24 when \(\ell\) increases by 12. Hence
\[
d_{\ell+12}^G=d_\ell^G+1.
\]
The exact residue table is
\[
(d_0^G,\ldots,d_{11}^G)=(1,0,0,0,1,0,1,0,1,1,1,0).
\]
Equivalently, for \(\ell=12q+r\), \(0\le r<12\),
\[
d_\ell^G=q+d_r^G.
\]
The invariant-harmonic generating function is therefore
\[
\sum_{\ell\ge0}d_\ell^G t^\ell
=\frac{1+t^9}{(1-t^4)(1-t^6)}.
\]
This gives an all-degree multiplicity formula, not just a finite-degree search. In particular the first positive-degree invariant is degree four, and the degree-four invariant is unique up to scale.
