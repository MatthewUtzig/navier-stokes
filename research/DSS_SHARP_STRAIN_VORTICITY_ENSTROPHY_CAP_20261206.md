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

The pressure-free identity can be justified without assuming pointwise decay of \(\nabla\omega\). Taking curl gives
\[
\partial_s\omega+\omega+\tfrac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega-(\omega\cdot\nabla)W=\nu\Delta\omega.
\]
The hypothesis implies
\[
|\omega(s,y)|\le \sqrt2 C(1+|y|)^{-2},
\qquad
\sup_{s\in[0,P],\,y\in\mathbb R^3}|W(s,y)|<\infty,
\]
where the second bound follows by integrating \(|\nabla W|\) radially from the origin and using smoothness on the compact time interval.

Choose a smooth radial cutoff \(\chi_R(y)=\varphi(|y|/R)^2\), with \(\varphi=1\) on \([0,1]\) and \(\varphi=0\) on \([2,\infty)\). Then
\[
|\nabla\chi_R|\le C_\varphi R^{-1},\qquad
\frac{|\nabla\chi_R|^2}{\chi_R}\le C_\varphi R^{-2}
\]
where \(\chi_R>0\). Testing the vorticity equation against \(\chi_R\omega\) and integrating by parts gives
\[
\begin{aligned}
\frac12\frac{d}{ds}\int\chi_R|\omega|^2
+\frac14\int\chi_R|\omega|^2
+\nu\int\chi_R|\nabla\omega|^2
={}&\int\chi_R\,\omega^TS\omega\\
&+\frac14\int(y\cdot\nabla\chi_R)|\omega|^2
+\frac12\int(W\cdot\nabla\chi_R)|\omega|^2\\
&-\nu\sum_{j=1}^3\int(\partial_j\chi_R)\,\omega\cdot\partial_j\omega.
\end{aligned}
\]
The last term is bounded by
\[
\frac{\nu}{2}\int\chi_R|\nabla\omega|^2
+\frac{C\nu}{R^2}
 \int_{R\le |y|\le2R}|\omega|^2.
\]
The vorticity envelope gives, uniformly in \(s\),
\[
\int_{R\le |y|\le2R}|\omega|^2\,dy=O(R^{-1}).
\]
Also \(|W|\) is uniformly bounded, so the transport cutoff term is \(O(R^{-2})\), the drift cutoff term is \(O(R^{-1})\), and the diffusion cutoff remainder after Young's inequality is \(O(R^{-3})\).

The stretching term is absolutely integrable because
\[
|\omega^TS\omega|
\le 2|S|_F|\Omega|_F^2
\le \frac{4}{3\sqrt3}|\nabla W|_F^3
\le \frac{4C^3}{3\sqrt3}(1+|y|)^{-6}.
\]
Integrate over one period. Orthogonal recurrence and radiality of \(\chi_R\) cancel the time-boundary term. The preceding bounds give a uniform bound on \(\int_0^P\int\chi_R|\nabla\omega|^2\); since \(\chi_R=1\) on \(B_R\), monotone convergence yields \(\nabla\omega\in L^2([0,P]\times\mathbb R^3)\). We can now let \(R\to\infty\): all cutoff errors vanish, and dominated/monotone convergence gives the asserted period-averaged identity.

Thus the first-derivative envelope supplies the needed global \(L^2\) control of \(\nabla\omega\) through a Caccioppoli argument; it does **not** imply the pointwise estimate \(\nabla\omega=O(r^{-3})\), and no such pointwise estimate is used.

The new step here is the sharp pointwise optimization across the symmetric-strain and skew-gradient components, followed by the exact radial integral. It improves the crude estimate \(|\omega|^2\le2|\nabla W|_F^2\) by exploiting the orthogonal decomposition of the full gradient.

This is a one-sided necessary constraint, not a contradiction: the stretching term may be positive and can pay the enstrophy/diffusion cost. Its value is as a certificate rejection test. A rigorous use requires a certified uniform constant \(C\) and outward-rounded lower bounds for the left-hand terms.

It does not establish profile existence, verify the unpublished Alpöge–Buckmaster certificate, transfer the global similarity profile to finite-energy physical data, or prove finite-time blow-up.
