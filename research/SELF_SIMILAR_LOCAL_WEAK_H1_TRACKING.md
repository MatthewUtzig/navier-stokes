# Weak local-\dot H^1 tracking is sufficient for DSS blowup

**Date:** 2026-12-05
**Status:** exact conditional criterion; no profile or Navier–Stokes solution is constructed here.

## 1. Similarity variables and local scaling

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U(s,y)=W(s,y)+E(s,y).
\]
Then
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y).
\]
For every fixed \(\rho>0\), the change of variables \(x=\sqrt{\tau}\,y\) gives
\[
\boxed{\|\nabla_xu(t)\|_{L^2(B_{\rho\sqrt{\tau}})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_\rho)}.}
\]
Only local square-integrability of the gradient is needed. The velocity profile itself need not be in \(L^2(\mathbb R^3)\).

## 2. Recurrent profile test fields

Assume a smooth nonzero profile has relative-periodicity
\[
W(s+P,y)=Q\,W(s,Q^{-1}y),\qquad Q\in O(3).
\]
Differentiation gives
\[
\nabla W(s+P,y)=Q(\nabla W)(s,Q^{-1}y)Q^{-1}.
\]
Since centered balls and Lebesgue measure are invariant under \(Q\), and the Frobenius norm is invariant under orthogonal conjugation,
\[
\|\nabla W(s+P)\|_{L^2(B_\rho)}
=\|\nabla W(s)\|_{L^2(B_\rho)}.
\]

Because \(W\) is nonzero and decays spatially, choose a phase \(s_*\) where \(W(s_*,\cdot)\) is not identically zero. Its gradient cannot vanish everywhere: otherwise \(W(s_*,\cdot)\) would be spatially constant, and decay would force it to be zero. Choose \(\rho>0\) large enough that
\[
c_0:=\|\nabla W(s_*)\|_{L^2(B_\rho)}>0.
\]
Set
\[
s_n=s_*+nP,\qquad
\Phi_n(y)=\nabla W(s_n,y)\big|_{B_\rho}.
\]
Then \(\|\Phi_n\|_{L^2(B_\rho)}=c_0\) for every \(n\).

## 3. Minimal profile-aligned projection criterion

Define the scalar tracking defect
\[
d_n=\int_{B_\rho}\nabla E(s_n,y):\Phi_n(y)\,dy.
\]
If
\[
d_n\longrightarrow0,
\]
then
\[
\langle\nabla U(s_n),\Phi_n\rangle
=\|\Phi_n\|_2^2+d_n=c_0^2+d_n.
\]
Cauchy–Schwarz therefore yields
\[
\|\nabla U(s_n)\|_{L^2(B_\rho)}
\ge \frac{|c_0^2+d_n|}{c_0}
\ge \frac{c_0}{2}
\]
for all sufficiently large \(n\). With \(\tau_n=Te^{-s_n}\) and \(t_n=T-\tau_n\), local similarity scaling gives
\[
\boxed{\|\nabla u(t_n)\|_{L^2(B_{\rho\sqrt{\tau_n}})}
\ge \frac{c_0}{2}\tau_n^{-1/4}\longrightarrow\infty.}
\]
This is the minimal scalar condition: full strong or weak convergence of the tracking error is not needed if the single profile-aligned pairing can be controlled directly.

## 4. Weak local-\(L^2\) tracking is sufficient

### Exact periodic case

If \(Q=I\), then \(\Phi_n=\Phi_0\) is fixed. Consequently,
\[
\nabla E(s_n)\rightharpoonup0
\quad\text{weakly in }L^2(B_\rho)
\]
implies \(d_n\to0\), and the criterion above applies.

### Relative-periodic case

