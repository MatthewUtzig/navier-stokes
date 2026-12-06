# Log-radius-periodic far-field transport for DSS Navier–Stokes profiles

**Date:** 2026-12-05  
**Status:** conditional transport reduction and cylinder operators  
**Purpose:** remove the unjustified assumption that the leading r^-1 tail must be independent of log(radius).

## 1. Profile equation and transport variable

Consider
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,\qquad \nabla\cdot W=0.
\]
Assume, for large r, uniform bounds strong enough that
\[
W=O(r^{-1}),\quad \nabla W=O(r^{-2}),\quad
\Delta W=O(r^{-3}),\quad \nabla q=O(r^{-3}).
\]
Set rho=log(r), V(s,rho,theta)=r W(s,r theta). Multiplying the profile equation by r gives
\[
\left(\partial_s+\tfrac12\partial_\rho\right)V=O(e^{-2\rho}).
\]
Introduce the characteristic coordinate
\[
\zeta=\rho-\tfrac12s,\qquad
\widetilde V(s,\zeta,\theta)=V(s,\zeta+\tfrac12s,\theta).
\]
Then
\[
\partial_s\widetilde V=O(e^{-s-2\zeta}).
\]
If this estimate is uniform in the required angular norms, integration along characteristics gives a limiting leading profile
\[
F(\zeta,\theta)=\lim_{s\to\infty}\widetilde V(s,\zeta,\theta),
\qquad
W\sim r^{-1}F(\log r-\tfrac12s,\theta).
\]
This is a log-radius-modulated tail, not necessarily a pure homogeneous field.

If the DSS relation is W(s+P,y)=R W(s,R^{-1}y), then the limit obeys
\[
F(\zeta,\theta)=R F(\zeta+\tfrac12P,R^{-1}\theta).
\]
For R=I, F is periodic in log(r) with period P/2. Thus DSS and scale-compatible decay alone do not justify replacing F by a constant angular field A(theta).

## 2. Leading divergence constraint

Write
\[
F(\zeta,\theta)=f(\zeta,\theta)\theta+X(\zeta,\theta),
\qquad X\cdot\theta=0.
\]
A direct polar-coordinate calculation gives
\[
\nabla\cdot(r^{-1}F(\zeta,\theta))
=r^{-2}\left[(\partial_\zeta+1)f+
\operatorname{div}_{S^2}X\right].
\]
Therefore the correct leading constraint is
\[
\boxed{(\partial_\zeta+1)f+\operatorname{div}_{S^2}X=0.}
\]
The simpler condition f+div_S X=0 applies only when F is independent of zeta.

## 3. Differential operators on the log-radius cylinder

For a scalar or Cartesian-component vector F,
\[
\Delta(r^{-1}F(\zeta,\theta))
=r^{-3}\left[
\Delta_{S^2}^{\rm cart}F+
(\partial_\zeta^2-\partial_\zeta)F
\right].
\]
For q=r^-2 Q(zeta,theta),
\[
-\nabla q
=r^{-3}\left[
(2-\partial_\zeta)Q\,\theta-\nabla_{S^2}Q
\right].
\]
The leading convective term is
\[
N_F=r^3(a\cdot\nabla)a
=f(-F+\partial_\zeta F)+D_XF,
\qquad a=r^{-1}F,
\]
where D_X is the ambient Cartesian directional derivative along the tangent vector X on S2.

Since N=r^-3 N_F(zeta,theta),
\[
S_F=r^4\nabla\cdot N
=(\partial_\zeta-1)(N_F)_r+
\operatorname{div}_{S^2}(N_F)_T.
\]
The pressure equation becomes
\[
\boxed{
(\partial_\zeta^2-3\partial_\zeta+2+\Delta_{S^2})Q=-S_F.
}
\]
These formulas reduce to the homogeneous angular equations when all zeta derivatives vanish.

## 4. Pressure harmonic spectrum and the degree-one resonance

For a scalar spherical harmonic Y_lm, let L_l=l(l+1). The pressure operator on its coefficient is
\[
\mathcal P_l=\partial_\zeta^2-3\partial_\zeta+2-L_l.
\]
For an untwisted log-period L and Fourier mode k_n=2 pi n/L, its symbol is
\[
-k_n^2-3i k_n+2-L_l.
\]
For l=1, this is -k_n^2-3i k_n. It vanishes only for the constant log-radius mode n=0. Thus periodic solvability requires the mean degree-one source to vanish; the constant degree-one pressure dipole remains a global normalization mode.

