# Homogeneous-H1 heat uniqueness and DSS graph-norm closure

**Date:** 2026-12-05
**Status:** conditional analytic lemma and quantitative closure; not a profile construction or blow-up theorem.
**Target:** justify the heat/Duhamel decomposition for a similarity profile whose physical initial slice is in \(\dot H^1\cap L^6\) with \(\Delta u_0\in L^2\), but need not belong to \(L^2\).

## 1. Linear heat-decomposition lemma

Let \(I=[0,L]\), \(L<\infty\), and \(\nu>0\). Use the homogeneous Sobolev realization
\[
\dot H^1(\mathbb R^3)
=\{v\in L^6(\mathbb R^3):\nabla v\in L^2(\mathbb R^3)\}.
\]
Suppose
\[
u_0\in\dot H^1,\qquad \Delta u_0\in L^2,
\qquad F\in L^4(I;L^2),
\]
and
\[
u\in C(I;\dot H^1),\qquad
\partial_tu-\nu\Delta u=F
\quad\text{in distributions},\qquad u(0)=u_0.
\]
Then the distributional solution is uniquely decomposed as
\[
u(t)=h(t)+w(t),\quad
h(t)=e^{\nu t\Delta}u_0,\quad
w(t)=\int_0^t e^{\nu(t-s)\Delta}F(s)\,ds.
\]
In particular, standard \(L^4_tL^2_x\) heat maximal regularity for the zero-trace term gives
\[
\boxed{
\|\partial_tu\|_{L^4(I;L^2)}
\le \nu L^{1/4}\|\Delta u_0\|_2
+C_{\rm MR}(\nu,4)\|F\|_{L^4(I;L^2)}.
}
\tag{1.1}
\]
No assumption \(u_0\in L^2\) is used. This matters for a DSS velocity with a possible \(|x|^{-1}\) tail.

## 2. Why the decomposition is valid without \(L^2\) initial data

For \(\tau>0\), the heat kernel estimate from \(L^2\) to \(\dot H^1\) is
\[
\|e^{\nu\tau\Delta}g\|_{\dot H^1}
\le C_H(\nu\tau)^{-1/2}\|g\|_2.
\tag{2.1}
\]
Consequently, by Hölder with exponents \(4\) and \(4/3\),
\[
\begin{aligned}
\sup_{0\le t\le L}\|w(t)\|_{\dot H^1}
&\le C_H\nu^{-1/2}\|F\|_{L^4L^2}
\left(\int_0^L\tau^{-2/3}\,d\tau\right)^{3/4}\\
&=3^{3/4}C_H\nu^{-1/2}L^{1/4}\|F\|_{L^4L^2}.
\end{aligned}
\tag{2.2}
\]
Approximation of \(F\) in \(L^4L^2\) by time-simple functions, together with (2.2), gives \(w\in C(I;\dot H^1)\). The usual Hilbert-space maximal-regularity theorem gives
\[
w\in W^{1,4}(I;L^2)\cap L^4(I;H^2),
\quad
\|\partial_tw\|_{L^4L^2}
\le C_{\rm MR}(\nu,4)\|F\|_{L^4L^2}.
\]
For the homogeneous part, strong continuity on \(\dot H^1\) gives \(h\in C(I;\dot H^1)\), while
\[
\partial_th=\nu e^{\nu t\Delta}\Delta u_0
\quad\text{and}\quad
\|\partial_th\|_{L^4L^2}
\le \nu L^{1/4}\|\Delta u_0\|_2.
\tag{2.3}
\]

