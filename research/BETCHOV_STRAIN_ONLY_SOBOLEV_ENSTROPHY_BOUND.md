# Betchov identity: sharper strain-only Sobolev enstrophy bound

**Date:** 2026-12-05  
**Status:** conditional analytic profile inequality; sharp algebraic constants.  
**Scope:** improves the direct cubic-gradient constraint by using a spatial cancellation and the exact symmetric-gradient derivative norm. It is not a blow-up construction.

## 1. Betchov divergence identity under decay or periodic boundary conditions

Let \(A_{ij}=\partial_jW_i\). Define the flux
\[
F_j=W_iA_{jk}A_{ki}-\frac12W_j\operatorname{tr}(A^2).
\]
The product rule gives
\[
\begin{aligned}
\partial_j(W_iA_{jk}A_{ki})
={}&A_{ij}A_{jk}A_{ki}
+W_i(\partial_jA_{jk})A_{ki}
+W_iA_{jk}\partial_jA_{ki}\\
={}&\operatorname{tr}(A^3)
+\frac12W_i\partial_i\operatorname{tr}(A^2).
\end{aligned}
\]
Here \(\partial_jA_{jk}=\partial_k(\nabla\cdot W)=0\), and
\(A_{jk}\partial_jA_{ki}=\tfrac12\partial_i\operatorname{tr}(A^2)\).
Also
\[
\partial_j\left(\frac12W_j\operatorname{tr}(A^2)\right)
=\frac12W_j\partial_j\operatorname{tr}(A^2)
\]
because \(\nabla\cdot W=0\). Therefore
\[
\boxed{\partial_jF_j=\operatorname{tr}(A^3).}
\]
For compactly supported \(W\), integration immediately gives
\(\int_{\mathbb R^3}\operatorname{tr}(A^3)\,dx=0\). More generally, if
\[
|W(x)|=O(|x|^{-1}),\qquad
|\nabla W(x)|=O(|x|^{-2}),
\]
then \(F(x)=O(|x|^{-5})\), so the flux through \(\partial B_R\) is
\(O(R^{-3})\) and vanishes as \(R\to\infty\). The same identity holds on a
periodic domain because the integral of a periodic divergence is zero.

Write \(A=S+K\), where \(S=S^{\mathsf T}\), \(K=-K^{mathsf T}\), and
\(\operatorname{tr}S=0\). The algebraic decomposition is
\[
\operatorname{tr}(A^3)
=\operatorname{tr}(S^3)+3\operatorname{tr}(SK^2),
\qquad
K^2=\frac14(\Omega\otimes\Omega-|\Omega|^2I).
\]
Since \(\operatorname{tr}S=0\),
\[
\operatorname{tr}(SK^2)=\frac14\Omega\cdot S\Omega.
\]
Integrating the flux identity consequently yields
\[
\boxed{
\int \Omega\cdot S\Omega\,dx
=-\frac43\int\operatorname{tr}(S^3)\,dx.
}
\tag{1}
\]
This is an integral identity, not a pointwise identity.

## 2. Sharp trace-free strain cubic inequality

For every trace-free symmetric \(3\times3\) matrix,
\[
-\operatorname{tr}(S^3)\le\frac1{\sqrt6}|S|_F^3.
\]
To see sharpness, optimize the cubic polynomial over eigenvalues with zero sum and fixed sum of squares. At an extremum two eigenvalues coincide; the maximizing configuration is proportional to \((1,1,-2)\). For \(S=\operatorname{diag}(1,1,-2)\),
\[
-\operatorname{tr}(S^3)=6,\qquad |S|_F^3=6\sqrt6,
\]
so the constant \(1/\sqrt6\) is attained.

Combining this pointwise inequality with (1) yields
\[
\int \Omega\cdot S\Omega\,dx
\le\frac4{3\sqrt6}\int |S|_F^3\,dx.
\tag{2}
\]

## 3. Exact derivative norm of the symmetric gradient

