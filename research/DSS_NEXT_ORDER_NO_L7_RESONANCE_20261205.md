# No forced l=7 pressure resonance at the next axisymmetric DSS order

**Date:** 2026-12-05
**Status:** conditional angular-degree selection rule with exact-rational regression.

## 1. Correct order bookkeeping

Continue the differentiated axisymmetric expansion
\[
W=a+C+D+E+\cdots,
\]
with homogeneous degrees \(-1,-3,-5,-7\). The already-audited \(r^{-8}\) pressure source is formed from \(a\)-\(D\) and \(C\)-\(C\), with
\[
\deg(F_C,G_C,J_C)\le(2,1,1),\qquad
\deg(P_D,Q_D,R_D)\le(3,2,2).
\]
The free harmonic pressure term \(r^{-6}P_5\), if present, contributes through its gradient to the *next* velocity coefficient \(E\), not to \(D\). Thus
\[
\deg(P_E,Q_E,R_E)\le(5,4,4).
\]
This distinction is essential when counting the next pressure source at radial order \(r^{-10}\).

## 2. Leading field crossed with E

For the leading swirl-inclusive field
\[
a=r^{-1}(\alpha c\,e_r-\tfrac12\alpha h\,e_\theta+\sigma h\,e_\phi)
\]
and
\[
E=r^{-7}(P e_r+hQ e_\theta+hR e_\phi),
\]
direct spherical-coordinate differentiation gives
\[
(a\cdot\nabla)E+(E\cdot\nabla)a
=r^{-9}(B_{aE}e_r+hH_{aE}e_\theta+\text{azimuthal component}),
\]
with
\[
B_{aE}=-8\alpha cP+\frac\alpha2(1-c^2)P'-2\sigma(1-c^2)R,
\]
\[
H_{aE}=-7\alpha cQ+\frac\alpha2(1-c^2)Q'-2\sigma cR.
\]
The pressure source is
\[
S_{aE}=-7B_{aE}-\frac d{dc}((1-c^2)H_{aE}).
\]
Since \(P,Q,R\) have degrees at most \(5,4,4\), respectively, \(B_{aE}\) has degree at most six, \(H_{aE}\) at most five, and \(S_{aE}\) at most six.

## 3. C-D cross-interaction

For
\[
C=r^{-3}(F e_r+hG e_\theta+hJ e_\phi),\quad
D=r^{-5}(P e_r+hQ e_\theta+hR e_\phi),
\]
with degrees at most \((2,1,1)\) and \((3,2,2)\), respectively, the symmetric cross-convection is
\[
(C\cdot\nabla)D+(D\cdot\nabla)C=r^{-9}(B_{CD}e_r+hH_{CD}e_\theta+\text{azimuthal component}),
\]
where
\[
B_{CD}=-8FP-(1-c^2)(GP'+QF')-2(1-c^2)(GQ+JR),
\]
\[
H_{CD}=-4FQ-2PG+2cGQ-(1-c^2)(GQ)'-2cJR.
\]
Its divergence source is
\[
S_{CD}=-7B_{CD}-\frac d{dc}((1-c^2)H_{CD}).
\]
The degree bounds give \(\deg B_{CD}\le5\), \(\deg H_{CD}\le4\), and \(\deg S_{CD}\le5\).

## 4. Resonance conclusion

At this order the pressure source is
\[
S_3=S_{aE}+S_{CD},
\]
so
\[
\boxed{\deg S_3\le6.}
\]
For a pressure coefficient \(r^{-8}P_l(c)\),
\[
-\Delta(r^{-8}P_l)=(l(l+1)-56)r^{-10}P_l.
\]
The only resonant angular degree is \(l=7\). Since the source has degree at most six, its \(P_7\) projection vanishes. Therefore no \(r^{-8}\log r\,P_7\) pressure term is forced at this order under the stated polynomial-tail assumptions.

This is a degree-selection result, not a claim that a free harmonic \(r^{-8}P_7\) term is absent. Global matching can still determine such a homogeneous contribution. Higher orders must be audited separately.

## 5. Scope and next step

The result assumes the differentiated axisymmetric expansion and the stated angular-degree classes. It does not establish that the candidate DSS profile has these tails, that the expansion exists, or that the profile is compatible with finite-energy initial data. It does not prove blow-up.

The next useful task is to continue the degree recursion with all free harmonic modes placed in the correct subsequent velocity coefficient, and to substitute the actual lower-order profile equations where available. Non-axisymmetric modes require a separate spherical-harmonic representation; the one-variable polynomial degree argument does not cover them.

## 6. Reproducibility

Run:

    python3 -B research/check_dss_next_order_no_l7_resonance.py
    python3 -B research/test_dss_next_order_no_l7_resonance.py

The exact-rational checker samples the allowed coefficient spaces and verifies both source-degree bounds. Tests include all highest-degree basis channels. These are algebraic regression checks, not a numerical profile or blow-up verification.
