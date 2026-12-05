# Betchov strain-cubic inequality: exact constant and equality audit

**Date:** 2026-12-05
**Status:** analytical derivation plus exact-rational algebra regressions.
**Scope:** verifies the explicit constant used by the residual-aware enstrophy barrier on \(\mathbb R^3\). This is a necessary estimate, not a DSS-profile existence theorem or a blow-up proof.

## 1. The estimate

Let \(u:\mathbb R^3\to\mathbb R^3\) be smooth, divergence-free, and sufficiently decaying for the integrations by parts below. Set
\[
A_{ij}=\partial_j u_i,\qquad
S=\frac{A+A^{\mathsf T}}2,\qquad
K=\frac{A-A^{\mathsf T}}2,\qquad
\omega=\nabla\times u.
\]
Then \(\operatorname{tr}S=0\). Define the cubic enstrophy-production functional
\[
N(u)=\int_{\mathbb R^3}\omega\cdot S\omega\,dx.
\]

The explicit whole-space estimate used in the current residual barrier is
\[
\boxed{
|N(u)|\leq C_{\rm BGN}
\|\nabla u\|_2^{3/2}\|\Delta u\|_2^{3/2},
\qquad
C_{\rm BGN}=\frac{2}{3^{9/4}\pi}.
}
\tag{1}
\]
The derivation below verifies this constant and clarifies which component inequalities are sharp.

## 2. Betchov divergence identity

For \(A_{ij}=\partial_j u_i\), define
\[
F_j=u_iA_{jk}A_{ki}-\frac12u_j\operatorname{tr}(A^2).
\]
Expanding and summing repeated indices,
\[
\begin{aligned}
\partial_j(u_iA_{jk}A_{ki})
={}&A_{ij}A_{jk}A_{ki}
+u_i(\partial_jA_{jk})A_{ki}
+u_iA_{jk}\partial_jA_{ki}.
\end{aligned}
\]
The first term is \(\operatorname{tr}(A^3)\). Incompressibility gives
\[
\partial_jA_{jk}=\partial_k(\nabla\cdot u)=0.
\]
Commutation of mixed derivatives gives
\[
A_{jk}\partial_jA_{ki}
=A_{jk}\partial_iA_{kj}
=\frac12\partial_i\operatorname{tr}(A^2).
\]
Also
\[
\frac12\partial_j\bigl(u_j\operatorname{tr}(A^2)\bigr)
=\frac12u_j\partial_j\operatorname{tr}(A^2).
\]
The transport terms cancel, so
\[
\boxed{\partial_jF_j=\operatorname{tr}(A^3).}
\tag{2}
\]
For compactly supported \(u\), integration is immediate. More generally, if
\[
|u(x)|=O(|x|^{-1}),\qquad
|\nabla u(x)|=O(|x|^{-2}),
\]
then \(F=O(|x|^{-5})\), and the flux through \(\partial B_R\) is \(O(R^{-3})\). Thus
\[
\boxed{\int_{\mathbb R^3}\operatorname{tr}(A^3)\,dx=0.}
\tag{3}
\]

## 3. Strain-vorticity algebra

With the stated convention for \(A\), \(K=\frac12[\omega]_\times\), where
\([\omega]_\times v=\omega\times v\). Hence
\[
K^2=\frac14(\omega\otimes\omega-|\omega|^2I).
\]
Cyclicity of trace and symmetry/skew-symmetry imply
\[
\operatorname{tr}(A^3)
=\operatorname{tr}(S^3)+3\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)+\frac34\,\omega\cdot S\omega.
\]
Combining this identity with (3),
\[
\boxed{
N(u)=-\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dx.
}
\tag{4}
\]
This fixes the sign and the factor \(4/3\); the absolute-value estimate below is independent of the sign convention for the vorticity vector.

## 4. Sharp pointwise cubic-strain inequality

For every real symmetric trace-free \(3\times3\) matrix \(S\),
\[
\boxed{
|\operatorname{tr}(S^3)|
\leq\frac1{\sqrt6}|S|_F^3,
\qquad |S|_F^2=\operatorname{tr}(S^2).
}
\tag{5}
\]
To see this, diagonalize \(S\), with eigenvalues \(\lambda_1+\lambda_2+\lambda_3=0\), and normalize \(\sum_i\lambda_i^2=1\). At an extremum of \(\sum_i\lambda_i^3\) under these two constraints, the Lagrange-multiplier equation
\[
3\lambda_i^2=\alpha+2\beta\lambda_i
\]
shows that there are at most two distinct eigenvalues. The nonzero extremizers therefore have eigenvalues proportional to \((2,-1,-1)\) or \((-2,1,1)\), giving
\[
\max\left|\sum_i\lambda_i^3\right|=\frac1{\sqrt6}.
\]
These eigenvalue patterns also show that the factor \(1/\sqrt6\) in (5) is sharp pointwise.

Equations (4) and (5) imply
\[
|N(u)|\leq\frac4{3\sqrt6}\int_{\mathbb R^3}|S|_F^3\,dx.
\tag{6}
\]

## 5. Whole-space Sobolev interpolation

