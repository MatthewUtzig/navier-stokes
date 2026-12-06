# D19 first-jet full-sphere normalization and stress-Hessian equivalence

**Date:** 2026-12-06
**Classification:** exact angular normalization and integration-by-parts identity, with a finite exact-rational regression. It does not evaluate the unpublished profile certificate, prove the complete resonant coefficient is nonzero, or establish blow-up.

## 1. First allowed zero-frequency pressure harmonic

For the D19 spatial symmetry, the first odd pressure degree that can support a zero logarithmic-frequency mode is \(\ell=39\), with \(|m|=38\). Choose the real invariant sine representative
\[
Y_*(t,\phi)=C\,t(1-t^2)^{19}\sin(38\phi),
\qquad t=\cos\theta,
\]
where
\[
C=\bigl(\pi B_0\bigr)^{-1/2},\qquad
B_0=B\!\left(\frac32,39\right).
\]
The harmonic polynomial is proportional to
\[
H_*(x)=z\,\operatorname{Im}(x+iy)^{38}
      =r^{39}t(1-t^2)^{19}\sin(38\phi).
\]
It is invariant under the \(2\pi/19\) axial rotation and under the perpendicular half-turn
\((t,\phi)\mapsto(-t,-\phi)\).

The normalization follows from
\[
\int_0^{2\pi}\sin^2(38\phi)\,d\phi=\pi,\qquad
\int_{-1}^{1}t^2(1-t^2)^{38}\,dt
=B\!\left(\frac32,39\right).
\]
Thus \(\|Y_*\|_{L^2(S^2)}=1\).

## 2. Smooth pole factor and D19 parity

Let \(\Sigma(t,\phi)\) be a smooth real scalar source invariant under the D19 half-turn, and define its sine coefficient by
\[
b_{38}(t)=\frac1\pi\int_0^{2\pi}
             \Sigma(t,\phi)\sin(38\phi)\,d\phi.
\]
The half-turn invariance gives
\[
b_{38}(-t)=-b_{38}(t).
\]
Smoothness at the two poles for azimuthal order \(38\) gives the standard smooth pole factor
\[
b_{38}(t)=(1-t^2)^{19}h(t),
\]
where \(h\) is smooth on \([-1,1]\). Since \(b_{38}\) is odd, \(h\) is odd. Hence
\[
\boxed{b_{38}(t)=(1-t^2)^{19}t\,p(t^2)}
\]
for a smooth function \(p\) on \([0,1]\). This is a smooth-function factorization, not merely a formal Taylor-series statement.

## 3. Full-sphere projection: the factor of two

The normalized full-sphere projection is
\[
\begin{aligned}
\langle Y_*,\Sigma\rangle_{S^2}
&=\pi C\int_{-1}^{1}t(1-t^2)^{19}b_{38}(t)\,dt\\
&=\pi C\int_{-1}^{1}t^2(1-t^2)^{38}p(t^2)\,dt\\
&=\boxed{\pi C\int_0^1u^{1/2}(1-u)^{38}p(u)\,du}.
\end{aligned}
\tag{1}
\]
In the last step the integrand is even, so the two hemispheres contribute equally; the substitution \(u=t^2\) contributes \(dt=du/(2\sqrt u)\). The two factors of two cancel. Equation (1) is the full-sphere projection. It is not twice the beta integral.

For a polynomial \(p(u)=\sum_{j=0}^N c_j u^j\), this becomes
\[
\boxed{\langle Y_*,\Sigma\rangle
=\pi C\sum_{j=0}^N c_j B_j,\qquad
B_j=B\!\left(j+\frac32,39\right).}
\tag{2}
\]
The first moment and recurrence are
\[
\boxed{B_0=2^{79}\frac{38!\,40!}{80!},\qquad
B_{j+1}=B_j\frac{2j+3}{2j+81}.}
\tag{3}
\]
Consequently all polynomial projection moments can be accumulated using exact rational arithmetic.

## 4. Real versus complex harmonic conventions

If instead the complex basis is
\[
Y_c=C_c\,t(1-t^2)^{19}e^{i38\phi},
\qquad C_c=(2\pi B_0)^{-1/2},
\]
then \(C^2/C_c^2=2\). This is the ordinary difference between one normalized real sine mode and one normalized complex Fourier mode. It is not a north/south hemisphere factor and must not be folded into the coefficient \(c_j\).

