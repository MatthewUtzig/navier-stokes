# Parabolic maximal-regularity closure of the DSS tail gap

**Date:** 2026-12-05
**Status:** audited conditional local \(L^2\) regularity lemma; not a profile-existence or blow-up theorem.
**Audit correction:** the remainder forcing must include \(+\nu\Delta W_0\), and the angular leading field needs explicit second-order regularity.

## 1. Setup and precise hypotheses

Let \(W,q\) solve on an open similarity-time interval \(I\)
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\mathcal LW+\nabla q=0,\qquad \nabla\cdot W=0,
\quad
\mathcal L=\tfrac12(y\cdot\nabla+1),
\]
in \(\mathbb R^3\), with \(\nu>0\). Assume local smoothness of \(W\), and suppose for \(r=|y|\ge R_0\)
\[
W(s,r\theta)=r^{-1}A(\theta)+V(s,r,\theta),
\]
where:

1. \(A\in H^2(\mathbb S^2;\mathbb R^3)\) is time-independent;
2. \(A(\theta)\cdot\theta=0\) and the homogeneous field \(U_0(y)=r^{-1}A(y/r)\) is divergence-free;
3. for every compact \(J\Subset I\), uniformly in \(s\in J\) and \(r\ge R_0\),
\[
|V|+r|\nabla V|\le C_J r^{-1-\delta},
\qquad \delta>\tfrac12;
\]
4. the pressure is the canonical whole-space Leray pressure, with no added harmonic-gradient component.

Time-independence of \(A\) is an input supplied by the homogeneous-tail rigidity argument under its differentiable-tail, subleading-residual and relative-periodicity hypotheses. It is not proved by the remainder estimate here. The \(H^2(\mathbb S^2)\) assumption is also explicit: continuity of \(A\), or the bare bound \(|W|\lesssim r^{-1}\), is not enough for the cutoff Laplacian used below.

## 2. Solenoidal cutoff and spatial bounds

Choose a smooth radial \(\chi\) that vanishes near the origin and equals one for \(r\ge 2R_1\), with \(R_1\ge R_0\), and set
\[
W_0(y)=\chi(r)r^{-1}A(y/r),\qquad V_0=W-W_0.
\]
Rename \(V_0\) as \(V\). Tangency gives
\[
\nabla\cdot W_0
=\chi\,\nabla\cdot U_0+\nabla\chi\cdot U_0=0.
\]
The field \(W_0\) is stationary in \(s\). Since \(A\in H^2(\mathbb S^2)\), Sobolev embedding on the two-dimensional sphere gives \(A\in L^\infty\) and \(\nabla_{\mathbb S^2}A\in L^p\) for every finite \(p\). The homogeneous derivative formulas and radial integrals then give
\[
W_0\in L^\infty,\qquad
\nabla W_0\in L^2\cap L^{12/5},\qquad
\Delta W_0\in L^2.
\]
Also
\[
W_0\cdot\nabla W_0\in L^2,
\qquad
\mathcal LW_0\in L^2.
\]
The last term is supported in the cutoff annulus because
\(\mathcal L(r^{-1}A)=0\) outside it.

The remainder bound and local smoothness imply, locally uniformly in similarity time,
\[
V,\ \nabla V,\ \mathcal LV\in L^2,\qquad
V\in L^\infty,\qquad
\nabla V\in L^{12/5}.
\]
The exact threshold for \(V\in L^2(\mathbb R^3)\) from this pointwise tail is
\[
\int_{R_0}^{\infty}r^2r^{-2-2\delta}\,dr<\infty
\quad\Longleftrightarrow\quad \delta>\tfrac12.
\]
Consequently \(W\in L^\infty\) and
\[
G:=\nabla W\in L^2\cap L^{12/5}
\]
on each compact similarity-time interval. No \(L^\infty\) bound on \(G\) is needed for the pressure step.

## 3. Canonical pressure is an \(L^2\) forcing

Taking divergence of the profile equation gives
\[
\Delta q=-\partial_iW_j\,\partial_jW_i.
\]
Since \(G\in L^{12/5}\), the right side belongs to \(L^{6/5}\), with
\[
\|\Delta q\|_{6/5}\le C\|G\|_{12/5}^2.
\]
For the canonical Leray pressure, \(\nabla q\) is the order-\(-1\) Riesz potential of this source. Hardy--Littlewood--Sobolev, with
\(1/2=5/6-1/3\), yields
\[
\boxed{\|\nabla q\|_2\le C\|\nabla W\|_{12/5}^2.}
\]
Thus \(\nabla q\in L^2_{\rm loc}(ds\,dy)\). An arbitrary harmonic pressure component would not be controlled and is excluded by the normalization.

## 4. Corrected remainder equation

