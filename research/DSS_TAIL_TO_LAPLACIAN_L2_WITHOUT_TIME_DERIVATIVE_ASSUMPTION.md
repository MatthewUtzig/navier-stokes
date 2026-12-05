# Subleading similarity-profile tails force a stationary leading coefficient and local Laplacian energy

**Date:** 2026-12-05
**Status:** conditional analytic lemma; no profile existence or blow-up theorem is claimed.
**Target:** the unforced whole-space backward similarity profile equation. No exact DSS closure is needed for the stationarity conclusion.

## 1. Statement

Let \(W=W(s,y)\) be a locally smooth, divergence-free solution on
\(I\times\mathbb R^3\) of
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W+\mathcal LW+\nabla q=0,
\qquad
\mathcal L=\tfrac12(y\cdot\nabla+1),\qquad \nu>0.
\tag{1}
\]
Use the canonical Leray pressure: no independently added harmonic pressure
gradient is allowed.

Suppose that, for \(r=|y|\ge R_0\),
\[
W(s,r\theta)=r^{-1}A(s,\theta)+R(s,r,\theta),
\tag{2}
\]
where \(A\in L^\infty_{\rm loc}(I;C^2(\mathbb S^2))\). Assume that
for some \(\delta>\tfrac12\), uniformly on every
compact time interval \(J\Subset I\),
\[
|R|+r|\nabla R|\le C_J r^{-1-\delta}.
\tag{3}
\]
The leading homogeneous field \(a(s,y)=r^{-1}A(s,\theta)\) is then
divergence-free: multiply \(\nabla\cdot W=0\) by \(r^2\) and use
\(\nabla R=O(r^{-2-\delta})\) to pass to the limit as \(r\to\infty\).
No pointwise or norm bound on \(\partial_sR\) is assumed.

Then:

1. \(A\) is stationary in similarity time, in the distributional sense:
   \[
   \boxed{\partial_s A=0.}
   \tag{4}
   \]
2. After subtracting a smooth cutoff of \(r^{-1}A\), the remainder
   satisfies a forced heat equation with an \(L^2_{\rm loc}(ds;L^2)\)
   right-hand side.
3. Parabolic \(L^2\) maximal regularity gives
   \[
   \boxed{\Delta W\in L^2_{\rm loc}(I;L^2(\mathbb R^3)).}
   \tag{5}
   \]
   In particular, the conclusion does not require a separate
   \(\partial_sR=O(r^{-1-\delta})\) hypothesis.

The exponent \(\delta>\tfrac12\) is used both to make the similarity drift of
the remainder square-integrable and to make the time-distribution term vanish
in the annular separation argument.

## 2. Cutoff and \(L^2\) terms

Choose a smooth radial \(\chi\) with \(\chi=0\) for \(r\le R_0\) and
\(\chi=1\) for \(r\ge2R_0\). Set
\[
W_0(s,y)=\chi(r)r^{-1}A(s,\theta),\qquad V=W-W_0.
\tag{6}
\]
The radial cutoff need not preserve divergence-freeness when \(a\)
has a radial component. This causes no difficulty: \(W_0\) is only a
subtraction device, no Leray projection is applied to it, and the
velocity-form expansion (9) is purely algebraic. No divergence-free
condition on \(W_0\) or \(V\) is used.

The leading field is homogeneous of degree \(-1\), so
\[
\nabla W_0=O(r^{-2}),\qquad \Delta W_0=O(r^{-3}),\qquad
W_0\cdot\nabla W_0=O(r^{-3}).
\]
These three quantities are in \(L^2(\mathbb R^3)\). Also
\(\mathcal LW_0\) is supported in the cutoff annulus, because
\(\mathcal L(r^{-1}A)=0\) outside it.

For \(r\ge2R_0\), \(V=R\). The decay (3) and local smoothness imply,
uniformly on compact time intervals,
\[
V,\ \nabla V,\ \mathcal LV\in L^2(\mathbb R^3).
\tag{7}
\]
The \(V\) and \(\mathcal LV\) tails are square-integrable when
\(\delta>\tfrac12\); the \(\nabla V\) tail is already square-integrable for
\(\delta>-\tfrac12\). Moreover \(W\in L^\infty\) and
\(\nabla W\in L^2\cap L^\infty\).