It remains to justify uniqueness in \(C_t\dot H^1\). Set \(z=u-h-w\). Then
\[
z\in C(I;\dot H^1),\quad
\partial_tz-\nu\Delta z=0,\quad z(0)=0.
\]
For \(\epsilon>0\), let \(J_\epsilon=e^{\epsilon\Delta}\). Fourier multiplier bounds show that
\(\nabla J_\epsilon z\in C^1(I;L^2)\) and
\(\Delta J_\epsilon z\in C(I;L^2)\). Thus
\[
\begin{aligned}
\frac12\frac{d}{dt}\|\nabla J_\epsilon z(t)\|_2^2
&=\nu\langle\nabla J_\epsilon z,
                 \nabla\Delta J_\epsilon z\rangle\\
&=-\nu\|\Delta J_\epsilon z(t)\|_2^2\le0.
\end{aligned}
\tag{2.4}
\]
Since the initial gradient is zero, \(\nabla J_\epsilon z(t)=0\) for every \(t\). The \(L^6\) realization of \(\dot H^1\) excludes nonzero spatial constants, so \(J_\epsilon z=0\). Letting \(\epsilon\downarrow0\) in \(\dot H^1\) gives \(z=0\). This proves the decomposition and (1.1).

The uniqueness argument uses only the homogeneous gradient energy. In particular it does not smuggle in \(\|u_0\|_2<\infty\).
## 3. Application to one relative-DSS period

Assume a weak unforced similarity profile \(W(s,y)\), relative-periodic with period \(P>0\) up to a fixed orthogonal rotation, has the one-period bounds
\[
M_6=\|W\|_{L^\infty_sL^6_y},\quad
X_*=\|\nabla W\|_{L^\infty_sL^2_y},\quad
D_2=\|\Delta W\|_{L^2_sL^2_y}.
\]
Write \(Y(s)=\|\Delta W(s)\|_2\). Choose a Lebesgue phase \(s_0\) in one period with
\[
Y(s_0)\le P^{-1/2}D_2.
\tag{3.1}
\]
The relative-periodic rotation preserves all scalar norms, so the same bounds hold on \([s_0,s_0+P]\).

Use the time normalization already encoded by the weak-profile physical curve:
\[
\tau=s-s_0,\quad t=1-e^{-\tau},\quad
L=1-e^{-P},\quad \lambda=e^{\tau/2}=(1-t)^{-1/2},
\]
\[
u(x,t)=\lambda W(s_0+\tau,\lambda x),\qquad 0\le t\le L.
\tag{3.2}
\]
This shifted normalization is important: \(u(0)=W(s_0)\), with no spurious \(e^{3s_0/4}\) factor in the initial Laplacian. In particular,
\[
u(0)\in\dot H^1,\qquad
\|\Delta u(0)\|_2=Y(s_0)\le P^{-1/2}D_2.
\tag{3.3}
\]
The profile orbit is continuous in the frequency Hilbert space \(X\), and the physical curve is
\(\operatorname{dil}_X((1-t)^{-1})x(s_0-\log(1-t))\). The dilation norm law and continuity in the dilation parameter give continuity of this curve in \(X\); the continuous velocity and gradient maps then give \(u\in C([0,L];\dot H^1)\). This continuity lemma should be made explicit in the Lean development.

Define
\[
\mathcal TW=\partial_sW+\tfrac12(W+y\cdot\nabla W).
\]
The chain rule gives
\[
\partial_tu(x,t)=e^{3\tau/2}\mathcal TW(s_0+\tau,\lambda x),
\quad
\Delta_xu=e^{3\tau/2}\Delta_yW,
\quad
(u\cdot\nabla_x)u=e^{3\tau/2}(W\cdot\nabla_yW).
\tag{3.4}
\]
Assume the weak profile identity supplies the projected unforced equation
\[
\partial_tu-\nu\Delta u=F,
\qquad F=-\mathbb P((u\cdot\nabla)u),
\tag{3.5}
\]
in distributions on this physical interval. Here \(\mathbb P\) is the whole-space Leray projection, an \(L^2\)-contraction.

