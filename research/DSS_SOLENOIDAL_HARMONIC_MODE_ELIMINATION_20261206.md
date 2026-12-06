# Mode-by-mode solenoidal reduction for the twisted DSS tail

**Task:** NS-07-S10/S11 interface refinement  
**Date:** 2026-12-06  
**Evidence level:** exact harmonic-algebra consequence, conditional on the differentiated leading-tail constraint and twisted DSS return. This is a Galerkin basis reduction, not a profile existence result.

## 1. Joint Fourier and spherical-harmonic modes

Let the log-radial leading tail satisfy
\[
F(\xi,\theta)=\mathcal U_QF(\xi+P/2,\theta),
\qquad
(\mathcal U_Q\Psi)(\theta)=Q\Psi(Q^{-1}\theta),
\]
where \(Q\) is a rotation through angle \(\alpha\) about the \(z\)-axis. On a vector spherical-harmonic eigenspace with azimuthal character \(e^{im\alpha}\), the allowed Fourier frequencies are
\[
\omega_{n,m}=\frac{4\pi n-2m\alpha}{P},\qquad n\in\mathbb Z.
\]
The differentiated divergence constraint is
\[
(1+\partial_\xi)F_r+\operatorname{div}_{S^2}F_{\tan}=0.
\]

## 2. Explicit poloidal/toroidal coefficient elimination

Fix \(\ell\geq1\) and a scalar spherical harmonic \(Y_{\ell m}\) normalized in any consistent convention. For one allowed frequency \(\omega=\omega_{n,m}\), write
\[
F_{\omega,\ell m}
=e^{i\omega\xi}\left(
a_{\ell m}Y_{\ell m}e_r
+b_{\ell m}\nabla_{S^2}Y_{\ell m}
+c_{\ell m}\,e_r\times\nabla_{S^2}Y_{\ell m}
\right).
\]
The sphere identities are
\[
\operatorname{div}_{S^2}\nabla_{S^2}Y_{\ell m}
=-\ell(\ell+1)Y_{\ell m},\qquad
\operatorname{div}_{S^2}(e_r\times\nabla_{S^2}Y_{\ell m})=0.
\]
Substitution gives the scalar coefficient equation
\[
(1+i\omega)a_{\ell m}-\ell(\ell+1)b_{\ell m}=0.
\]
Consequently the poloidal coefficient is not an independent unknown:
\[
\boxed{\displaystyle
b_{\ell m}=\frac{1+i\omega_{n,m}}{\ell(\ell+1)}a_{\ell m}.}
\]
Only the radial coefficient \(a_{\ell m}\) and toroidal coefficient \(c_{\ell m}\) remain free at this linear constraint stage. The toroidal freedom is not a solution of the nonlinear profile equation; it merely lies in the kernel of angular divergence.

For \(\ell=0\), no tangential gradient harmonic exists. The constraint reduces to
\[
(1+i\omega_{n,0})a_{00}=0.
\]
Since \(\omega_{n,0}=4\pi n/P\) is real, \(1+i\omega_{n,0}\neq0\), hence \(a_{00}=0\). Thus the radial monopole is excluded.

## 3. Reality pairing

For real-valued \(F\), conjugate modes pair as
\[
(\ell,m,n,\omega)\longleftrightarrow
(\ell,-m,-n,-\omega),
\]
with the usual scalar-harmonic convention
\(Y_{\ell,-m}=(-1)^m\overline{Y_{\ell m}}\).
The coefficient conjugacy must include the same phase convention used by the vector-harmonic basis. A Galerkin implementation should impose this pairing explicitly rather than treating positive and negative frequencies as independent real degrees of freedom.

## 4. Consequence for candidate searches

For each \((\ell,m,n)\), a constrained Galerkin basis can:
1. discard the \(\ell=0\) radial mode;
2. retain one radial/poloidal degree of freedom and eliminate \(b_{\ell m}\) using the boxed formula;
3. retain the toroidal coefficient separately;
4. pair conjugate modes to enforce reality;
5. assemble the nonlinear residual only after these linear constraints are imposed.

This removes a redundant coefficient and prevents a divergence defect from being hidden in the nonlinear residual norm. It does not reduce the nonlinear equation to a scalar problem and gives no existence or blow-up conclusion.

## 5. Dependency and limitations

The calculation is exact once the leading-tail divergence relation and twisted DSS mode law hold. Those antecedent tail limits remain separate PDE obligations: the needed differentiated remainder, pressure-gradient decay, and solenoidal trace convergence cannot be inferred from this harmonic calculation. Candidate residuals still require a complete interval/Newton-Kantorovich argument, nonlinear stability, pressure compatibility, and finite-energy transfer.
