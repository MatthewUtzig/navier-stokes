# Alternating parity of axisymmetric coefficients removes every even-order free odd harmonic

**Date:** 2026-12-05
**Status:** conditional parity invariant of the generated axisymmetric coefficient recursion.

## 1. Parity class

Write
\[
W_n=r^{-(2n+1)}(F_n(c)e_r+hG_n(c)e_\theta+hJ_n(c)e_\phi),
\quad c=\cos\theta.
\]
The leading field has
\[
F_0(c)=\alpha c\quad\text{odd},\qquad
G_0(c)=-\alpha/2\quad\text{even},\qquad
J_0(c)=\sigma\quad\text{even}.
\]
The generated parity class is
\[
F_n(-c)=(-1)^{n+1}F_n(c),\qquad
G_n(-c)=(-1)^nG_n(c),\qquad
J_n(-c)=(-1)^nJ_n(c).
\]
Thus the radial component alternates odd/even with order, while the polar and azimuthal scalar coefficients have the opposite parity.

## 2. Pressure-source parity

For the leading-field interaction with \(W_n\), the radial coefficient \(B_{0n}\) has parity \((-1)^n\) and the polar coefficient \(H_{0n}\) has parity \((-1)^{n+1}\). Since differentiation in \(c\) reverses parity,
\[
S_{0n}=-(2n+1)B_{0n}-\frac d{dc}((1-c^2)H_{0n})
\]
has parity \((-1)^n\).

For a correction-correction interaction with \(i+j=n\), every term in \(B_{ij}\) has parity \((-1)^n\), every term in \(H_{ij}\) has parity \((-1)^{n+1}\), and hence \(S_{ij}\) also has parity \((-1)^n\). The complete order-n pressure source is therefore even when n is even and odd when n is odd. The scalar angular Laplacian preserves this parity, so the pressure particular solution has the same parity.

## 3. Consequence for free resonant harmonics

The pressure resonance at order \(n\) is
\[
r^{-2(n+1)}P_{2n+1}(c),
\]
which is odd in \(c\), because \(2n+1\) is odd.

- If \(n\) is even, the pressure coefficient is even by the generated parity class. The odd free resonant harmonic is therefore excluded, not merely unforced.
- If \(n\) is odd, the pressure coefficient is odd, so the free resonant harmonic is parity-compatible. It is still not forced for \(n\ge2\) by the angular-degree/Clebsch-Gordan selection rule; its coefficient remains a global matching datum.

In particular, the \(r^{-6}P_5\) free mode at pressure order \(n=2\) vanishes within this parity class, whereas the \(r^{-8}P_7\) free mode at order \(n=3\) is allowed but not forced.

## 4. Relation to global matching

The stress-multipole formulas show how a parity-compatible free coefficient can be fixed by global moments. The alternating parity result removes the even-order odd harmonics before that matching calculation. It does not determine the odd-order free coefficients, and it does not replace the finite-energy cutoff/annulus analysis.

## 5. Scope

This is a conditional invariant of the displayed axisymmetric coefficient class. To apply it to an actual DSS profile, one must show that the profile equations, boundary conditions, and admissible homogeneous solutions preserve this class. Extra homogeneous modes with the opposite parity would invalidate the conclusion. Non-axisymmetric perturbations are not covered by this parity calculation.

The result is not a blow-up proof.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_axisymmetric_alternating_parity.py
    python3 -B research/test_dss_axisymmetric_alternating_parity.py

The exact-rational checker verifies the parity of all source terms for orders 1 through 10 and every index split. It tests the algebraic recursion, not the existence of a profile in the parity class.