At almost every similarity time, Sobolev and interpolation give
\[
\begin{aligned}
\|W\cdot\nabla W\|_2
&\le \|W\|_6\|\nabla W\|_3\\
&\le C_S^{1/2}M_6X_*^{1/2}Y(s)^{1/2}.
\end{aligned}
\]
Therefore
\[
\|W\cdot\nabla W\|_{L^4_sL^2_y}
\le C_S^{1/2}M_6X_*^{1/2}D_2^{1/2}.
\tag{3.6}
\]
Since \(dt=e^{-\tau}d\tau\) and the spatial \(L^2\) norm of the quadratic term scales by \(e^{3\tau/4}\),
\[
\begin{aligned}
\|F\|_{L^4_tL^2_x}^4
&\le \int_0^P e^{2\tau}
  \|W\cdot\nabla W(s_0+\tau)\|_2^4\,d\tau\\
&\le e^{2P}\|W\cdot\nabla W\|_{L^4_sL^2_y}^4.
\end{aligned}
\]
Thus
\[
\boxed{
\|F\|_{L^4_tL^2_x}
\le e^{P/2}C_S^{1/2}M_6X_*^{1/2}D_2^{1/2}.
}
\tag{3.7}
\]
Applying (1.1), (3.3), and (3.7) yields the explicit physical-time estimate
\[
\boxed{
\begin{aligned}
\|\partial_tu\|_{L^4_tL^2_x}
\le{}&\nu L^{1/4}P^{-1/2}D_2\\
&+C_{\rm MR}(\nu,4)e^{P/2}
 C_S^{1/2}M_6X_*^{1/2}D_2^{1/2}.
\end{aligned}}
\tag{3.8}
\]

## 4. Recovering the temporal similarity-transport norm

From (3.4), the spatial \(L^2\) scaling is
\[
\|\mathcal TW(s_0+\tau)\|_2
=e^{-3\tau/4}\|\partial_tu(t)\|_2,
\qquad dt=e^{-\tau}d\tau.
\]
Since \(1-t=e^{-\tau}\), this gives the exact identity
\[
Z_3^3:=
\int_{s_0}^{s_0+P}\|\mathcal TW(s)\|_2^3\,ds
=
\int_0^L(1-t)^{5/4}\|\partial_tu(t)\|_2^3\,dt.
\tag{4.1}
\]
Hölder therefore gives
\[
\boxed{
Z_3\le L^{1/12}\|\partial_tu\|_{L^4_tL^2_x}
\le L^{1/12}\left[
\nu L^{1/4}P^{-1/2}D_2+
C_{\rm MR}e^{P/2}C_S^{1/2}M_6X_*^{1/2}D_2^{1/2}
\right].
}
\tag{4.2}
\]
Because \(L=1-e^{-P}<1\), the factor \(L^{1/12}\) may be dropped for a slightly weaker bound.

The key point is that the weak-profile bounds now control \(Z_3\) without assuming that the physical similarity slice has finite \(L^2\) energy.

## 5. Consequence for the cubic Laplacian moment

Let \(X(s)=\|\nabla W(s)\|_2\), \(Y(s)=\|\Delta W(s)\|_2\), and suppose the profile equation holds distributionally:
\[
\mathcal TW-\nu\Delta W+\mathbb P(W\cdot\nabla W)=0.
\]
The Sobolev and Gagliardo–Nirenberg bounds give
\[
\|W\cdot\nabla W\|_2
\le C_S^{3/2}X^{3/2}Y^{1/2}.
\]
Consequently, for almost every \(s\),
\[
\nu Y\le \|\mathcal TW\|_2+
C_S^{3/2}X^{3/2}Y^{1/2}.
\]
Young's inequality, with the coefficient shown explicitly, yields
\[
\boxed{
Y(s)\le \frac{2}{\nu}\|\mathcal TW(s)\|_2+
\frac{C_S^3}{\nu^2}X(s)^3.
}
\tag{5.1}
\]
Since \(X(s)\le X_*\), taking the period \(L^3_s\) norm gives
\[
\boxed{
\|Y\|_{L^3(0,P)}
\le \frac{2}{\nu}Z_3+
\frac{C_S^3}{\nu^2}P^{1/3}X_*^3.
}
\tag{5.2}
\]
Thus the quadratic Hessian control \(D_2\), together with the heat-decomposition lemma, supplies the previously missing cubic temporal Laplacian control. This is the precise bridge needed by the weighted strain second-moment estimates; it is not obtained from the period enstrophy identity alone.

