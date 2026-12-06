# D19 divergence-free sharpness of the degree-37 angular tail band

**Date:** 2026-12-06

**Status:** exact model witness closing the divergence-free sharpness question for the uniform angular selection cutoff. It does not recover the actual profile coefficients, establish nonvanishing of the complete order-19 coefficient, or prove blowup.

## 1. Result

The degree-37 shift in the D19 bilinear stress-Hessian tail estimate cannot be improved to degree 36 using only:

- the degree-37 Hessian kernel selection rule;
- full D19 spatial symmetry;
- the half-period/Floquet parity rule; and
- three-dimensional divergence-free constraints.

A fully D19-invariant pair of smooth poloidal angular fields, with radial orders (a=9) and (b=10), has a nonzero boundary interaction between scalar component degrees 40 and 3. These degrees differ by exactly 37. At cutoff (N=39), the degree-40 component is omitted while the degree-3 partner is required in the (G_{>N-37}) tail and would be lost by the proposed narrower (G_{>N-36}) tail.

This is a sharpness witness for the *uniform support shift*. It is not evidence that the actual profile has these coefficients.

## 2. D19- and Floquet-compatible scalar harmonics

Let
[
w=x+iy,qquad ar w=x-iy,
]
and define the real solid harmonics
[
Phi_{39,38}(x,y,z)
=-iigl(zw^{38}-zar w^{38}igr),
qquad
Phi_{2,0}(x,y,z)=2z^2-x^2-y^2.
]
They are homogeneous harmonic polynomials of degrees 39 and 2.

Let (Q) be rotation by (2pi/19) about the (z)-axis and (S=R_x(pi)). Both harmonics are invariant under (Q) and (S), hence under (D_{19}=langle Q,S
angle). The first harmonic is the real sine-type combination of (m=pm38); the second has (m=0).

In the screw/Floquet indexing (j=m/19), these modes have (j_1=2) and (j_2=0). The zero frequencies (n_1=n_2=0) satisfy (nequiv jpmod 2) for both factors.

The target pressure harmonic is (Phi_{39,38}). Its Hessian
[
K_{ij}=partial_ipartial_jPhi_{39,38}
]
has scalar harmonic degree 37 in every nonzero Cartesian component.

## 3. Divergence-free poloidal fields and component decomposition

For a homogeneous harmonic polynomial (H_ell) of degree (ell), restrict (H_ell) to the unit sphere and set
[
U_{ell,lambda}[H_ell]
=r^{-lambda}left(H_ell(omega),omega
+t_{ell,lambda}
abla_{S^2}H_ell(omega)
ight),
qquad
t_{ell,lambda}=rac{2-lambda}{ell(ell+1)}.
]
Since (Delta_{S^2}H_ell=-ell(ell+1)H_ell),
[

ablacdot U_{ell,lambda}
=r^{-lambda-1}igl((2-lambda)-t_{ell,lambda}ell(ell+1)igr)H_ell=0.
]
Thus these are exact divergence-free homogeneous vector fields.

On (r=1), the (i)-th Cartesian component is
[
F_i=(1-ell t)x_iH_ell+t,partial_iH_ell.
]
The identity
[
x_iH_ell=
left(x_iH_ell-rac{r^2}{2ell+1}partial_iH_ell
ight)
+rac{r^2}{2ell+1}partial_iH_ell
]
splits it into scalar spherical harmonics of degrees (ell+1) and (ell-1):
[
F_i^{(ell+1)}
=(1-ell t)left(x_iH_ell-rac{r^2}{2ell+1}partial_iH_ell
ight),
qquad
F_i^{(ell-1)}
=rac{1+t(ell+1)}{2ell+1}partial_iH_ell.
]
The degree-((ell+1)) polynomial in parentheses is harmonic because
(Delta(x_iH_ell)=2partial_iH_ell) and
(Delta(r^2partial_iH_ell)=2(2ell+1)partial_iH_ell).

