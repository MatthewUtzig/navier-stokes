# Explicit angular divergence correction for a homogeneous DSS tail

**Date:** 2026-12-05 19:35 UTC  
**Status:** exact analytic construction for the leading homogeneous tail; remainder estimate is conditional on the standard annular divergence right inverse.  
**Related files:** DSS_RADIAL_CUTOFF_DOT_H1_COMPATIBILITY_20261205.md, DSS_ZERO_TRACE_DIVERGENCE_CORRECTION_LOWER_BOUND_20261205.md.

## 1. Leading homogeneous tail

Write a smooth degree-\(-1\) vector field on \(\mathbb R^3\setminus\{0\}\) as
\[
W_{\mathrm{lead}}(r,\omega)
=\frac1r\left(A_r(\omega)\omega+A_T(\omega)\right),
\]
where \(A_T\) is tangent to \(S^2\). In spherical coordinates,
\[
\operatorname{div}W_{\mathrm{lead}}
=r^{-2}\left(A_r+\operatorname{div}_{S^2}A_T\right).
\]
Thus divergence-freeness gives
\[
\operatorname{div}_{S^2}A_T=-A_r,
\qquad
\int_{S^2}A_r\,d\omega=0.
\]
The mean-zero identity makes the spherical Poisson problem
\[
\Delta_{S^2}\psi=A_r,\qquad
\int_{S^2}\psi\,d\omega=0
\]
solvable, with a smooth mean-zero solution whenever \(A_r\) is smooth.

## 2. Explicit correction

