# Physical-space local L3 divergence along DSS recurrence

**Date:** 2026-12-05 23:55 UTC
**Status:** Conditional analytic corollary; no certificate/profile existence claim.

## 1. Purpose

Make the terminal-time implication of the phasewise profile-tail result explicit in physical variables. This isolates the exact compact set and time sequence needed to rule out a smooth continuation through the terminal spacetime point.

## 2. Hypotheses

Let \(W(s,y)\) be a backward discretely self-similar profile with period \(P>0\), up to an orthogonal transformation \(Q\), so that
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume there exists a nonempty open phase interval \(I\subset(0,P)\) such that, for each \(s\in I\),
\[
\int_{\mathbb R^3}|W(s,y)|^3\,dy=\infty.
\]
This is the phasewise conclusion established conditionally in
\`DSS_PHASEWISE_L3_DIVERGENCE_FROM_POSITIVE_TRACE_20261205.md\`.
Assume the physical reconstruction
\[
u(t,x)=\tau^{-1/2}W(s,x/\sqrt{\tau}),\quad
\tau=T-t,\quad s=\log(T/\tau)
\]
is a classical solution for every \(t<T\), as in the weak-DSS Serrin bridge audit.

## 3. Exact local norm identity

For every fixed \(A>0\), changing variables \(x=\sqrt{\tau}\,y\) gives
\[
\begin{aligned}
\int_{B_A}|u(t,x)|^3\,dx
&=\int_{B_{A/\sqrt{\tau}}}
\tau^{-3/2}|W(s,y)|^3\tau^{3/2}\,dy\\
&=\int_{B_{A/\sqrt{\tau}}}|W(s,y)|^3\,dy.
\end{aligned}
\]
The \(L^3\) norm is exactly scale invariant; there is no residual power of \(\tau\).

## 4. Terminal sequence and divergence

Fix any \(s_0\in I\) and define
\[
s_n=s_0+nP,\qquad
\tau_n=T e^{-s_n},\qquad
t_n=T-\tau_n.
\]
Then \(t_n\uparrow T\). DSS recurrence and orthogonality of \(Q\) imply
\[
\|W(s_n)\|_{L^3(B_R)}
=\|W(s_0)\|_{L^3(B_R)}
\]
for every centered ball \(B_R\), since \(Q\) preserves the ball and Euclidean norm.

For a fixed physical ball \(B_A\), its similarity radius is
\[
R_n=A/\sqrt{\tau_n}
=\frac{A}{\sqrt T}e^{(s_0+nP)/2}\longrightarrow\infty.
\]
Because \(W(s_0)\notin L^3(\mathbb R^3)\), monotone convergence gives
\[
\int_{B_{R_n}}|W(s_0,y)|^3\,dy\longrightarrow\infty.
\]
Combining these identities,
\[
\boxed{\|u(t_n)\|_{L^3(B_A)}\longrightarrow\infty
\quad\text{for every }A>0.}
\]
Thus the local critical norm diverges along the explicit geometric sequence \(t_n\), not merely along an unspecified sequence of similarity phases.

## 5. Consequence and logical boundary

If \(u\) admitted a smooth extension to a spacetime neighborhood of \((T,0)\), then on a smaller compact cylinder \([T-\epsilon,T+\epsilon]\times\overline{B_A}\), continuity would bound \(|u|\), and hence \(\|u(t)\|_{L^3(B_A)}\) uniformly. This contradicts the displayed divergence.

Therefore, under the stated profile-tail and classical-reconstruction hypotheses, the reconstructed solution cannot extend smoothly through \((T,0)\).

This is a local terminal-time singularity statement for the reconstructed profile solution. It does **not** by itself establish a Clay-class blow-up from finite-energy smooth initial data: the profile has an infinite \(L^2\) tail, and the separate finite-energy cutoff/stability transfer remains essential. It also does not instantiate the missing numerical certificate or prove existence of \(W\).

## 6. Proof checks

- The exponent cancellation in the local \(L^3\) change of variables is exact: \(-3/2+3/2=0\).
- The geometric radius grows exponentially because \(s_n=s_0+nP\).
- Orthogonal twisting preserves centered balls and the pointwise Euclidean norm.
- Monotone convergence applies to the nonnegative integrand on increasing balls.
- No uniform-in-phase lower bound, quantitative shell density, or \(L^\infty\) estimate is needed for this corollary.

## 7. Next dependency

Keep the following obligations separate:
1. Prove the positive spherical trace and phasewise \(L^3\) tail under the exact profile assumptions.
2. Verify the local suitability/pressure-gauge hypotheses needed for classical regularity on compact intervals before \(T\).
3. Verify the finite-energy cutoff and stability transfer from the infinite-tail profile to admissible smooth data.
4. Instantiate and validate the actual numerical certificate.

**Conclusion:** This closes the explicit physical-time bookkeeping from a fixed bad DSS phase to divergence of the local critical norm on every fixed ball. It is a conditional corollary, not a new unconditional blow-up theorem.
