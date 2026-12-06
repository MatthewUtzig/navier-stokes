# The stated DSS profile decay yields a Hölder tail modulus in similarity time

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

## 2. Pressure-free \(H^{-1}\) estimate

Let \(\mathbb P\) be the whole-space Leray projection onto divergence-free vector fields and set \(F=(W\cdot\nabla)W\). Apply \(\mathbb P\) to (1). Since \(W\), \(y\cdot\nabla W\), and \(\Delta W\) are divergence-free distributions, and \(\mathbb P\nabla q=0\),
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +\mathbb P F=\nu\Delta W.
\tag{5}
\]
This is understood distributionally; the decay in (3) makes the fields tempered, while \(F\in L^2\) by \(W\in L^\infty\) and \(\nabla W\in L^2\).

Set
\[
G=\nabla W,\quad
M=\sup_s\|G(s)\|_2,\quad
B=\sup_s\|G(s)\|_{H^1},\quad
H_2=\sup_s\|\nabla^2W(s)\|_2,
\]
\[
Y=\sup_s\||y|\,|\nabla^2W(s)|\|_2,\qquad
W_\infty=\sup_s\|W(s)\|_\infty.
\]
Differentiating (5) and using
\[
\nabla[(y\cdot\nabla)W]=G+(y\cdot\nabla)G
\]
gives
\[
\partial_sG
=\nu\nabla\Delta W-\nabla\mathbb P F
-G-\frac12(y\cdot\nabla)G.
\tag{6}
\]
In the inhomogeneous Sobolev duality \(H^{-1}=(H^1)^*\),
\[
\|\nabla\Delta W\|_{H^{-1}}\le\|\Delta W\|_2,\quad
\|\nabla\mathbb P F\|_{H^{-1}}\le\|\mathbb P F\|_2\le\|F\|_2,
\]
\[
\|G\|_{H^{-1}}\le\|G\|_2,\qquad
\|(y\cdot\nabla)G\|_2\le Y.
\]
Also \(\|F\|_2\le W_\infty M\) and \(\|\Delta W\|_2\le\sqrt3\,H_2\). Therefore
\[
\boxed{
\sup_s\|\partial_sG(s)\|_{H^{-1}}
\le D_{-1}:=\nu\sqrt3\,H_2+M+\frac12Y+W_\infty M.
}
\tag{7}
\]
This avoids any pressure normalization or pressure-Hessian estimate: the Leray projection removes the pressure before the estimate.

## 3. Interpolation gives the required \(L^2\) Hölder modulus

For the inhomogeneous Sobolev scale, Fourier Cauchy–Schwarz gives
\[
\|h\|_2^2\le\|h\|_{H^{-1}}\|h\|_{H^1}.
\]
The \(H^{-1}\) derivative bound and the uniform \(H^1\) bound yield
\[
\begin{aligned}
\|G(s)-G(t)\|_2^2
&\le \|G(s)-G(t)\|_{H^{-1}}
       \|G(s)-G(t)\|_{H^1}\\
&\le D_{-1}|s-t|\,(2B).
\end{aligned}
\]
Thus
\[
\boxed{
\|G(s)-G(t)\|_2\le L|s-t|^{1/2},
\qquad L=\sqrt{2BD_{-1}}.
}
\tag{8}
\]
This is precisely the time modulus required by the twisted-periodic tail lemma. It uses only second spatial derivatives and the weighted moment \(Y\), not \(\nabla^3W\).

## 4. Explicit constants from the stated pointwise decay

The radial integrals are
\[
\int_{\mathbb R^3}(1+|y|)^{-4}\,dy=\frac{4\pi}{3},
\quad
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy=\frac{2\pi}{15},
\]
\[
\int_{\mathbb R^3}|y|^2(1+|y|)^{-6}\,dy=\frac{4\pi}{5}.
\]
Consequently, (3)–(4) give
\[
M\le C_1\sqrt{\frac{4\pi}{3}},\quad
H_2\le C_2\sqrt{\frac{2\pi}{15}},\quad
Y\le C_2\sqrt{\frac{4\pi}{5}},\quad
W_\infty\le C_0,
\]
\[
B\le\sqrt{M^2+H_2^2}.
\tag{9}
\]
Substitution in (7)–(8) gives a finite, explicit \(L\) in terms of \(C_0,C_1,C_2,\nu\). The constants need not be numerically sharp; their finiteness and uniformity are what matter.

## 5. Uniform-in-phase gradient-tail tightness

The induced action on \(G=\nabla W\),
\[
(U_OG)(y)=O\,G(O^{-1}y)\,O^T,
\]
is unitary on \(L^2(\mathbb R^3)\). The radial exterior projection \(Q_R G=\mathbf1_{\{|y|>R\}}G\) is a contraction commuting with \(U_O\). Define
\[
A_R=\sup_{s\in[0,P]}\int_{|y|>R}|\nabla W(s,y)|^2\,dy,
\quad
E_R=\int_0^P\int_{|y|>R}|\nabla W(s,y)|^2\,dy\,ds.
\]
Apply the twisted-periodic tail lemma with \(\alpha=1/2\), \(M\) from (9), and \(L\) from (8):
\[
\boxed{
E_R\ge A_R\min\left\{\frac P2,
\left(\frac{A_R}{4ML}\right)^2\right\}.
}
\tag{10}
\]
On the small branch \(A_R\le4ML\sqrt{P/2}\),
\[
A_R\le(16M^2L^2E_R)^{1/3}
=(32M^2BD_{-1}E_R)^{1/3};
\]
on the saturated branch,
\[
A_R\le 2E_R/P.
\]
Since \(M<\infty\), the period-integrated tail \(E_R\to0\) by dominated convergence. Therefore
\[
\boxed{
\sup_{s\in[0,P]}\int_{|y|>R}|\nabla W(s,y)|^2\,dy\to0.
}
\tag{11}
\]
This is uniform-in-phase tightness of the gradient tail under the stated profile hypotheses.

## 6. Scope and remaining checks

**Derived from the profile hypotheses:** uniform \(H^1\) control of \(G\), a pressure-free \(H^{-1}\) bound on \(\partial_sG\), \(1/2\)-Hölder continuity of \(G\) in \(L^2\), and uniform-in-phase gradient-tail tightness.

**Still to check in the full proof:** the exact use of Remark 1.2 with constants uniform for the candidate profile; distributional validity of the Leray-projected equation in the profile's function class; and compatibility of this tail estimate with every cutoff/vector-potential error in the profile-to-data argument.

**Not proved here:** existence of the profile, validity of the missing Appendix B numerical certificate, or the profile-to-physical-solution theorem. This is a supporting analytic bridge, not a new blow-up construction.

**Primary source:** paper/finite-time-blow-up-navier-stokes.pdf, Theorem 1.1, equations (1.2)–(1.3), and Remark 1.2.