Let \(\chi_R(r)=\chi(r/R)\), with \(\chi'\) supported in \(1<s<2\), and put \(s=r/R\). The leading cutoff defect is
\[
f_R^{\mathrm{lead}}
=\nabla\chi_R\cdot W_{\mathrm{lead}}
=R^{-2}s^{-1}\chi'(s)A_r(\omega).
\]
Define the tangential correction
\[
\boxed{
z_R^{\mathrm{lead}}(r,\omega)
=R^{-1}\chi'(s)\nabla_{S^2}\psi(\omega).
}
\]
A tangential vector field \(B(\omega)\) has Euclidean divergence \(r^{-1}\operatorname{div}_{S^2}B\). Therefore
\[
\begin{aligned}
\operatorname{div}z_R^{\mathrm{lead}}
&=R^{-1}r^{-1}\chi'(s)\Delta_{S^2}\psi\\
&=R^{-2}s^{-1}\chi'(s)A_r\\
&=f_R^{\mathrm{lead}}.
\end{aligned}
\]
Since \(\chi'\) vanishes at the transition endpoints, \(z_R^{\mathrm{lead}}\) has zero trace on both annulus boundaries. It is smooth and supported entirely in the transition annulus.

## 3. Norm scaling and symmetry

For every \(1\leq p<\infty\),
\[
\|z_R^{\mathrm{lead}}\|_{L^p(A_R)}
=R^{3/p-1}
\left(\int_1^2s^2|\chi'(s)|^p\,ds
\int_{S^2}|\nabla_{S^2}\psi|^p\,d\omega\right)^{1/p}.
\]
In particular,
\[
\|z_R^{\mathrm{lead}}\|_2=O(R^{1/2}),\qquad
\|z_R^{\mathrm{lead}}\|_3=O(1),\qquad
\|z_R^{\mathrm{lead}}\|_6=O(R^{-1/2}).
\]
Differentiating in \(x\) introduces one additional factor \(R^{-1}\), so
\[
\boxed{\|\nabla z_R^{\mathrm{lead}}\|_2=O(R^{-1/2}).}
\]
Thus the leading correction is small in \(\dot H^1\), even though its critical \(L^3\) norm is scale-invariant.

The mean-zero solution \(\psi\) is unique. Since the Laplace–Beltrami operator commutes with rotations, the map \(A_r\mapsto\nabla_{S^2}\psi\) preserves every angular symmetry of \(A_r\). This gives a canonical symmetry-compatible correction for the homogeneous leading tail.

## 4. Faster-decaying remainder

Suppose the actual profile has
\[
W=W_{\mathrm{lead}}+E,\qquad
|E(x)|\leq C|x|^{-1-\delta},\quad \delta>0,
\]
with \(\operatorname{div}E=0\) on an exterior region. Then
\[
f_R^{\mathrm{rem}}=\nabla\chi_R\cdot E
\]
satisfies
\[
\|f_R^{\mathrm{rem}}\|_{L^2(A_R)}
=O(R^{-1/2-\delta}).
\]
If the profile and leading tail have zero flux through spheres, then \(f_R^{\mathrm{rem}}\) has zero mean on the annulus. A bounded right inverse \(\mathcal B_A:L^2_0(A)\to W^{1,2}_0(A)^3\) on the fixed reference annulus, transported by dilation, gives
\[
\|\nabla z_R^{\mathrm{rem}}\|_2
\leq C_A\|f_R^{\mathrm{rem}}\|_2
=O(R^{-1/2-\delta}).
\]
The full correction
\[
z_R=z_R^{\mathrm{lead}}+z_R^{\mathrm{rem}}
\]
then solves \(\operatorname{div}z_R=\nabla\chi_R\cdot W\), with
\[
\|\nabla z_R\|_2=O(R^{-1/2}).
\]
Consequently \(\chi_R W-z_R\) is compactly supported, divergence-free, and converges to \(W\) in \(\dot H^1\) at rate \(O(R^{-1/2})\), under the stated tail and flux hypotheses.

## 5. Exact degree-one example

Take
\[
\phi(\omega)=\omega_3,\qquad
A_r=2\phi,\qquad A_T=\nabla_{S^2}\phi.
\]
Since \(\Delta_{S^2}\phi=-2\phi\), the mean-zero Poisson solution is \(\psi=-\phi\), and
\[
z_R^{\mathrm{lead}}=-R^{-1}\chi'(s)\nabla_{S^2}\phi.
\]

Use the quintic transition \(t=s-1\),
\[
\chi(s)=1-10t^3+15t^4-6t^5,\quad 1\leq s\leq2,
\]
extended by \(1\) for \(s\leq1\) and \(0\) for \(s\geq2\). Then
\[
\chi'=-30t^2(1-t)^2,\qquad
\chi''=-60t(1-t)(1-2t).
\]
The exact radial integrals are
\[
\int_1^2s^2|\chi'|^3\,ds=\frac{5100}{1001},
\]
\[
\int_1^2s^2|\chi''|^2\,ds=40,\qquad
\int_1^2|\chi'|^2\,ds=\frac{10}{7}.
\]
For \(B=\nabla_{S^2}\phi\), the angular integrals are
\[
\int_{S^2}|B|^3\,d\omega=\frac{3\pi^2}{4},\quad
\int_{S^2}|B|^2\,d\omega=\frac{8\pi}{3},\quad
\int_{S^2}|D_{S^2}B|^2\,d\omega=\frac{16\pi}{3}.
\]
Combining these gives the exact scale laws
\[
\boxed{\|z_R^{\mathrm{lead}}\|_3^3=\frac{3825\pi^2}{1001}}
\]
and
\[
\boxed{\|\nabla z_R^{\mathrm{lead}}\|_2^2=\frac{800\pi}{7R}.}
\]
The first quantity is independent of \(R\); the second tends to zero.

## 6. Interpretation and limits

1. The leading homogeneous tail has an explicit smooth divergence correction; a generic Bogovskii solve is needed only for the faster-decaying remainder.
2. The correction preserves angular symmetries inherited from \(A_r\).
3. The construction requires \(A_r\) to have zero spherical mean, which follows from divergence-freeness of the homogeneous tail.
4. The remainder correction requires zero-flux compatibility and the standard \(L^2\) right inverse on the reference annulus.
5. This is a localization lemma, not a construction of the Alpöge–Buckmaster profile or its interval certificate.
6. The actual profile's leading coefficient, remainder decay, symmetries, and the exact stability hypotheses must still be checked against the paper and certificate.

## 7. Regression checker

Run:

~~~sh
python3 -B -W error research/check_dss_homogeneous_tail_explicit_angular_correction.py
~~~

The checker verifies the displayed polynomial integrals and scaling identities using exact rational arithmetic. It does not verify the profile hypotheses or the general spherical Poisson construction.

## 8. General exact energy coefficient from Bochner

The degree-one calculation extends to every smooth mean-zero angular radial coefficient \(A_r\). Let \(\psi\) be the mean-zero solution of \(\Delta_{S^2}\psi=A_r\), and set \(B=\nabla_{S^2}\psi\). For the quintic cutoff, the radial factors are
\[
J_1=\int_1^2s^2|\chi''(s)|^2\,ds=40,\qquad
J_2=\int_1^2|\chi'(s)|^2\,ds=\frac{10}{7}.
\]
The Euclidean derivative of a tangent vector field on the unit sphere splits into its covariant derivative and its normal component. Thus
\[
\int_{S^2}|D_{S^2}B|^2\,d\omega
=\int_{S^2}\left(|\nabla_{S^2}^2\psi|^2+
|\nabla_{S^2}\psi|^2\right)d\omega.
\]
The integrated Bochner identity on the unit two-sphere gives
\[
\int_{S^2}\left(|\nabla_{S^2}^2\psi|^2+
|\nabla_{S^2}\psi|^2\right)d\omega
=\int_{S^2}|\Delta_{S^2}\psi|^2\,d\omega
=\|A_r\|_2^2.
\]
Consequently the exact energy coefficient is
\[
\boxed{
\|\nabla z_R^{\mathrm{lead}}\|_2^2
=\frac1R\left(
40\|\nabla_{S^2}\psi\|_2^2+
\frac{10}{7}\|A_r\|_2^2
\right).
}
\]
Also,
\[
\|z_R^{\mathrm{lead}}\|_2^2
=R\frac{250}{77}\|\nabla_{S^2}\psi\|_2^2,
\qquad
\|z_R^{\mathrm{lead}}\|_3^3
=\frac{5100}{1001}\|\nabla_{S^2}\psi\|_{L^3(S^2)}^3.
\]
The L3 quantity is independent of R, while the homogeneous energy correction decays exactly as R^(-1/2).

For a single spherical harmonic of degree ell, let lambda=ell(ell+1), take A_r=lambda phi, and normalize phi in L2(S2). Then psi=-phi and
\[
\|\nabla z_R^{\mathrm{lead}}\|_2^2
=\frac{\lambda}{R}\left(40+\frac{10}{7}\lambda\right).
\]
This formula provides a direct way to estimate the cutoff cost of each angular mode. For a sum of modes, the general Bochner formula above applies without mode-by-mode cross terms after orthogonal decomposition.

**Research use:** once the actual profile's angular coefficients are available, compute the spherical Poisson solution and evaluate the displayed H1 coefficient. This gives a quantitative localization radius for any positive stability threshold. It does not replace verification of the actual profile or its certificate.

## 9. Compatibility with discrete screw symmetry

The angular correction also preserves a time-dependent discrete self-similarity relation. Let \(\tau\) denote logarithmic time, and suppose the leading radial coefficient obeys
\[
A_r(\tau+S,\omega)=A_r(\tau,Q^{-1}\omega)
\]
for a fixed rotation \(Q\in SO(3)\). For each \(\tau\), solve
\[
\Delta_{S^2}\psi(\tau,\omega)=A_r(\tau,\omega),\qquad
\int_{S^2}\psi(\tau,\omega)\,d\omega=0.
\]
Rotational invariance of \(\Delta_{S^2}\) and uniqueness of the mean-zero solution imply
\[
\psi(\tau+S,\omega)=\psi(\tau,Q^{-1}\omega),
\]
and therefore
\[
\nabla_{S^2}\psi(\tau+S,\omega)
=Q\nabla_{S^2}\psi(\tau,Q^{-1}\omega).
\]
Consequently the time-dependent correction
\[
z_R^{\mathrm{lead}}(\tau,r,\omega)
=R^{-1}\chi'(r/R)\nabla_{S^2}\psi(\tau,\omega)
\]
inherits the same discrete screw symmetry. The radial cutoff itself is rotation-invariant, so this construction does not break the profile's combined log-time/rotation symmetry. If time derivatives of the correction are needed, the same argument applies provided the corresponding time derivatives of \(A_r\) have the required uniform bounds.

This is a structural compatibility result. The actual rotation \(Q\), period \(S\), and uniform regularity of the profile coefficients still need to be read from the paper/certificate.

## 10. Hodge interpretation and the zero-radial-tail case

The map \(A_r\mapsto\nabla_{S^2}\psi\), with \(\Delta_{S^2}\psi=A_r\), is the gradient part of the spherical Hodge decomposition. It is the minimum-\(L^2(S^2)\)-norm tangential field \(B\) satisfying \(\operatorname{div}_{S^2}B=A_r\): if another solution is \(B=\nabla_{S^2}\psi+X\) with \(\operatorname{div}_{S^2}X=0\), then
\[
\int_{S^2}\nabla_{S^2}\psi\cdot X\,d\omega
=-\int_{S^2}\psi\,\operatorname{div}_{S^2}X\,d\omega=0,
\]
so
\[
\|B\|_2^2=\|\nabla_{S^2}\psi\|_2^2+\|X\|_2^2.
\]
Thus the explicit correction is the energy-minimal angular solution of the leading divergence-cancellation problem.

If \(A_r\equiv0\), the leading homogeneous tail is purely tangential and radial cutoff already preserves its divergence:
\[
\nabla\chi_R\cdot W_{\mathrm{lead}}=0.
\]
No leading-tail correction is needed in that special case; only any faster-decaying remainder has to be handled.

## 11. Spectral formula for profile data

Expand the mean-zero radial coefficient in orthonormal spherical harmonics:
\[
A_r(\omega)=\sum_{\ell\geq1}\sum_{m=-\ell}^{\ell}
a_{\ell m}Y_{\ell m}(\omega),\qquad
\lambda_\ell=\ell(\ell+1).
\]
The mean-zero Poisson solution is
\[
\psi(\omega)=-\sum_{\ell\geq1}\sum_m
\frac{a_{\ell m}}{\lambda_\ell}Y_{\ell m}(\omega).
\]
Parseval and the Bochner identity give the directly computable coefficient
\[
\boxed{
\|\nabla z_R^{\mathrm{lead}}\|_2^2
=\frac1R\sum_{\ell\geq1}\sum_m
\left(\frac{40}{\lambda_\ell}+\frac{10}{7}\right)
|a_{\ell m}|^2.
}
\]
Likewise,
\[
\|z_R^{\mathrm{lead}}\|_2^2
=R\frac{250}{77}
\sum_{\ell,m}\frac{|a_{\ell m}|^2}{\lambda_\ell}.
\]
This turns the leading-tail localization cost into a weighted sum of the profile's certified angular coefficients. It can be evaluated directly from a spherical-harmonic/Fourier certificate, without numerically solving the spherical Poisson equation.

If the stability theorem has perturbation threshold epsilon and the full localization estimate is bounded by C_profile R^(-1/2), a sufficient radius is R>(C_profile/epsilon)^2. The actual coefficient list, remainder constant, and threshold must be taken from the verified profile and proposition; none is inferred here.
