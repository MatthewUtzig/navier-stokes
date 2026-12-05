# Finite-rotation symmetry gaps for DSS radial tails

**Date:** 2026-12-05
**Status:** exact character-theoretic classification; conditional application to a Navier–Stokes profile.
**Parent:** `DSS_SYMMETRY_IMPROVED_TAIL_SPECTRAL_ENVELOPE_20261205.md`.

## 1. Statement

Every finite subgroup of (SO(3)), up to conjugacy, is cyclic (C_n), rotational dihedral (D_n), tetrahedral (T), octahedral (O), or icosahedral (I). Let (mathcal H_ell) be the degree-(ell) spherical-harmonic representation and define
[
d_ell^G=dim(mathcal H_ell^G).
]
The first positive degree
[
L_G=min{ellgeq1:d_ell^G>0}
]
is the first angular degree a nonzero (G)-invariant scalar can occupy.

The exact classification is
[
L_{C_n}=1,qquad L_{D_n}=2,qquad
L_T=3,qquad L_O=4,qquad L_I=6.
]
Here (ngeq1) for (C_n), and (ngeq2) for (D_n).

## 2. Character formulas

The degree-(ell) character of (SO(3)) at rotation angle (	heta) is
[
chi_ell(	heta)
=
rac{sin((ell+	frac12)	heta)}{sin(	heta/2)}
=1+2sum_{m=1}^{ell}cos(m	heta).
]
For a finite group, Reynolds averaging gives
[
d_ell^G=
rac1{|G|}sum_{gin G}chi_ell(g).
]

The exact special values used below are
[
chi_ell(pi)=(-1)^ell,quad
chi_ell(2pi/3)=(1,0,-1)_{ellmod3},quad
chi_ell(pi/2)=(1,1,-1,-1)_{ellmod4}.
]
For the icosahedral classes, the two order-five character values occur with equal multiplicity. Their sum is the integer
[
chi_ell(2pi/5)+chi_ell(4pi/5)
=2-ell+5lfloorell/5
floor.
]
Indeed, (cos(2pi m/5)+cos(4pi m/5)) equals (2) when (5mid m) and (-1/2) otherwise.

For cyclic and dihedral groups, the weight basis (m=-ell,ldots,ell) gives
[
d_ell^{C_n}=2lfloorell/n
floor+1,
qquad
d_ell^{D_n}=

rac{2lfloorell/n
floor+1+(-1)^ell}{2}.
]
The second formula averages the (n) axial rotations and (n) half-turns about horizontal axes.

For the three polyhedral groups, the character-class counts give
[
d_ell^T=

rac{(2ell+1)+8chi_ell(2pi/3)+3(-1)^ell}{12},
]
[
d_ell^O=

rac{(2ell+1)+6chi_ell(pi/2)
+8chi_ell(2pi/3)+9(-1)^ell}{24},
]
[
d_ell^I=

rac{(2ell+1)+15(-1)^ell
+20chi_ell(2pi/3)
+12[chi_ell(2pi/5)+chi_ell(4pi/5)]}{60}.
]
All displayed values are exact integers; no floating-point trigonometry is used.

## 3. First invariant degrees

| Rotation group | (L_G) | (d_{L_G}^G) | Example / witness |
|---|---:|---:|---|
| (C_n) | 1 | 1 for (ngeq2) | axial coordinate (z) |
| (D_n) | 2 | 2 if (n=2), otherwise 1 | (2z^2-x^2-y^2) |
| (T) | 3 | 1 | (xyz) |
| (O) | 4 | 1 | (x^4+y^4+z^4-
rac35r^4) |
| (I) | 6 | 1 | character average |

For (D_n), the degree-one fixed vector is eliminated by a horizontal half-turn, while the displayed trace-free quadratic is invariant. For (T,O,I), substitution in the exact character formulas gives zero in every positive degree below (3,4,6), respectively, and dimension one at the first permitted degree. The (T) and (O) witnesses are harmonic by direct Laplacian calculation; the positive character average at degree six proves existence of the (I)-invariant harmonic line.

## 4. Consequence for the Navier–Stokes cutoff correction

For a degree-(-1) divergence-free leading tail
[
W_{
m lead}(r,omega)=r^{-1}A(omega),
qquad
A_r(omega)=omegacdot A(omega),
]
equivariance (A(Qomega)=QA(omega)) implies
[
A_r(Qomega)=(Qomega)cdot QA(omega)=A_r(omega).
]
Thus the spherical-harmonic expansion of (A_r) is supported only in degrees with (d_ell^G>0).

The parent quintic-cutoff identity is
[
|
abla z_R^{
m lead}|_2^2
=
rac1Rsum_{ellgeq1}sum_m
left(
rac{40}{ell(ell+1)}+
rac{10}{7}
ight)
|a_{ell m}|^2.
]
If the first permitted degree is (L_G), then
[
oxed{
|
abla z_R^{
m lead}|_2^2
leq
rac1Rleft(
rac{10}{7}
+
rac{40}{L_G(L_G+1)}
ight)|A_r|_2^2.
}
]
The coefficient is sharp among spectra supported in degrees (ellgeq L_G), with equality for a single degree-(L_G) harmonic.

| Symmetry | (L_G) | Sharp cutoff coefficient |
|---|---:|---:|
| (C_n) | 1 | (150/7) |
| (D_n) | 2 | (170/21) |
| (T) | 3 | (100/21) |
| (O) | 4 | (24/7) |
| (I) | 6 | (50/21) |

Relative to the unrestricted (L=1) coefficient, the icosahedral case reduces this leading correction bound by a factor of nine. This is a symmetry-only bound; the faster-decaying tail correction and truncation terms from the parent localization estimate must still be added.

## 5. Symmetry and certificate boundaries

- The group must be an actual spatial symmetry of the profile, with the stated vector action. It cannot be inferred from a plot or a numerically suggestive coefficient pattern.
- In the Lean interface, profile invariance is imposed for certificate symmetries with zero similarity-time shift. A space-time symmetry with a nonzero shift does not by itself give fixed-time angular invariance; it may constrain Floquet/log-time modes, but needs a separate argument.
- If a finite subgroup (Gleq O(3)) includes reflections, its rotational subgroup (G^+=Gcap SO(3)) gives a safe lower-degree bound: (mathcal H_ell^Gsubseteqmathcal H_ell^{G^+}), so improper symmetries can only remove additional modes. The table uses (G^+); the exact full-(O(3)) gap may be larger.
- The Alpöge–Buckmaster certificate and its actual symmetry matrices/coefficients are not present in this checkout. No member of the table is attributed to their profile.

## 6. Reproduction and scope

Run:

```sh
python3 -B -W error research/check_finite_rotation_group_spectral_gaps.py
```

The checker verifies exact integrality/nonnegativity of the character averages through degree 256, the first invariant degrees, the cyclic/dihedral dimension formulas for orders 1–32, and all five exact cutoff constants. It uses only Python integers and `fractions.Fraction`; no numerical trigonometry, external package, network access, or native build is needed.

**Conclusion:** this closes the finite-rotation-group classification of the symmetry-only angular cutoff constant. It is an exact representation-theoretic and localization improvement, conditional on the actual profile symmetry. It does not construct a DSS profile, verify the unpublished interval certificate, or prove Navier–Stokes blow-up.
