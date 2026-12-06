# The stated DSS profile decay yields uniform-in-phase gradient-tail tightness

**Date:** 2026-12-06

**Classification:** conditional consequence of the profile equation and the decay hypotheses in Alpöge–Buckmaster Theorem 1.1 / Remark 1.2. This does not construct the profile or independently prove blow-up.

## 1. Inputs from the profile theorem

The backward-similarity profile equation is
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W,\qquad
\operatorname{div}W=0.
\tag{1}
\]
The profile is relative-periodic:
\[
W(s+P,y)=O\,W(s,O^{-1}y),\qquad O\in O(3).
\tag{2}
\]
Theorem 1.1 assumes uniform bounds
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2}.
\tag{3}
\]
Remark 1.2 derives, from the first bound and the profile equation using interior Navier–Stokes estimates,
\[
|\nabla^2 W(s,y)|\le C_2(1+|y|)^{-3}.
\tag{4}
\]
The constants are uniform in similarity time. No third spatial derivative is assumed.

## 2. Pressure-free vorticity equation and its time modulus

Let \(\omega=\nabla\times W\) and \(F=(W\cdot\nabla)W\). Taking curl of (1) removes pressure. The identity
\[
\nabla\times((y\cdot\nabla)W)=\omega+(y\cdot\nabla)\omega
\]
gives
\[
\boxed{
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
+\nabla\times F=\nu\Delta\omega.
}
\tag{5}
\]
The decay (3)–(4) gives uniform finite bounds
\[
M_\omega=\sup_s\|\omega(s)\|_2,\quad
B_\omega=\sup_s\|\omega(s)\|_{H^1},\quad
Y_\omega=\sup_s\||y|\,|\nabla\omega(s)|\|_2.
\]
In \(H^{-1}=(H^1)^*\),
\[
\|\Delta\omega\|_{H^{-1}}\le\|\nabla\omega\|_2,\quad
\|\nabla\times F\|_{H^{-1}}\le\|F\|_2,\quad
\|\omega\|_{H^{-1}}\le\|\omega\|_2.
\]
The curl multiplier has norm at most one from \(L^2\) to \(H^{-1}\), since \(|\xi\times v|\le|\xi||v|\). Also
\[
\|F\|_2\le\|W\|_\infty\|\nabla W\|_2.
\]
Consequently,
\[
\boxed{
\sup_s\|\partial_s\omega(s)\|_{H^{-1}}
\le D_{\omega,-1}:=
\nu\sup_s\|\nabla\omega(s)\|_2+
M_\omega+\frac12Y_\omega+
\sup_s\|W(s)\|_\infty\,\sup_s\|\nabla W(s)\|_2.
}
\tag{6}
\]

The pointwise tensor inequalities
\[
|\nabla\times W|\le\sqrt2\,|\nabla W|,
\qquad
|\nabla(\nabla\times W)|\le\sqrt2\,|\nabla^2W|
\]
give the explicit sufficient bounds
\[
M_\omega\le\sqrt2 M,\quad
B_\omega\le\sqrt{2(M^2+H_2^2)},\quad
Y_\omega\le\sqrt2Y,
\]
where
\[
M=\sup_s\|\nabla W(s)\|_2,\quad
H_2=\sup_s\|\nabla^2W(s)\|_2,\quad
Y=\sup_s\||y|\,|\nabla^2W(s)|\|_2.
\]
Thus one may take
\[
D_{\omega,-1}\le
\nu\sqrt2H_2+\sqrt2M+\frac{Y}{\sqrt2}+W_\infty M,
\quad W_\infty=\sup_s\|W(s)\|_\infty.
\tag{7}
\]

For the inhomogeneous Sobolev scale, Fourier Cauchy–Schwarz gives
\[
\|h\|_2^2\le\|h\|_{H^{-1}}\|h\|_{H^1}.
\]
Using (6) and the uniform \(H^1\) bound,
\[
\boxed{
\|\omega(s)-\omega(t)\|_2
\le L_\omega |s-t|^{1/2},\qquad
L_\omega=\sqrt{2B_\omega D_{\omega,-1}}.
}
\tag{8}
\]
This uses only second spatial derivatives and the weighted moment \(Y_\omega\), not third derivatives or a pressure normalization.

## 3. Apply the periodic tail lemma to vorticity

Under (2), vorticity transforms as a pseudovector:
\[
\omega(s+P,y)=\det(O)\,O\,\omega(s,O^{-1}y).
\]
This is a unitary action on \(L^2\). The radial exterior projection \(Q_R f=\mathbf1_{\{|y|>R\}}f\) is a contraction commuting with this action. Define
\[
A_R^\omega=\sup_{s\in[0,P]}\int_{|y|>R}|\omega(s,y)|^2\,dy,
\quad
E_R^\omega=\int_0^P\int_{|y|>R}|\omega(s,y)|^2\,dy\,ds.
\]
The twisted-periodic tail lemma with \(\alpha=1/2\) gives
\[
\boxed{
E_R^\omega\ge A_R^\omega
\min\left\{\frac P2,
\left(\frac{A_R^\omega}{4M_\omega L_\omega}\right)^2\right\}.
}
\tag{9}
\]
On the small branch \(A_R^\omega\le4M_\omega L_\omega\sqrt{P/2}\),
\[
A_R^\omega\le(16M_\omega^2L_\omega^2E_R^\omega)^{1/3};
\]
on the saturated branch, \(A_R^\omega\le2E_R^\omega/P\).
Since \(M_\omega<\infty\), \(E_R^\omega\to0\) by dominated convergence. Therefore
\[
\sup_{s\in[0,P]}\int_{|y|>R}|\omega(s,y)|^2\,dy\longrightarrow0.
\tag{10}
\]