Choose
[
(ell_1,lambda_1)=(39,19),qquad
(ell_2,lambda_2)=(2,21).
]
These correspond to radial orders (a_1=(lambda_1-1)/2=9) and
(a_2=(lambda_2-1)/2=10), and
(lambda_1+lambda_2=40=39+1), the order-19 resonance relation.

The exact coefficients are
[
t_1=-rac{17}{1560},quad
c_{1,+}=rac{741}{520},quad c_{1,-}=rac{22}{3081},
]
[
t_2=-rac{19}{6},quad
c_{2,+}=rac{22}{3},quad c_{2,-}=-rac{17}{10}.
]
Here (c_{ell,+}=1-ell t_{ell,lambda}) multiplies degree (ell+1), and
(c_{ell,-}=(1+t_{ell,lambda}(ell+1))/(2ell+1)) multiplies degree (ell-1).

The full vector fields are D19-equivariant because the poloidal construction commutes with rotations and the scalar harmonics above are D19-invariant. Their scalar Cartesian components have degrees ((38,40)) and ((1,3)), respectively.

## 3. Divergence-free poloidal fields and component decomposition

For a homogeneous harmonic polynomial \(H_\ell\) of degree \(\ell\), restrict it to the unit sphere and set
\[
U_{\ell,\lambda}[H_\ell]=r^{-\lambda}\left(H_\ell(\omega)\,\omega+t_{\ell,\lambda}\nabla_{S^2}H_\ell(\omega)\right),
\qquad t_{\ell,\lambda}=\frac{2-\lambda}{\ell(\ell+1)}.
\]
Since \(\Delta_{S^2}H_\ell=-\ell(\ell+1)H_\ell\),
\[
\nabla\cdot U_{\ell,\lambda}=r^{-\lambda-1}\bigl((2-\lambda)-t_{\ell,\lambda}\ell(\ell+1)\bigr)H_\ell=0.
\]
Thus these are exact divergence-free homogeneous vector fields.

On \(r=1\), the \(i\)-th Cartesian component is
\[
F_i=(1-\ell t)x_iH_\ell+t\,\partial_iH_\ell.
\]
The identity
\[
x_iH_\ell=\left(x_iH_\ell-\frac{r^2}{2\ell+1}\partial_iH_\ell\right)+\frac{r^2}{2\ell+1}\partial_iH_\ell
\]
splits it into scalar spherical harmonics of degrees \(\ell+1\) and \(\ell-1\):
\[
F_i^{(\ell+1)}=(1-\ell t)\left(x_iH_\ell-\frac{r^2}{2\ell+1}\partial_iH_\ell\right),
\qquad F_i^{(\ell-1)}=\frac{1+t(\ell+1)}{2\ell+1}\partial_iH_\ell.
\]
The degree-\((\ell+1)\) polynomial is harmonic because \(\Delta(x_iH_\ell)=2\partial_iH_\ell\) and \(\Delta(r^2\partial_iH_\ell)=2(2\ell+1)\partial_iH_\ell\).

Choose \((\ell_1,\lambda_1)=(39,19)\) and \((\ell_2,\lambda_2)=(2,21)\). These correspond to radial orders \(a_1=9\) and \(a_2=10\), and \(\lambda_1+\lambda_2=40=39+1\), the order-19 resonance relation.

The exact coefficients are
\[
t_1=-\frac{17}{1560},\quad c_{1,+}=\frac{741}{520},\quad c_{1,-}=\frac{22}{3081},
\]
\[
t_2=-\frac{19}{6},\quad c_{2,+}=\frac{22}{3},\quad c_{2,-}=-\frac{17}{10}.
\]
The full vector fields are D19-equivariant because the poloidal construction commutes with rotations and the scalar harmonics are D19-invariant. Their scalar Cartesian components have degrees \( (38,40)\) and \( (1,3)\), respectively.
