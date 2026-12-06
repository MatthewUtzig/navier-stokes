# D19 divergence-free sharpness of the degree-37 angular tail shift

**Date:** 2026-12-06

**Status:** exact model witness for the uniform angular selection cutoff, including the complete vector-field contraction. It does not recover the actual profile coefficients, establish nonvanishing of the actual order-19 coefficient, or prove blow-up.

## 1. Result

The degree-37 shift in the D19 bilinear stress-Hessian tail estimate cannot be uniformly reduced to degree 36 using only:

- the degree-37 Hessian-kernel selection rule;
- full D19 spatial symmetry;
- the half-period/Floquet parity rule; and
- three-dimensional divergence-free constraints.

A fully D19-equivariant pair of smooth poloidal angular fields, at radial orders 9 and 10, has a nonzero omitted high-tail interaction between scalar component degrees 40 and 3. At cutoff \(N=39\), degree 40 is omitted, while degree 3 is exactly \(N-36\). The degree-40-by-degree-1 interaction vanishes, so the nonzero high-tail contribution specifically requires the degree-3 partner.

The complete four-term vector contraction is also nonzero. This closes the possible concern that the selected degree-40-by-degree-3 component interaction might be canceled by the other harmonic components of the divergence-free fields.

This is a sharpness witness for a **uniform support shift**, not evidence that the actual Alpöge–Buckmaster profile has these coefficients.

## 2. D19- and Floquet-compatible scalar harmonics

Let \(w=x+iy\), and define
\[
\Phi_1(x,y,z)=-i\,z\bigl(w^{38}-\overline w^{38}\bigr)
=2z\,\operatorname{Im}(w^{38}),
\qquad
\Phi_2(x,y,z)=2z^2-x^2-y^2.
\]
They are real homogeneous harmonic polynomials of degrees 39 and 2.

Let \(Q\) be rotation by \(2\pi/19\) about the \(z\)-axis, and let \(S=R_x(\pi)\), so \(S(x,y,z)=(x,-y,-z)\). Both scalar harmonics are invariant under \(Q\) and \(S\), hence under \(D_{19}\). Their azimuthal modes are \(m=\pm38\) and \(m=0\), respectively.

For the screw/Floquet indexing \(j=m/19\), these modes have \(j=\pm2\) and \(j=0\). The zero temporal frequencies \(n=0\) satisfy \(n\equiv j\pmod 2\). The poloidal construction below commutes with orthogonal rotations, so the resulting vector fields are D19-equivariant.

The target Hessian
\[
K_{ij}=\partial_i\partial_j\Phi_1
\]
is symmetric, and every nonzero Cartesian component is a homogeneous harmonic polynomial of degree 37.

## 3. Divergence-free poloidal fields

For a homogeneous harmonic polynomial \(H_\ell\) of degree \(\ell\), define
\[
U_{\ell,\lambda}[H_\ell]
=r^{-\lambda}\left(H_\ell(\omega)\,\omega+
t_{\ell,\lambda}\nabla_{S^2}H_\ell(\omega)\right),
\qquad
t_{\ell,\lambda}=\frac{2-\lambda}{\ell(\ell+1)}.
\]
Since \(\Delta_{S^2}H_\ell=-\ell(\ell+1)H_\ell\),
\[
\nabla\cdot U_{\ell,\lambda}
=r^{-\lambda-1}\left((2-\lambda)-
t_{\ell,\lambda}\ell(\ell+1)\right)H_\ell=0.
\]
Thus these are exact divergence-free homogeneous vector fields, smooth as angular fields on \(S^2\).

On \(r=1\), the \(i\)-th Cartesian component is
\[
F_i=(1-\ell t)x_iH_\ell+t\,\partial_iH_\ell.
\]
It splits into scalar spherical harmonics of degrees \(\ell+1\) and \(\ell-1\):
\[
F_i^+=(1-\ell t)
\left(x_iH_\ell-\frac{r^2}{2\ell+1}\partial_iH_\ell\right),
\qquad
F_i^-=\frac{1+(\ell+1)t}{2\ell+1}\partial_iH_\ell.
\]
The first polynomial is harmonic of degree \(\ell+1\); the second is harmonic of degree \(\ell-1\).