The sharp scalar Sobolev constant in three dimensions is
\[
\|g\|_6\leq C_{\rm Sob}\|\nabla g\|_2,
\qquad
C_{\rm Sob}=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\tag{7}
\]
Apply interpolation between \(L^2\) and \(L^6\) to \(g=|S|_F\), and use the Kato inequality \(|\nabla |S|_F|\leq|\nabla S|_F\):
\[
\begin{aligned}
\|S\|_3^3
&\leq \|S\|_2^{3/2}\|S\|_6^{3/2}\\
&\leq C_{\rm Sob}^{3/2}
\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\end{aligned}
\tag{8}
\]

For divergence-free \(u\), Plancherel gives the exact tensor identities
\[
\boxed{
\|S\|_2^2=\frac12\|\nabla u\|_2^2,\qquad
\|\nabla S\|_2^2=\frac12\|\Delta u\|_2^2.
}
\tag{9}
\]
Indeed, at each Fourier frequency \(\xi\), \(\xi\cdot\widehat u(\xi)=0\) and
\[
\widehat S(\xi)=\frac{i}{2}
\bigl(\xi\otimes\widehat u+\widehat u\otimes\xi\bigr),
\qquad
|\widehat S(\xi)|_F^2
=\frac12|\xi|^2|\widehat u(\xi)|^2.
\]
Multiplication by \(|\xi|^2\) proves the second identity in (9).

Combining (6), (8), and (9),
\[
\begin{aligned}
|N(u)|
&\leq \frac4{3\sqrt6}C_{\rm Sob}^{3/2}
\left(\frac12\right)^{3/2}
\|\nabla u\|_2^{3/2}\|\Delta u\|_2^{3/2}\\
&=\frac{2}{3^{9/4}\pi}
\|\nabla u\|_2^{3/2}\|\Delta u\|_2^{3/2},
\end{aligned}
\]
which proves (1).

## 6. Sharpness audit: what is and is not sharp

- The Betchov identity (2)–(4) is exact under the stated decay/integration hypotheses.
- The algebraic strain factor \(1/\sqrt6\) is sharp, with the eigenvalue patterns stated above.
- The scalar Sobolev constant in (7) is sharp.
- The interpolation step from \(L^2\) and \(L^6\) to \(L^3\) is not attained by a nonzero smooth decaying field: equality in Hölder would require \(|S|_F\) to be constant on its nonzero support. Consequently, the composite \(C_{\rm BGN}\) in (1) is a valid explicit constant, but this derivation does **not** establish that it is the optimal Betchov/Gagliardo–Nirenberg constant.

A direct sharp Gagliardo–Nirenberg estimate
\[
\|S\|_3^3\leq C_{\rm GN}
\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}
\]
could replace \(C_{\rm Sob}^{3/2}\) in (8) if its constant and matrix-valued applicability were independently justified. Any improvement must preserve the divergence-free strain structure and must not be inferred from a numerical optimizer alone.

The Betchov divergence identity also holds on a periodic torus because the integral of a periodic divergence is zero. However, the whole-space homogeneous Sobolev constant (7) must not be transplanted unchanged to a torus; a domain-specific mean-zero Sobolev/Gagliardo–Nirenberg constant is required.

## 7. Consequence for the residual-aware barrier

Let \(X=\|\nabla W(s_*)\|_2>0\), \(Y=\|\Delta W(s_*)\|_2\), and
\[
D=\nu Y^2+\frac14X^2,\qquad t=\frac{2\sqrt\nu\,Y}{X}.
\]
Using (1),
\[
\frac{C_{\rm BGN}X^{3/2}Y^{3/2}}D
=\frac{C_{\rm BGN}\sqrt2}{\nu^{3/4}}X
\frac{t^{3/2}}{1+t^2}.
\]
The scalar factor has its unique maximum at \(t=\sqrt3\), where it equals \(3^{3/4}/4\). Thus
\[
\frac{C_{\rm BGN}X^{3/2}Y^{3/2}}D
\leq\frac{X}{3\sqrt6\,\pi\,\nu^{3/4}}
=\frac{X}{B_0},
\qquad
\boxed{B_0=3\sqrt6\,\pi\,\nu^{3/4}.}
\tag{10}
\]
This independently confirms the constant used in the residual-aware barrier audit. It does not alter the prerequisite \(X>\epsilon/\sqrt\nu\), the true-continuous-maximum requirement, or any profile residual hypothesis in that audit.

## 8. Reproducibility and limitations

Run the command:

    python3 -B research/check_betchov_strain_gn_constant.py

The exact-rational regression checks the finite-dimensional strain decomposition, the sharp algebraic cubic inequality (including equality examples), and the two divergence-free Fourier-symbol norm identities. It does not prove the Sobolev inequality, the Betchov integration identity, decay of a candidate profile, or existence of a Navier–Stokes solution; those are supplied by the analytical arguments and hypotheses above.

**Research classification:** a verified necessary estimate under explicit smoothness/decay assumptions. It is not a construction of a nonzero discretely self-similar profile, not a certificate for the Alpöge–Buckmaster profile, and not a blow-up theorem.