A separate model-pair calculation reports the rational value \(\gamma=6403/210\) in an unnormalized complex-harmonic convention. It is a useful regression amplitude, but it is not automatically the real-sine coefficient \(p\). For a real source written as
\[
\Sigma_m(t,\phi)=a(t)e^{i38\phi}+\overline{a(t)}e^{-i38\phi},
\]
the conventions above give
\[
b_{38}^{\sin}(t)=-2\,\operatorname{Im}a(t),\qquad
b_{38}^{\cos}(t)=2\,\operatorname{Re}a(t).
\]
The D19 half-turn condition is \(a(-t)=\overline{a(t)}\): the real part is even and the imaginary part is odd. If, for example, \(a(t)=i\gamma\,t(1-t^2)^{19}\), then the real-sine pole-factor coefficient is \(p\equiv-2\gamma\). The sign and factor depend on the actual phase and on whether both conjugate partners have already been included. Assemble the complete real D19-invariant source before inserting \(p\) into (2). In particular, do not transfer \(6403/210\) directly from a one-sided complex model calculation to \(p\) without checking phase, conjugate-pair and ordered-pair conventions. For a deliberately chosen real-sine test source with \(p\equiv\gamma\), (2) gives \(\pi C\gamma B_0\).

## 5. Equality with the stress-Hessian representation

Let \(U,V\) be smooth divergence-free homogeneous vector fields with degrees \(-\lambda_1\) and \(-\lambda_2\), where \(\lambda_1+\lambda_2=40\). Set
\[
T_{ij}=U_jV_i+V_jU_i,\qquad
S_{UV}=\partial_iU_j\,\partial_jV_i+
       \partial_iV_j\,\partial_jU_i.
\]
Direct differentiation and the two divergence constraints give
\[
S_{UV}=\partial_i\partial_jT_{ij}.
\]
For \(P(x)=r^{39}Y_*(\omega)\), integration by parts on an annulus \(A\) gives
\[
\int_A P S_{UV}\,dx
=\int_A T_{ij}\partial_i\partial_jP\,dx
+\int_{\partial A}
\left(P\,\partial_jT_{ij}n_i
-\partial_iP\,T_{ij}n_j\right)dS.
\tag{4}
\]
The two boundary integrands have scale degree zero:
\[
39-41+2=0,\qquad 38-40+2=0.
\]
If the two boundary traces are related by the profile's half-period screw rotation \(Q=R_z(\pi/19)\), the boundary functional is the same on both spheres because \(P(Qx)=P(x)\). The outer and inner terms in (4) therefore cancel. The volume integrand has radial degree \(-3\), so the remaining radial integral is logarithmic:
\[
\int_A T_{ij}\partial_i\partial_jP\,dx
=\log(r_1/r_0)\,
\int_{S^2}\mathcal T_{ij}(\omega)
             \partial_i\partial_jP(\omega)\,d\omega,
\]
where \(T(r\omega)=r^{-40}\mathcal T(\omega)\).

Thus the full-sphere first-jet projection and the stress-Hessian angular moment are two representations of the same resonant coefficient, provided the exact screw-periodic boundary relation holds. No boundary term may be dropped before checking that relation.

For a complete quadratic source, sum the ordered-pair identity once per ordered pair. Alternatively, combine distinct pairs into the symmetrized tensor \(T\) and use (4) once per unordered pair. Do not apply the symmetrized formula to every ordered pair; that doubles the source.

## 6. Scope and outstanding obligation

This resolves the angular normalization and the boundary-term bookkeeping for the first D19 zero-frequency pressure channel. It does not show that the actual profile has a nonzero \(p\), that the full sum over certificate modes is nonzero, or that the approximate profile's symmetries pass to the exact profile. The unpublished certificate coefficients and a complete profile-specific order-39 source sum remain essential.

The companion checker verifies 16 exact beta moments, the recurrence, the full-versus-northern factor, polynomial projections, real/complex Fourier-pair conversion and parity, and the homogeneous boundary/radial exponents. It is a regression for the algebra above, not a proof of smooth pole factorization or profile existence.