Choose
\[
(\ell_1,\lambda_1)=(39,19),\qquad
(\ell_2,\lambda_2)=(2,21).
\]
The radial orders are \(a_1=(\lambda_1-1)/2=9\) and \(a_2=10\), with
\[
\lambda_1+\lambda_2=40=39+1,
\]
the order-19 resonance relation.

The exact rational parameters are
\[
t_1=-\frac{17}{1560},\qquad
t_2=-\frac{19}{6},
\]
\[
c_{1,+}=\frac{741}{520},\quad
c_{1,-}=\frac{22}{3081},\qquad
c_{2,+}=\frac{22}{3},\quad
c_{2,-}=-\frac{17}{10}.
\]
Thus the Cartesian components of the first field have degrees 40 and 38, while those of the second have degrees 3 and 1.

## 4. Exact full-vector stress calculation

For vector-valued angular fields \(F,G\), define
\[
\mathcal Q(F,G)=
\frac1{4\pi}\int_{S^2}F_jG_iK_{ij}\,d\omega.
\]
Write \(F_1=F_1^++F_1^-\) and \(F_2=F_2^++F_2^-\), using the degree decompositions above.

Exact rational polynomial integration gives
\[
\mathcal Q(F_1^+,F_2^+)
=-\frac{27276388805055070754308096}
{564596096773992203997019125},
\]
\[
\mathcal Q(F_1^+,F_2^-)=0,
\]
\[
\mathcal Q(F_1^-,F_2^+)
=-\frac{9348623363079927408002859008}
{815527695340210961329027625},
\]
\[
\mathcal Q(F_1^-,F_2^-)
=\frac{97620759933881305857523712}
{10323135384053303307962375}.
\]

Therefore the complete contraction, with every Cartesian component included, is
\[
\boxed{
\mathcal Q(F_1,F_2)=
-\frac{27276388805055070754308096}
{13272602636639961395951625}\ne0.
}
\]
In fact,
\[
\mathcal Q(F_1,F_2)
=\frac{553}{13}\mathcal Q(F_1^+,F_2^+).
\]

More importantly for the tail estimate, the entire omitted high-degree part of the first field interacts with the full second field as
\[
\mathcal Q(F_1^+,F_2)
=\mathcal Q(F_1^+,F_2^+)+\mathcal Q(F_1^+,F_2^-)
=\mathcal Q(F_1^+,F_2^+)\ne0.
\]
The degree-40 tail therefore genuinely requires the degree-3 partner. No cancellation by the degree-1 partner occurs.

## 5. Why the shift 37 is sharp

At \(N=39\), the degree-40 component is in the high tail. The required partner degree is
\[
3=N-36.
\]
A proposed narrower partner tail \(G_{>N-36}\) excludes degree 3, whereas the degree-37 selection rule correctly retains it in \(G_{>N-37}\), since \(3>N-37=2\).

The exact nonzero high-tail contraction above proves that the degree-3 partner cannot be discarded uniformly, even within the D19/Floquet-compatible divergence-free poloidal class.

This does not remove any P-P, T-T, P-T or T-P sector from the actual profile calculation. It proves only that incompressibility and the stated symmetries alone cannot improve the uniform angular support shift.

## 6. Reproducibility and scope

Run:
python3 -B research/check_dss_d19_divfree_angular_band_sharpness.py

The standard-library checker verifies the harmonic identities, D19 half-turn invariance, divergence-free poloidal parameters, component harmonic degrees, all four exact contraction terms, the complete vector contraction, and the nonzero omitted high-tail interaction.

The witness uses exact rational angular fields on \(S^2\). It is not a global finite-energy Navier–Stokes solution and is not asserted to be the actual profile. It does not determine the actual order-19 coefficient or its sign.

**Classification:** exact model sharpness result for the uniform degree-37 angular tail shift; not a blow-up theorem.