For the canonical Leray pressure, taking the divergence of (1) gives
\[
-\Delta q=\nabla\cdot(W\cdot\nabla W),\qquad
\nabla q=\nabla(-\Delta)^{-1}\nabla\cdot(W\cdot\nabla W).
\]
The Fourier multiplier in the last expression has symbol
\(-\xi\otimes\xi/|\xi|^2\), which is bounded on \(L^2\). Since
\(W\in L^\infty\) and \(\nabla W\in L^2\), we have
\(W\cdot\nabla W\in L^2\), and therefore
\[
\nabla q\in L^2_{\rm loc}(I;L^2).
\tag{8}
\]
An independently added harmonic pressure gradient is not covered.

## 3. The exact remainder equation

Substitute \(W=W_0+V\) into (1). The identity
\[
W\cdot\nabla W
=W\cdot\nabla V+V\cdot\nabla W_0+W_0\cdot\nabla W_0
\]
gives
\[
\begin{aligned}
\partial_sV-\nu\Delta V
&+W\cdot\nabla V+V\cdot\nabla W_0+\mathcal LV+\nabla q\\
&=\nu\Delta W_0-W_0\cdot\nabla W_0-\mathcal LW_0-\partial_sW_0.
\end{aligned}
\tag{9}
\]
Equivalently,
\[
\partial_sW_0-\nu\Delta V=F-\partial_sV,
\tag{10}
\]
where
\[
F=\nu\Delta W_0-W_0\cdot\nabla W_0-\mathcal LW_0
-W\cdot\nabla V-V\cdot\nabla W_0-\mathcal LV-\nabla q.
\tag{11}
\]
Every term in \(F\) belongs to \(L^2_{\rm loc}(I;L^2)\), by (7), (8),
boundedness of \(W,V\), and the cutoff estimates above.

Crucially, (10) contains two terms not yet known to be in \(L^2\):
\(\partial_sW_0\) and \(\Delta V\). One cannot infer that either is
\(L^2\) merely by moving the other to the opposite side. The next argument
separates their different spatial homogeneities.

## 4. Annular separation forces \(\partial_sA=0\)

Fix \(\eta\in C_c^\infty(J)\) and a smooth vector field
\(\psi\in C^\infty(\mathbb S^2;\mathbb R^3)\). Choose
\(\rho\in C_c^\infty((1,2))\) with
\[
c_\rho=\int_1^2 t\rho(t)\,dt\ne0,
\]
and define
\[
\phi(z)=\rho(|z|)\psi(z/|z|),\qquad
\phi_R(y)=R^{-3/2}\phi(y/R).
\tag{12}
\]
For \(R>2R_0\), the support of \(\phi_R\) lies where \(\chi=1\). The
normalization gives
\[
\|\phi_R\|_2=\|\phi\|_2,\quad
\|\phi_R\|_1=R^{3/2}\|\phi\|_1,\quad
\|\Delta\phi_R\|_1=R^{-1/2}\|\Delta\phi\|_1.
\tag{13}
\]
A direct polar-coordinate change of variables yields
\[
\langle\partial_sW_0,\eta\phi_R\rangle
=R^{1/2}c_\rho
\langle\partial_sA,\eta\psi\rangle.
\tag{14}
\]
The last pairing is distributional in \(s\); it is well-defined because
\(A\) is locally bounded.

Test (10) against \(\eta(s)\phi_R(y)\).

**Laplacian term.** By distributional integration by parts in space and
(3),
\[
\begin{aligned}
|\langle\Delta V,\eta\phi_R\rangle|
&=|\langle V,\eta\Delta\phi_R\rangle|\\
&\le C_J R^{-1-\delta}\|\eta\|_1\|\Delta\phi_R\|_1
=O(R^{-3/2-\delta})\longrightarrow0.
\end{aligned}
\tag{15}
\]

**Time derivative of the remainder.** No estimate on \(\partial_sV\) is
needed. Integrate by parts in similarity time:
\[
\begin{aligned}
|\langle-\partial_sV,\eta\phi_R\rangle|
&=|\langle V,\eta'\phi_R\rangle|\\
&\le C_J R^{-1-\delta}\|\eta'\|_1\|\phi_R\|_1
=O(R^{1/2-\delta})\longrightarrow0,
\end{aligned}
\tag{16}
\]
where the strict inequality \(\delta>\tfrac12\) is used.

