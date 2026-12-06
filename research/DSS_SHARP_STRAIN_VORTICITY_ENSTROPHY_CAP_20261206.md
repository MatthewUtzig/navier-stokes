# Sharp strain–vorticity cap for critical DSS profiles

**Date:** 2026-12-06  
**Status:** conditional necessary estimate; exact-rational algebraic regression. Not a profile construction or blow-up theorem.

## Theorem

Let \(W\) be a smooth divergence-free solution of
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W
\]
on \([0,P]\times\mathbb R^3\), recurrent up to an orthogonal isometry at period \(P\). Assume the critical derivative bound
\[
|\nabla W(s,y)|_F\le C(1+|y|)^{-2}
\]
uniformly in \(s,y\), where \(|\cdot|_F\) is the Frobenius norm.

The pressure-free period-averaged enstrophy identity gives
\[
\operatorname{Avg}_s\int (\omega\cdot\nabla)W\cdot\omega
=\nu\operatorname{Avg}_s\|\nabla\omega\|_2^2
 +\tfrac14\operatorname{Avg}_s\|\omega\|_2^2.
\]
Writing \(A=\nabla W=S+\Omega\), with \(S=(A+A^T)/2\) and \(\Omega=(A-A^T)/2\), we have \(|\omega|^2=2|\Omega|_F^2\) and
\[
(\omega\cdot\nabla)W\cdot\omega
=\omega^TS\omega
\le 2|S|_F|\Omega|_F^2.
\]
For nonnegative \(a,b\), the sharp algebraic inequality
\[
2\sqrt a\,b\le \frac{4}{3\sqrt3}(a+b)^{3/2}
\]
holds, with equality when \(a=b/2\). Taking \(a=|S|_F^2\), \(b=|\Omega|_F^2\) therefore yields
\[
(\omega\cdot\nabla)W\cdot\omega
\le \frac{4}{3\sqrt3}|\nabla W|_F^3
\le \frac{4C^3}{3\sqrt3}(1+|y|)^{-6}.
\]
Since
\[
\int_{\mathbb R^3}(1+|y|)^{-6}\,dy
=4\pi B(3,3)=\frac{2\pi}{15},
\]
we obtain the explicit necessary bound
\[
\boxed{
\nu\operatorname{Avg}_s\|\nabla\omega\|_2^2
+\frac14\operatorname{Avg}_s\|\omega\|_2^2
\le \frac{8\pi}{45\sqrt3}C^3.}
\]

In particular, any certified candidate profile with a lower enclosure for either nonnegative term that exceeds the right-hand side is impossible under the stated uniform gradient envelope.

## Proof notes and scope

The pressure-free identity follows by taking curl, pairing with \(\omega\) on \([0,P]\times B_R\), using orthogonal recurrence to cancel the time boundary term, and passing \(R\to\infty\). The stated decay gives \(\omega=O(r^{-2})\), \(\nabla\omega=O(r^{-3})\); the drift, transport, and diffusion boundary terms vanish. The resulting identity is the one recorded in the accompanying critical-profile enstrophy analysis.

The new step here is the sharp pointwise optimization across the symmetric-strain and skew-gradient components, followed by the exact radial integral. It improves the crude estimate \(|\omega|^2\le2|\nabla W|_F^2\) by exploiting the orthogonal decomposition of the full gradient.

This is a one-sided necessary constraint, not a contradiction: the stretching term may be positive and can pay the enstrophy/diffusion cost. Its value is as a certificate rejection test. A rigorous use requires a certified uniform constant \(C\) and outward-rounded lower bounds for the left-hand terms.

It does not establish profile existence, verify the unpublished Alpöge–Buckmaster certificate, transfer the global similarity profile to finite-energy physical data, or prove finite-time blow-up.
