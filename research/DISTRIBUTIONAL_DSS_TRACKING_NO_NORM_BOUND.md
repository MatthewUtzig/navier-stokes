# Distributional-only DSS tracking: no uniform local norm bound is needed

**Date:** 2026-12-05  
**Status:** conditional continuation lemma; no profile or Navier–Stokes solution is constructed.  
**Relation:** strengthens the velocity-only weak-tracking criterion in PR #161. It removes the local L2 bound and, more generally, every uniform local Lp/L1/measure bound on the rescaled error.

## 1. Setup and recurrent profile

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U(s,y)=W(s,y)+E(s,y).
\]
Then
\[
\nabla_xu=\tau^{-1}\nabla_yU,\qquad
\|\nabla_xu(t)\|_{L^2(B_{\rho\sqrt\tau})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_\rho)}.
\tag{1}
\]

Assume the smooth profile is relative-periodic:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),\quad P>0.
\]
Choose a phase \(s_*\), a radial cutoff
\[
\chi\in C_c^\infty(B_\rho),\quad 0\le\chi\le1,
\]
and a phase with
\[
A=\int\chi|\nabla W(s_*)|_F^2>0.
\]
Set \(s_n=s_*+nP\), \(W_n=W(s_n,\cdot)\), and
\[
\Phi_n=\chi\nabla W_n,\qquad
G_n=\operatorname{div}(\chi\nabla W_n).
\]
Radiality and orthogonality give
\[
A_n=\langle\nabla W_n,\Phi_n\rangle=A>0,
\qquad \|\Phi_n\|_2=B>0,
\]
with both constants independent of \(n\). Also
\[
G_n(y)=Q^nG_0(Q^{-n}y).
\tag{2}
\]
All \(G_n\) are smooth and supported in one fixed compact rotation-invariant set \(K\Subset B_\rho\).

## 2. Compact-orbit distribution lemma

**Lemma.** Let \(E_n\in\mathcal D'(B_\rho;\mathbb R^3)\) converge to zero in distributions. If \(G_n\) has the compact orthogonal orbit (2), then
\[
\boxed{\langle E_n,G_n\rangle\longrightarrow0.}
\tag{3}
\]
No uniform \(L^1\), \(L^2\), \(L^q\), total-variation, or other norm bound on \(E_n\) is required.

**Proof.** Restrict each component of \(E_n\) to the fixed-support test-function space
\[
\mathcal D_K=\{\varphi\in C^\infty(\mathbb R^3):\operatorname{supp}\varphi\subset K\}.
\]
This is a Fréchet space and hence barrelled. Distributional convergence implies pointwise boundedness of the family \(E_n|_{\mathcal D_K}\). The Banach–Steinhaus theorem therefore makes this family equicontinuous. Equivalently, there are an integer \(m\) and a constant \(C\), independent of \(n\), such that
\[
|\langle E_n,\varphi\rangle|
\le C\,p_m(\varphi),\qquad
p_m(\varphi)=\max_{|\alpha|\le m}
\|\partial^\alpha\varphi\|_{L^\infty},
\tag{4}
\]
for every test field supported in \(K\). For vector fields, apply this componentwise and enlarge \(C\).

The map
\[
R\longmapsto \big[y\mapsto R G_0(R^{-1}y)\big]
\]
is continuous from compact \(O(3)\) into \(\mathcal D_K\). Its image
\(\mathcal G\) is therefore compact in \(\mathcal D_K\), and in particular totally bounded for the seminorm \(p_m\).

Fix \(\varepsilon>0\). Choose a finite \(p_m\)-net
\(G^{(1)},\ldots,G^{(N)}\in\mathcal G\) with radius
\(\varepsilon/(2C)\) (the case \(C=0\) is immediate). Pointwise distributional convergence gives an \(n_0\) such that
\[
|\langle E_n,G^{(j)}\rangle|<\varepsilon/2
\quad(n\ge n_0,\ 1\le j\le N).
\]
For any \(G\in\mathcal G\), choose a net point with
\(p_m(G-G^{(j)})<\varepsilon/(2C)\). By (4),
\[
|\langle E_n,G\rangle|
\le |\langle E_n,G^{(j)}\rangle|
  +C p_m(G-G^{(j)})<\varepsilon.
\]
Thus convergence is uniform over the entire compact orbit:
\[
\sup_{G\in\mathcal G}|\langle E_n,G\rangle|\to0.
\]
In particular (3) holds for the full sequence, not merely a subsequence. \(\square\)

The compactness is essential: distributional convergence alone does not control arbitrary, unboundedly varying test functions. Here the test fields lie in a compact subset of the fixed-support test-function space, and Banach–Steinhaus supplies the common finite-order bound.

## 3. Projection forces gradient blowup

Distributional integration by parts gives
\[
\begin{aligned}
\langle\nabla U_n,\Phi_n\rangle
&=\langle\nabla W_n,\chi\nabla W_n\rangle
 +\langle\nabla E_n,\chi\nabla W_n\rangle\\
&=A-\langle E_n,G_n\rangle.
\end{aligned}
\tag{5}
\]
By (3), the defect tends to zero. Hence, for all sufficiently large \(n\),
\[
\|\nabla U_n\|_{L^2(B_\rho)}
\ge\frac{|A-\langle E_n,G_n\rangle|}{B}
\ge\frac{A}{2B}.
\]
Using (1),
\[
\boxed{
\|\nabla u(t_n)\|_{L^2(B_{\rho\sqrt{\tau_n}})}
\ge\frac{A}{2B}\tau_n^{-1/4}\to\infty,
}
\]
where \(\tau_n=Te^{-s_n}\) and \(t_n=T-\tau_n\).

If \(u\) extended as a \(C^1\) field to a spacetime neighborhood of \((T,0)\), then \(|\nabla u|\le M\) there and
\[
\|\nabla u(t_n)\|_{L^2(B_{\rho\sqrt{\tau_n}})}
\le M|B_\rho|^{1/2}\tau_n^{3/4}\to0,
\]
a contradiction. Thus the stated hypotheses force loss of classical regularity at or before \(T\).

## 4. What improved, and what did not

Compared with the weak-local-\(L^2\) criterion, the new hypothesis is only
\[
E_n\to0\quad\text{in }\mathcal D'(B_\rho).
\]
The uniform local \(L^2\) bound used to upgrade distributional convergence to weak \(L^2\) convergence is unnecessary. Neither a local \(L^1\) bound nor a measure total-variation bound is needed.

The improvement is functional-analytic: it exploits the compact orbit of the profile-generated test fields in \(\mathcal D_K\). It does **not** establish that the localization theorem supplies distributional convergence of the actual rescaled error, construct the recurrent profile, validate its numerical certificate, or prove unforced smooth-data blowup.

## 5. Exact remaining obligations

1. Verify a nonzero smooth recurrent profile and a radial cutoff with \(A>0\).
2. Verify the profile's fixed orthogonal relative-periodicity relation and the induced transformation (2).
3. Prove distributional convergence of the actual rescaled velocity error on the fixed similarity ball.
4. Verify that the reconstructed physical field solves the exact unforced equations and has admissible smooth, divergence-free, finite-energy initial data.
5. Independently audit the profile existence theorem, localization, pressure, tail, and numerical-certificate steps.

**Conclusion.** For a smooth nonzero profile with a compact orthogonal symmetry orbit, distributional convergence of the rescaled velocity error alone forces the profile projection defect to vanish. This yields the same \(\tau^{-1/4}\) local-gradient blowup lower bound without any uniform local norm bound on the error. The result is a stronger conditional tracking criterion, not an unconditional blowup theorem.