**Square-integrable terms.** Since \(F\in L^2(J\times\mathbb R^3)\) and
\(\|\eta\phi_R\|_2=\|\eta\|_2\|\phi\|_2\),
\[
|\langle F,\eta\phi_R\rangle|
\le \|F\|_{L^2(J\times\{R<|y|<2R\})}
   \|\eta\|_2\|\phi\|_2
\longrightarrow0.
\tag{17}
\]

Equations (10) and (14)--(17) show that
\[
R^{1/2}c_\rho\langle\partial_sA,\eta\psi\rangle=o(1).
\]
Divide by \(R^{1/2}c_\rho\) and let \(R\to\infty\). Since \(\eta\) and
\(\psi\) were arbitrary,
\[
\boxed{\partial_sA=0\quad\text{in }\mathcal D'(I\times\mathbb S^2).}
\]
Thus \(W_0\) is stationary in similarity time. If the full profile is
relative-periodic,
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]
then its leading coefficient also obeys
\[
A(\theta)=Q A(Q^{-1}\theta).
\tag{18}
\]

## 5. Parabolic maximal regularity for the remainder

With \(\partial_sW_0=0\), (9) becomes
\[
\partial_sV-\nu\Delta V=G,
\tag{19}
\]
where
\[
G=\nu\Delta W_0-W_0\cdot\nabla W_0-\mathcal LW_0
-W\cdot\nabla V-V\cdot\nabla W_0-\mathcal LV-\nabla q
\in L^2_{\rm loc}(I;L^2).
\tag{20}
\]
The spatial tail assumptions give \(V\in L^\infty_{\rm loc}(I;H^1)\).
For any compact \(J'\Subset I\), choose \(a<\inf J'\) at which
\(V(a)\in H^1\). Standard \(L^2\) maximal regularity for the heat equation
with initial data in \(H^1\) and forcing in \(L^2(a,b;L^2)\) gives
\[
V\in H^1(a,b;L^2)\cap L^2(a,b;H^2),
\]
with the estimate
\[
\|\partial_sV\|_{L^2(a,b;L^2)}
+\nu\|\Delta V\|_{L^2(a,b;L^2)}
\le C_\nu\bigl(\|V(a)\|_{H^1}+\|G\|_{L^2(a,b;L^2)}\bigr).
\]
For every finite \(b>\sup J'\), this yields
\[
\Delta V\in L^2(J'\times\mathbb R^3).
\]
Since \(\Delta W_0\in L^2\), this proves (5).

## 6. Threshold, scope, and proof obligations

- The condition \(\delta>\tfrac12\) ensures \(V,\mathcal LV\in L^2\) and
  makes the distributional time term in (16) vanish.
- At \(\delta=\tfrac12\), the bound in (16) is only \(O(1)\); this argument
  does not establish stationarity. No conclusion is claimed at or below
  the threshold.
- No pointwise bound on \(\partial_sR\) is used.
- The pressure must be the canonical Leray pressure. An arbitrary added
  harmonic pressure gradient is not covered.
- This is a whole-space, unforced profile argument. Exact DSS closure
  is not needed for (4)--(5); if it is present, it additionally imposes
  the covariance (18). Forcing, boundary fluxes, a torus with a moving
  similarity lattice, or a different pressure normalization require
  separate terms and estimates.
- The result does not show that the Alpöge--Buckmaster candidate satisfies
  (2)--(3), does not verify its numerical certificate, and does not prove
  existence or stability of a nonzero profile.

**Logical correction.** The implication “the profile equation forces
\(\partial_sW_0\in L^2\)” is not valid while \(\Delta V\) is uncontrolled:
the two terms can in principle have matching non-\(L^2\) components.
The annular test separates the \(r^{-1}\) component from the Laplacian of
the decaying remainder. Only after that separation is the heat equation
for \(V\) eligible for maximal regularity.

**Research value.** If the claimed DSS profile can be shown to satisfy
the spatial tail and canonical-pressure hypotheses above, this closes
the Laplacian-energy sub-obligation without requiring a separately
certified time-derivative tail. It is a conditional regularity improvement,
not evidence that the candidate profile has already met those hypotheses.