For the strain-excess moment used in the existing Sobolev closure, define
\[
I_{\rm exc}(s)=\int_{\mathbb R^3}|\Omega(s,y)|^2
       (\lambda_{\max}(S(s,y))-\tfrac14)_+^2\,dy.
\]
The trace-free strain decomposition gives the pointwise estimate
\[
(\lambda_{\max}(S)-\tfrac14)_+^2|\Omega|^2
\le \tfrac13|\nabla W|_F^4,
\]
and Sobolev interpolation then gives
\[
I_{\rm exc}(s)\le \tfrac13\|\nabla W(s)\|_4^4
\le \frac{C_S^3}{3}X(s)Y(s)^3.
\]
With \(B_0=\int_0^P X(s)^2\,ds>0\), set
\(Q_{\rm exc}=B_0^{-1}\int_0^P I_{\rm exc}(s)\,ds\). Then
\[
Q_{\rm exc}
\le \frac{C_S^3X_*}{3B_0}
\left(
\frac{2}{\nu}Z_3+
\frac{C_S^3}{\nu^2}P^{1/3}X_*^3
\right)^3.
\tag{5.3}
\]
This is a certificate-ready upper bound for the strain-excess moment, not for the full \(\lambda_{\max}(S)^2\)-weighted moment. It is conditional on the profile hypotheses and does not establish them or construct the profile.

## 6. Formalization map and exact remaining obligations

The relevant existing Lean structures are:

- `Breakdown.WeakProfile.physicalCurve` in `lean/Breakdown/Weak/Basic.lean` uses the same shifted normalization (3.2).
- `GlobalRepresentative` and `globalRepresentative_holds` provide a continuous representative of the similarity orbit in \(X\).
- `DilationContinuous`, the dilation norm law, `VelocityExists`, and `PartialNormLe` provide the continuity estimates needed to show the physical curve is continuous in \(\dot H^1\).
- `PhysicalIdentity` supplies the weak physical equation. A separate density/Leray-projection lemma is still needed to identify it with (3.5) in \(L^2\)-valued distributions.
- The standard zero-initial-data heat maximal-regularity theorem supplies the \(W^{1,4}_tL^2_x\cap L^4_tH^2_x\) bound. The spatially regularized energy argument (2.4) is the missing uniqueness bridge in the homogeneous space.

A formal development should add, in this order:

1. Joint continuity of \((\mu,x)\mapsto\operatorname{dil}_X(\mu)x\), then continuity of the physical curve on every compact subinterval of \([0,1)\).
2. The homogeneous heat uniqueness theorem in \(C_t\dot H^1\), using \(J_\epsilon\) and (2.4).
3. The projected physical equation with \(F\in L^4_tL^2_x\), including the Leray contraction.
4. The maximal-regularity estimate and the similarity change-of-variables identities (3.7), (4.1).
5. The periodwise cubic Laplacian and strain-moment corollaries (5.2)–(5.3).

Use one Sobolev constant \(C_S\) large enough to cover both
\(\|v\|_6\le C_S\|\nabla v\|_2\) and
\(\|\nabla v\|_6\le C_S\|\Delta v\|_2\).

## 7. Scope and status

This result is **conditional** on the weak relative-DSS profile, its stated one-period bounds, the projected physical equation, and the profile enstrophy/strain inequalities. It does not:

- produce the missing numerical certificate;
- establish existence of a nontrivial weak profile;
- verify the Alpöge–Buckmaster certificate or its external interval verifier;
- independently establish smooth-data finite-time blow-up;
- replace the paper-to-Lean semantic audit.

Its contribution is narrower and concrete: it removes the false need for an \(L^2\) initial velocity in the heat decomposition, supplies an explicit \(Z_3\) bound from \((M_6,X_*,D_2,P,\nu)\), and thereby closes the cubic temporal Laplacian integrability step needed by the weighted strain-moment route.
