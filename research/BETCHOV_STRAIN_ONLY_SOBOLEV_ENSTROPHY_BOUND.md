# Betchov identity: sharper strain-only Sobolev enstrophy bound

**Date:** 2026-12-05  
**Status:** conditional analytic profile inequality; sharp algebraic constants.  
**Scope:** improves the direct cubic-gradient constraint by using a spatial cancellation and the exact symmetric-gradient derivative norm. It is not a blow-up construction.

## 1. Betchov identity under decay or periodic boundary conditions

Let \(A=\nabla W=S+K\), where \(S=S^{\mathsf T}\), \(K=-K^{\mathsf T}\), and \(\operatorname{tr}S=0\). For a divergence-free field with sufficient decay (or on a periodic domain), integration by parts gives
\[
\int_{\mathbb R^3}\operatorname{tr}(A^3)\,dx=0.
\]
For clarity, in indices the integrand is
\[
I=\int \partial_jW_i\,\partial_kW_j\,\partial_iW_k\,dx.
\]
Integrating by parts in \(j\) and using \(\partial_jW_j=0\) gives
\[
I=-\int W_i\,\partial_kW_j\,\partial_{ij}W_k\,dx=-J.
\]
A second integration by parts in \(i\) gives \(2J=-T\), where
\[
T=\int W_i\,\partial_{ik}W_j\,\partial_jW_k\,dx.
\]
Integrating \(T\) by parts in \(i\) gives \(T=-J\). Hence \(J=0\), and therefore \(I=0\).

The algebraic decomposition satisfies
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
Thus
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