## 4. Transfer vorticity-tail tightness to the full gradient

For divergence-free \(W\), the pointwise identity
\[
|\nabla W|^2=|\omega|^2+\partial_iW_j\,\partial_jW_i
\tag{11}
\]
holds. Choose a smooth radial cutoff \(\chi_R\) with \(\chi_R=0\) on \(|y|\le R\), \(\chi_R=1\) on \(|y|\ge2R\), and \(|\nabla\chi_R|\le C/R\). Integration by parts, using \(\operatorname{div}W=0\), gives
\[
\int\chi_R^2|\nabla W|^2
=\int\chi_R^2|\omega|^2
-2\int\chi_R(\partial_i\chi_R)W_j\partial_jW_i.
\]
The integration by parts is justified by first inserting an outer cutoff and sending its radius (N) to infinity; (3) makes the boundary contribution (O(N^{-1})). Hence
\[
\int_{|y|\ge2R}|\nabla W|^2
\le\int_{|y|>R}|\omega|^2
+2\|W\nabla\chi_R\|_2\,\|\nabla W\|_2.
\tag{12}
\]
The velocity decay in (3) and the annular support of \(\nabla\chi_R\) imply
\[
\|W\nabla\chi_R\|_2\le C C_0 R^{-1/2}.
\]
Combining (10)–(12),
\[
\boxed{
\sup_{s\in[0,P]}\int_{|y|\ge2R}|\nabla W(s,y)|^2\,dy
\le A_R^\omega+C C_0 M R^{-1/2}\longrightarrow0.
}
\tag{13}
\]
Thus the stated profile decay yields uniform-in-phase tightness of the *full gradient* tail, without estimating the pressure or directly projecting the non-\(L^2\) similarity drift.

## 5. Explicit norm constants from the pointwise decay

The radial integrals are
\[
\int_{\mathbb R^3}(1+|y|)^{-4}\,dy=\frac{4\pi}{3},\quad
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy=\frac{2\pi}{15},
\]
\[
\int_{\mathbb R^3}|y|^2(1+|y|)^{-6}\,dy=\frac{4\pi}{5}.
\]
Therefore
\[
M\le C_1\sqrt{\frac{4\pi}{3}},\quad
H_2\le C_2\sqrt{\frac{2\pi}{15}},\quad
Y\le C_2\sqrt{\frac{4\pi}{5}},\quad W_\infty\le C_0.
\tag{14}
\]
Equations (7)–(8) then give finite explicit \(M_\omega,B_\omega,D_{\omega,-1},L_\omega\) in terms of \(C_0,C_1,C_2,\nu\).

## 6. Direct pointwise tail bound when (3) is available

If the pointwise gradient decay in (3) is part of the accepted profile hypothesis (or has already been established from Remark 1.2), the full gradient tail has the simpler uniform bound
\[
\sup_s\int_{|y|>R}|\nabla W(s,y)|^2\,dy
\le4\pi C_1^2\left(\frac1{1+R}-\frac1{(1+R)^2}+\frac1{3(1+R)^3}\right)
=O(R^{-1}).
\]
In that setting, no time-modulus or vorticity argument is needed merely to prove gradient-tail tightness; this direct estimate is stronger than the (O(R^{-1/2})) cutoff-error route in (13). The vorticity argument above is an alternative proof mechanism when a pointwise gradient-tail bound is not available but the stated (H^1), weighted-moment, and period structure are.

## 7. Scope and remaining checks

**Derived conditionally from the profile hypotheses:** a pressure-free \(H^{-1}\) bound for the vorticity time derivative, \(1/2\)-Hölder continuity of vorticity in \(L^2\), uniform-in-phase vorticity-tail tightness, and—via the localized div-curl identity—uniform-in-phase tightness of the full gradient tail.

**Still to check in the full proof:** the exact use of Remark 1.2 with constants uniform for the candidate profile; the cutoff identity's admissible approximation on the profile's decay class; and compatibility with every cutoff/vector-potential error in the profile-to-data argument.

**Not proved here:** existence of the profile, validity of the missing Appendix B numerical certificate, or the profile-to-physical-solution theorem. This is a supporting analytic bridge, not a new blow-up construction.

**Primary source:** paper/finite-time-blow-up-navier-stokes.pdf, Theorem 1.1, equations (1.2)–(1.3), and Remark 1.2.