For l=2, the symbol is -k_n^2-3i k_n-4, which is nonzero for every real k_n. At n=0 this recovers Q_2=S_2/4. Nonzero log-periodic modes require the cylinder inverse, not the algebraic factor 1/4.

For a nontrivial DSS rotation, replace ordinary periodic modes by the corresponding twisted/Floquet modes. The possible l=1 kernel is the constant-in-zeta subspace invariant under the rotation. The source compatibility condition is orthogonality to that kernel.

## 5. Generalized degree-one flux compatibility

For the untwisted case R=I, suppose F is periodic in zeta with period L=P/2 and a=r^-1F is divergence-free. Let N=(a dot grad)a=r^-3 N_F and S=div N=r^-4 S_F.

On the annulus R0<r<R0 exp(L), the boundary terms in
\[
\int h\,\operatorname{div}N
=\int_{\partial A}h\,N\cdot n-\int_A b\cdot N,
\qquad h(y)=b\cdot y,
\]
cancel because F and N_F repeat after one log-period. Also
\[
\int_A N_i\,dy
=\int_{\partial A}a_i(a\cdot n)\,dS=0
\]
by the same periodicity, so the volume term vanishes. Changing variables from rho to zeta in the remaining integral gives
\[
\boxed{
\int_0^L\int_{S^2}(b\cdot\theta)S_F(\zeta,\theta)
\,d\omega\,d\zeta=0.
}
\]
Thus the mean degree-one source compatibility is the log-periodic analogue of the exact homogeneous annular identity. With a nontrivial rotation, the corresponding statement is projected onto vectors invariant under the twist; that representation-level projection must be checked for the actual DSS symmetry.

## 6. The r^-3 correction

Allow
\[
W=r^{-1}F(\zeta,\theta)+r^{-3}C(s,\zeta,\theta)+\cdots.
\]
At fixed rho, partial_s zeta=-1/2. The profile transport operator acting on the correction is therefore
\[
\partial_s(r^{-3}C)+\tfrac12r^{-3}C+
\tfrac12 y\cdot\nabla(r^{-3}C)
=r^{-3}(\partial_s-1)C.
\]
Define the leading residual
\[
\mathcal F_F=
(2-\partial_\zeta)Q\,\theta-\nabla_{S^2}Q
+\left[\Delta_{S^2}^{\rm cart}
+\partial_\zeta^2-\partial_\zeta\right]F-N_F.
\]
Coefficient matching gives
\[
\boxed{(\partial_s-1)C=\mathcal F_F.}
\]
The correction divergence constraint is
\[
\boxed{
(\partial_\zeta-1)C_r+
\operatorname{div}_{S^2}C_T=0.
}
\]
The pressure equation implies the matching residual satisfies the same generalized divergence constraint.

On s-periodic coefficients, partial_s-1 has Fourier eigenvalues -1+2 pi i n/P, so it has no kernel. Under the DSS twist, the additional zeta shift and rotation act isometrically; the homogeneous solution e^s D cannot satisfy the twisted periodic condition for P>0. If the forcing is independent of s, C=-mathcal F_F. No r^-3 log(r) correction is forced by this coefficient operator.

## 7. Relationship to the pure homogeneous calculation

The previous homogeneous audits are recovered by setting partial_zeta F=0. In that special case:
- the leading divergence constraint becomes f+div_S X=0;
- the pressure operator becomes Delta_S+2;
- the l=1 source compatibility is pointwise in zeta;
- the l=2 pressure coefficient is S_2/4;
- the degree-one pressure dipole is fixed by the global Riesz normalization.

For a genuinely log-periodic F, the degree-one source compatibility is a mean-over-log-period condition, and the nonzero Fourier modes of Q_1 are determined by the cylinder operator. The constant Q_1 mode remains the global dipole normalization.

## 8. Scope and next verification

The transport limit F exists only if the stated residual estimate is uniform and integrable along characteristics. The actual profile theorem must be checked for the required W, gradient, Laplacian, and pressure-gradient bounds. The existence of F does not itself prove F is nonconstant or constant; that is a separate PDE question.

This reduction is not a blow-up proof. It identifies the correct general far-field system to audit before applying a pure-power r^-1 A(theta)+r^-3 C expansion to the candidate profile.