Substitute \(W=W_0+V\) into the profile equation. Since \(W_0\) is stationary,
\[
(\partial_s-\nu\Delta)V=F,
\]
where the **full and correctly signed** forcing is
\[
\boxed{
\begin{aligned}
F={}&+\nu\Delta W_0
-W\cdot\nabla V
-V\cdot\nabla W_0
-W_0\cdot\nabla W_0\\
&-\mathcal LW_0-\mathcal LV-\nabla q.
\end{aligned}}
\tag{1}
\]
In particular, the \(+\nu\Delta W_0\) term is required: it comes from moving
\(-\nu\Delta W_0\) to the right side. It was omitted in the earlier draft. It is \(L^2\) under the \(H^2\) angular assumption, so restoring it does not destroy the maximal-regularity conclusion.

For the nonlinear expansion, use
\[
(W\cdot\nabla)W
=W\cdot\nabla V+V\cdot\nabla W_0+W_0\cdot\nabla W_0.
\]
Every term in (1) belongs to \(L^2_{\rm loc}(ds\,dy)\):
- \(W\cdot\nabla V\in L^2\) because \(W\in L^\infty\), \(\nabla V\in L^2\);
- \(V\cdot\nabla W_0\in L^2\) because \(V\in L^\infty\), \(\nabla W_0\in L^2\);
- \(W_0\cdot\nabla W_0,\ \Delta W_0,\ \mathcal LW_0,\ \mathcal LV\in L^2\);
- \(\nabla q\in L^2_{\rm loc}\) by Section 3.

Hence \(F\in L^2_{\rm loc}(ds\,dy)\), and \(V\in L^2_{\rm loc}(ds\,dy)\).

A useful algebraic sanity check is the formal case \(V=0\): the right side must retain the residual \(\nu\Delta W_0-W_0\cdot\nabla W_0-\mathcal LW_0-\nabla q\). Omitting \(+\nu\Delta W_0\) fails this check unless the cutoff leading field happens to be harmonic.

## 5. Local parabolic maximal regularity

Fix \(J\Subset I\), choose \(\eta\in C_c^\infty(I)\) equal to one on \(J\), and extend \(Z=\eta V\) by zero to all similarity times. Distributionally,
\[
(\partial_s-\nu\Delta)Z
=\eta F+\eta'V=:H
\in L^2(\mathbb R\times\mathbb R^3).
\]
Fourier transformation in \((s,y)\) gives
\[
(i\omega+\nu|\xi|^2)\widehat Z=\widehat H.
\]
Away from the single null point \((\omega,\xi)=(0,0)\),
\[
\widehat{\partial_sZ}
=\frac{i\omega}{i\omega+\nu|\xi|^2}\widehat H,
\qquad
\widehat{\nu\Delta Z}
=-\frac{\nu|\xi|^2}{i\omega+\nu|\xi|^2}\widehat H.
\]
Both multipliers have modulus at most one. The null point cannot support a nonzero \(L^2\) Fourier component. Plancherel therefore gives the explicit estimate
\[
\boxed{
\|\partial_sZ\|_2+\nu\|\Delta Z\|_2
\le 2\|H\|_2.}
\]
Since \(\eta=1\) on \(J\),
\[
\boxed{\partial_sV,\ \Delta V\in L^2(J\times\mathbb R^3).}
\tag{2}
\]
This is local in similarity time. It requires neither exact DSS recurrence of \(V\), nor a global-in-time solution, nor a separately postulated pointwise time-derivative tail.

## 6. Spatial second derivatives and precise consequence

Because \(V\in L^2\) and \(\Delta V\in L^2\), the Fourier elliptic estimate gives \(V\in H^2(\mathbb R^3)\) for almost every similarity time, locally in \(s\). The angular \(H^2\) assumption also gives \(\nabla^2W_0\in L^2\). Thus
\[
\nabla W\in L^2,\qquad
\Delta W\in L^2_{\rm loc},\qquad
\nabla^2W\in L^2_{\rm loc}.
\]
The leading field \(W_0\sim r^{-1}A\) is generally not itself in \(L^2(\mathbb R^3)\); the conclusion is about its derivatives and the \(L^2\) remainder, not global \(L^2\) velocity.

**Improvement:** the earlier tail-to-Laplacian argument assumed a pointwise similarity-time derivative bound on the remainder. This corrected lemma derives \(\partial_sV,\Delta V\in L^2_{\rm loc}\) from the profile equation and whole-space parabolic maximal regularity. It also weakens the pressure input to \(\nabla W\in L^{12/5}\), while making the required \(H^2\) regularity of the angular leading field explicit.

## 7. Remaining dependencies and non-implications

To apply this lemma to an actual candidate profile, independently establish:
1. a uniform expansion \(W=r^{-1}A+V\) with \(\delta>1/2\);
2. time-independence of \(A\) under the hypotheses of the homogeneous-tail rigidity lemma;
3. \(A\in H^2(\mathbb S^2)\), or equivalent certified derivative bounds on the cutoff leading field;
4. canonical pressure normalization and the distributional profile equation;
5. all bounds uniformly on the similarity-time interval used.

The bare estimate \(|W|\lesssim r^{-1}\) does not imply any of items 1--3. In particular, the theorem statement or a numerical fit alone does not provide this tail expansion.

This is a conditional regularity lemma. It does **not** verify the Alpöge--Buckmaster numerical certificate, a Lean theorem, or the existence of the required profile; it does not prove smooth-data matching or unforced finite-time blow-up.