For general \(Q\in O(3)\), the fields \(\Phi_n\) lie in the orbit of \(\Phi_0\) under the orthogonal-group action on \(L^2(B_\rho)\). The group \(O(3)\) is compact and this action is strongly continuous. Hence there is a subsequence \(n_k\) and a field \(\Phi_\infty\) such that
\[
\Phi_{n_k}\longrightarrow\Phi_\infty
\quad\text{strongly in }L^2(B_\rho),
\qquad \|\Phi_\infty\|_2=c_0.
\]
If \(\nabla E(s_n)\rightharpoonup0\) weakly in \(L^2(B_\rho)\), the sequence is norm-bounded. Thus
\[
\begin{aligned}
d_{n_k}
&=\langle\nabla E(s_{n_k}),\Phi_\infty\rangle\\
&\quad+\langle\nabla E(s_{n_k}),\Phi_{n_k}-\Phi_\infty\rangle
\longrightarrow0.
\end{aligned}
\]
The first term tends to zero by weak convergence; the second does so by boundedness times strong convergence. The projection criterion then gives blowup along the subsequence \(t_{n_k}\).

An equivalent sufficient condition is weak convergence in the co-rotating frame. Define
\[
\widetilde E_n(z)=Q^{-n}E(s_n,Q^nz).
\]
If \(\nabla\widetilde E_n\rightharpoonup0\) in \(L^2(B_\rho)\), then \(d_n\to0\) against the fixed test field \(\nabla W(s_*)\), without extracting a rotation subsequence.

## 5. Exclusion of a classical continuation

Suppose, for contradiction, that \(u\) extends as a \(C^1\) velocity field to a spacetime neighborhood of \((T,0)\). On a compact cylinder around that point, \(|\nabla u|\le M\). For all sufficiently large \(k\),
\[
\|\nabla u(t_{n_k})\|_{L^2(B_{\rho\sqrt{\tau_{n_k}}})}
\le M|B_\rho|^{1/2}\tau_{n_k}^{3/4}
\longrightarrow0.
\]
This contradicts the lower bound proportional to \(\tau_{n_k}^{-1/4}\). Therefore the solution has no \(C^1\) extension through \((T,0)\). Since the global gradient norm dominates the local one, it also follows that
\[
\limsup_{t\uparrow T}\|\nabla u(t)\|_{L^2(\mathbb R^3)}=\infty.
\]

More generally, for finite \(p\ge2\),
\[
\|\nabla u(t)\|_{L^p(B_{\rho\sqrt{\tau}})}
=\tau^{-1+3/(2p)}
\|\nabla U(s)\|_{L^p(B_\rho)}.
\]
A \(C^1\) extension gives an upper bound of order \(\tau^{3/(2p)}\) on the shrinking ball, exactly one power of \(\tau\) smaller than the similarity-scaled lower bound. For \(p=2\), these exponents are \(-1/4\) and \(+3/4\), respectively.

## 6. Relation to stronger tracking criteria

- Strong local \(L^2\) convergence of \(\nabla E(s_n)\) implies the weak criterion.
- Global \(\dot H^1\) convergence implies strong local \(L^2\) convergence.
- Local \(C^1\) convergence is stronger still.
- The profile-aligned scalar defect is the weakest condition used by the proof.

Thus this criterion strictly relaxes the topology required by pointwise \(C^1\)-tracking arguments while still excluding classical continuation. It does not imply \(L^\infty\) gradient blowup at the \(\tau^{-1}\) rate or divergence of the Beale–Kato–Majda integral.

## 7. Proof obligations and scope

1. Verify the profile's relative-periodicity with one fixed orthogonal map \(Q\).
2. Verify nontrivial local gradient mass at one phase and the resulting recurrence.
3. Prove the profile-aligned defect tends to zero, either directly, by weak local tracking, or in the co-rotating frame.
4. Verify the physical solution has the stated similarity representation and solves the unforced equations.
5. Verify the smooth, divergence-free, finite-energy initial-data construction independently.

**Conclusion.** Weak local-\(L^2\) convergence of the rescaled gradient error along recurrent DSS phases is sufficient for finite-time loss of classical regularity. This is a conditional tracking lemma, not a construction of the DSS profile, not a verification of its numerical certificate, and not an unconditional Navier–Stokes blowup proof.
