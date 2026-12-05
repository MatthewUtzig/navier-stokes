# Velocity-only weak tracking is sufficient for DSS blowup

**Date:** 2026-12-05
**Status:** exact conditional criterion; no profile or Navier–Stokes solution is constructed here.

## 1. Setup and local similarity scaling

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U(s,y)=W(s,y)+E(s,y).
\]
Then
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y),
\qquad
\|\nabla_xu(t)\|_{L^2(B_{\rho\sqrt{\tau}})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_\rho)}.
\]
The goal is to force a positive lower bound on the rescaled local gradient using much less than strong or weak convergence of \(\nabla E\).

## 2. Relative-periodic profile and radial cutoff

Assume
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3),
\]
and \(W\) is smooth and nonzero. Choose a phase \(s_*\) and a smooth radial cutoff
\[
\chi\in C_c^\infty(B_\rho),\qquad 0\le\chi\le1,
\]
such that
\[
A:=\int_{B_\rho}\chi(y)|\nabla W(s_*,y)|^2\,dy>0.
\]
Such a cutoff exists because a nonzero spatially decaying smooth profile cannot have identically zero gradient at every phase. Define
\[
s_n=s_*+nP,\qquad W_n=W(s_n,\cdot).
\]
Radiality of \(\chi\), orthogonality of \(Q\), and the relative-periodicity relation imply that
\[
A_n:=\int\chi|\nabla W_n|^2=A>0,
\qquad
B_n:=\|\chi\nabla W_n\|_{L^2(B_\rho)}=B>0
\]
are independent of \(n\).

Define the compactly supported matrix test field
\[
\Phi_n=\chi\nabla W_n
\]
and its vector divergence
\[
G_n=\operatorname{div}(\chi\nabla W_n),\qquad
(G_n)_i=\sum_{j=1}^3\partial_j(\chi\,\partial_j(W_n)_i).
\]
Smoothness of \(W\) and compact support of \(\chi\) give \(G_n\in L^2(B_\rho;\mathbb R^3)\).

## 3. Integration by parts removes the derivative from the error

Since \(\chi\) is compactly supported in \(B_\rho\), distributional integration by parts gives
\[
\begin{aligned}
\langle\nabla U_n,\Phi_n\rangle
&=\langle\nabla W_n,\chi\nabla W_n\rangle
  +\langle\nabla E_n,\chi\nabla W_n\rangle\\
&=A-\langle E_n,G_n\rangle.
\end{aligned}
\]
There is no boundary term. In particular, no convergence of \(\nabla E_n\) is needed.

**Projection criterion.** If the single scalar defect
\[
d_n:=\langle E_n,G_n\rangle_{L^2(B_\rho)}
\longrightarrow0
\]
along a sequence \(n_k\to\infty\), then
\[
\|\nabla U_{n_k}\|_{L^2(B_\rho)}
\ge
\frac{|\langle\nabla U_{n_k},\Phi_{n_k}\rangle|}{\|\Phi_{n_k}\|_2}
=\frac{|A-d_{n_k}|}{B}
\ge\frac{A}{2B}
\]
for all sufficiently large \(k\). Consequently,
\[
\boxed{
\|\nabla u(t_{n_k})\|_{L^2(B_{\rho\sqrt{\tau_{n_k}}})}
\ge \frac{A}{2B}\tau_{n_k}^{-1/4}
\longrightarrow\infty,
}
\]
where \(\tau_{n_k}=Te^{-s_{n_k}}\) and \(t_{n_k}=T-\tau_{n_k}\).

The entire tracking requirement has therefore been reduced to one scalar pairing of the velocity error against a smooth compactly supported test field.

## 4. Weak \(L^2\) convergence of velocity error is sufficient

The relative-periodicity relation and radial cutoff imply
\[
G_n(y)=Q^nG_0(Q^{-n}y).
\]
Thus the test fields \(G_n\) lie in the orbit of \(G_0\) under the orthogonal-group action on \(L^2(B_\rho)\). This orbit is compact because \(O(3)\) is compact and its action is strongly continuous.

Suppose
\[
E_n\rightharpoonup0
\quad\text{weakly in }L^2(B_\rho).
\]
The sequence is norm-bounded. Choose a subsequence \(n_k\) for which \(G_{n_k}\to G_\infty\) strongly in \(L^2(B_\rho)\). Then
\[
\begin{aligned}
d_{n_k}
&=\langle E_{n_k},G_\infty\rangle
 +\langle E_{n_k},G_{n_k}-G_\infty\rangle\\
&\longrightarrow0.
\end{aligned}
\]
The first term tends to zero by weak convergence; the second tends to zero by boundedness times strong convergence. The projection criterion proves blowup along this subsequence.

For an exactly periodic profile (\(Q=I\)), \(G_n=G_0\) is fixed, so weak \(L^2\) convergence gives \(d_n\to0\) along the full recurrent sequence.

If \(Q\) has finite order \(m\), then \(Q^{mk}=I\); restricting to \(n=mk\) also makes \(G_n=G_0\), again avoiding subsequence compactness.

## 5. Distributional convergence plus an \(L^2\) bound suffices

A useful weaker sufficient condition is
\[
\sup_n\|E_n\|_{L^2(B_\rho)}<\infty,
\qquad
E_n\longrightarrow0\quad\text{in }\mathcal D'(B_\rho).
\]
Because \(L^2(B_\rho)\) is reflexive, every subsequence has a weakly convergent subsubsequence. Distributional convergence forces every such weak limit to be zero. Hence the full sequence converges weakly to zero in \(L^2(B_\rho)\), and the preceding result applies.

Thus it is enough to establish local boundedness of the rescaled velocity error and distributional convergence to zero. No strong convergence, no weak convergence of the gradient, and no uniform pointwise estimate on the error gradient is required.

## 6. Exclusion of a classical continuation

If \(u\) extended as a \(C^1\) field to a spacetime neighborhood of \((T,0)\), then \(|\nabla u|\le M\) on a compact cylinder there. Therefore
\[
\|\nabla u(t_{n_k})\|_{L^2(B_{\rho\sqrt{\tau_{n_k}}})}
\le M|B_\rho|^{1/2}\tau_{n_k}^{3/4}
\longrightarrow0,
\]
contradicting the lower bound proportional to \(\tau_{n_k}^{-1/4}\). The solution cannot extend classically through \((T,0)\), and its global gradient \(L^2\) norm has unbounded limsup.

## 7. Scope and proof obligations

1. Verify a nonzero recurrent profile and one radial cutoff with \(A>0\).
2. Verify the fixed orthogonal relative-periodicity map and the induced transformation law for \(G_n\).
3. Prove local \(L^2\)-boundedness and distributional convergence of the rescaled velocity error, or directly prove \(d_n\to0\).
4. Verify that the physical field is an exact unforced Navier–Stokes solution with admissible smooth, divergence-free, finite-energy initial data.

**Conclusion.** Weak local convergence of the rescaled velocity error, together with a local \(L^2\) bound, is sufficient to force finite-time loss of classical regularity for a nonzero recurrent DSS profile. This is weaker than weak convergence of the gradient error. It is a conditional stability criterion, not a profile construction, certificate verification, or unconditional blowup proof.
