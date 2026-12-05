# Weak-profile enstrophy identity by local energy equality

## Result

Assume a divergence-free weak similarity profile on a finite period
\(I=[0,P]\) satisfies
\[
W\in L^\infty(I;L^6(\mathbb R^3)),\qquad
\nabla W\in L^\infty(I;L^2),\qquad
\nabla^2W\in L^2(I\times\mathbb R^3),
\]
and the profile equation in distributions:
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla P=\nu\Delta W,\qquad
\nabla\cdot W=0.
\]
Assume the period condition is ordinary periodicity or a fixed-isometry
recurrence \(W(P,y)=QW(0,Q^Ty)\), \(Q\in O(3)\), in the distributional
sense.

Then \(\omega=\nabla\times W\) belongs to
\[
L^\infty(I;L^2)\cap L^2(I;H^1),
\]
and the period-averaged enstrophy identity is valid:
\[
\boxed{
\overline{\int\omega\cdot S_W\omega}
=\nu\,\overline{\|\nabla\omega\|_2^2}
+\frac14\,\overline{\|\omega\|_2^2}.
}
\]
Here \(S_W=(\nabla W+\nabla W^T)/2\), and the overline denotes averaging
over \(I\). No pointwise spatial decay and no \(W\in L^2\) assumption
are required.

## Functional estimates

The assumptions imply \(\omega\in L^\infty_sL^2_y\) and
\(\nabla\omega\in L^2_{s,y}\). Sobolev gives
\(\omega\in L^2_sL^6_y\). Interpolation then gives
\[
\omega\in L^2_sL^3_y,\qquad
\omega\in L^2_sL^{12/5}_y,\qquad
\omega\in L^2_sL^4_y.
\]
The required nonlinear products are integrable:

- \(W\omega\in L^2_sL^2_y\), since \(W\in L^\infty L^6\) and
  \(\omega\in L^2L^3\).
- \(W\,\omega\,\nabla\omega\in L^1_{s,y}\), since the spatial Hölder
  exponents \(6,3,2\) sum reciprocally to one.
- \(\nabla W\,\omega^2\in L^1_{s,y}\), since
  \(\nabla W\in L^\infty L^2\) and \(\omega\in L^2L^4\).
- \(W\,|\omega|^2\in L^1_{s,y}\), since \(W\in L^\infty L^6\) and
  \(\omega\in L^2L^{12/5}\).

Thus enstrophy, dissipation, stretching and the transport pairing are
well-defined over one period.

## Local time regularity and endpoint cancellation

Taking curl of the weak profile equation gives, distributionally,
\[
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega-(\omega\cdot\nabla)W
 =\nu\Delta\omega.
\]
On every bounded spatial set, the right-hand terms place
\(\partial_s\omega\) in \(L^2_sH^{-1}_{\rm loc}\):

- \(\Delta\omega\in L^2_sH^{-1}\);
- \((W\cdot\nabla)\omega=\nabla\cdot(W\otimes\omega)\) is in
  \(L^2_sH^{-1}\), because \(W\omega\in L^2_sL^2\);
- \((\omega\cdot\nabla)W\in L^2_sH^{-1}\), using
  \(\|\omega\|_6\|\nabla W\|_2\|\phi\|_3\) and
  \(H^1\hookrightarrow L^3\);
- the drift \(y\cdot\nabla\omega\) is locally in \(L^2_sH^{-1}\).

For a fixed compact cutoff \(\chi_R\), therefore,
\(\omega\chi_R\in L^2_sH^1\) and
\(\partial_s(\omega\chi_R)\in L^2_sH^{-1}\). The
Lions–Magenes lemma gives a continuous \(L^2\) representative and
\[
\int_0^P\langle\partial_s\omega,\omega\chi_R^2\rangle\,ds
=\frac12\left(\|\omega(P)\chi_R\|_2^2
-\|\omega(0)\chi_R\|_2^2\right)=0.
\]
For \(Q\in O(3)\), curl has the axial-vector transformation
\(\omega(P,y)=\det(Q)Q\omega(0,Q^Ty)\). The determinant sign disappears
after squaring, and radial \(\chi_R\) is invariant under \(Q\). The
ordinary periodic case is \(Q=I\).

## Cutoff identity

Choose radial \(\chi_R(y)=\chi(|y|/R)\), with \(\chi=1\) on \(B_1\)
and support in \(B_2\). Testing the vorticity equation with
\(\omega\chi_R^2\), justified by space-time approximation, yields
\[
T_R=\nu D_R+\frac14G_R-\frac14B_R-\frac12C_R+E_R,
\]
where
\[
\begin{aligned}
G_R&=\int_0^P\!\int|\omega|^2\chi_R^2,&
D_R&=\int_0^P\!\int|\nabla\omega|^2\chi_R^2,\\
T_R&=\int_0^P\!\int(\omega\cdot S_W\omega)\chi_R^2,&
B_R&=\int_0^P\!\int|\omega|^2y\cdot\nabla(\chi_R^2),\\
C_R&=\int_0^P\!\int|\omega|^2W\cdot\nabla(\chi_R^2),&
E_R&=2\nu\int_0^P\!\int
\chi_R\nabla\omega:(\omega\otimes\nabla\chi_R).
\end{aligned}
\]

The cutoff errors vanish with only the weak norms:

1. Since \(|y\cdot\nabla(\chi_R^2)|\le C\),
   \[
   |B_R|\le C\int_0^P\!\int_{|y|\ge R}|\omega|^2\longrightarrow0
   \]
   by \(\omega\in L^2_{s,y}\).
2. Since \(|\nabla(\chi_R^2)|\le C/R\),
   \[
   |C_R|\le\frac CR\int_0^P\!\int|W||\omega|^2=O(R^{-1}).
   \]
3. By Cauchy–Schwarz,
   \[
   |E_R|\le\frac{C\nu}{R}
   \|\nabla\omega\|_{L^2_{s,y}}\|\omega\|_{L^2_{s,y}}
   =O(\nu R^{-1}).
   \]

The integrability established above gives dominated convergence for
\(G_R,D_R,T_R\). Letting \(R\to\infty\) proves the stated identity.

## Sign convention and limitations

With \(N(W)=\int(W\cdot\nabla)W\cdot(-\Delta W)\), the divergence-free
velocity/vorticity identity is \(N=-T\), not \(N=T\). Under the stated
weak Sobolev bounds, \(N\) is integrable by
\(W\in L^\infty L^6\), \(\nabla W\in L^2L^3\), and
\(\Delta W\in L^2L^2\); the identity extends by density. The period
average is therefore
\[
\overline{N}
=-\nu\,\overline{\|\Delta W\|_2^2}
-\frac14\,\overline{\|\nabla W\|_2^2}.
\]

This result extends the enstrophy identity to the weak profile class
under the stated periodic trace condition. It does not establish the
existence of the weak profile, validate the numerical certificate, or
prove finite-time blow-up. The Lions–Magenes trace step and all product
bounds must be included if this argument is formalized in Lean.