For divergence-free \(W\),
\[
\|\nabla S\|_2^2
=\frac12\|\nabla^2W\|_2^2
+\frac12\sum_{ijk}\int
\partial_{kj}W_i\,\partial_{ki}W_j\,dx.
\]
The cross term vanishes:
\[
\sum_{ijk}\int\partial_{kj}W_i\,\partial_{ki}W_j
=-\sum_{ij}\int\partial_jW_i\,\partial_i\Delta W_j
=\sum_{ij}\int\partial_{ij}W_i\,\Delta W_j=0.
\]
Also \(\|\nabla^2W\|_2=\|\Delta W\|_2\), by integration by parts or Plancherel. Therefore
\[
\boxed{\|\nabla S\|_2=\frac1{\sqrt2}\|\Delta W\|_2.}
\tag{3}
\]
The orthogonal decomposition gives \(\|S\|_2\le\|\nabla W\|_2\). Kato's inequality and the sharp whole-space Sobolev inequality consequently imply
\[
\|S\|_6\le C_S\|\nabla S\|_2
=\frac{C_S}{\sqrt2}\|\Delta W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Interpolating \(L^2\) and \(L^6\),
\[
\int |S|^3\,dx
\le \|S\|_2^{3/2}\|S\|_6^{3/2}.
\]

## 4. Improved similarity-profile constraint

Assume the smooth, decaying, similarity-periodic profile hypotheses that justify
\[
\overline{\int\Omega\cdot S\Omega}
=\nu A+\frac14B,\qquad
A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}.
\]
Set
\[
X_*=\max_s\|\nabla W(s)\|_2,\qquad
Y_*=\max_s\|\Delta W(s)\|_2.
\]
Applying (2), (3), Sobolev, and interpolation at each similarity time gives
\[
\nu A+\frac14B
\le \frac4{3\sqrt6}\,
X_*^{3/2}\left(\frac{C_SY_*}{\sqrt2}\right)^{3/2}.
\]
The constants simplify to
\[
\boxed{
\nu A+\frac14B
\le \frac{4}{9\,6^{1/4}\pi}(X_*Y_*)^{3/2},
}
\tag{4}
\]
and hence
\[
\boxed{
(X_*Y_*)^3
\ge \frac{81\sqrt6\,\pi^2}{16}
\left(\nu A+\frac14B\right)^2.
}
\tag{5}
\]

## 5. Comparison with the direct joint-gradient bound

The preceding direct pointwise argument gave the coefficient
\(8\sqrt2/(3^{11/4}\pi)\) in front of \((X_*Y_*)^{3/2}\).
The Betchov/strain-only coefficient in (4) is smaller by
\[
\frac{\sqrt3}{2^{7/4}},
\]
and the lower-bound constant in (5) is larger by
\[
\frac{8\sqrt2}{3}.
\]
This is a stronger necessary constraint on the same profile class. The gain comes from two distinct facts: spatial cancellation of \(\int\operatorname{tr}(A^3)\), and the exact factor \(1/\sqrt2\) in the \(L^2\) derivative norm of the symmetric gradient.

## 6. Limitations

- The Betchov identity requires sufficient decay to remove boundary terms, or periodic spatial boundary conditions.
- The result is conditional on the profile's averaged enstrophy identity and regularity assumptions.
- The displayed Sobolev constant is for \(\mathbb R^3\); the torus requires its periodic Sobolev constant.
- The inequality is necessary, not sufficient, and does not establish existence or stability of a singular profile.
- The pointwise matrix extremizer and the global Sobolev equality conditions need not be simultaneously attainable by a profile.

## 7. Reproducibility

Run:
\`\`\`sh
python3 -B research/check_betchov_strain_only_sobolev_enstrophy_bound.py
\`\`\`
The companion checker verifies the matrix identities, exact constants, and Fourier-symbol derivative identity with rational arithmetic. It does not replace the analytic integration-by-parts proof.
