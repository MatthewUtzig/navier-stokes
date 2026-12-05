# Cutoff closure of the period-averaged enstrophy identity

**Status:** rigorous conditional lemma; matching the stated decay bounds to the published profile class remains a separate audit obligation.

This note complements the period-averaged self-similar enstrophy balance and weighted-strain threshold. Its purpose is to justify the integrations by parts with radial cutoffs when the similarity velocity has a critical \(O(|y|^{-1})\) tail. Such a velocity need not belong to \(L^2(\mathbb R^3)\), while its vorticity can still belong to \(H^1\).

## 1. Profile equation

Consider a smooth divergence-free solution of the backward similarity equation
\[
\partial_s U+\frac12(y\cdot\nabla)U+\frac12U+(U\cdot\nabla)U+\nabla P
=\nu\Delta U,\qquad \nabla\cdot U=0.
\]
Write \(\Omega=\nabla\times U\) and \(S(U)=\frac12(\nabla U+\nabla U^\mathsf T)\). Taking curl gives
\[
\partial_s\Omega+\frac12(y\cdot\nabla)\Omega+\Omega
 +(U\cdot\nabla)\Omega-(\Omega\cdot\nabla)U
=\nu\Delta\Omega. \tag{1}
\]

Assume discrete self-similarity over a period \(T>0\), up to an orthogonal map \(Q\):
\[
U(y,s+T)=Q\,U(Q^\mathsf T y,s).
\]
The vorticity transforms by an orthogonal action (with a possible determinant sign), so its Euclidean norm and the norm of its gradient are invariant. A radial cutoff is also invariant under \(Q\).

## 2. Exact local cutoff identity

Choose a smooth radial \(\eta\) with \(\eta(r)=1\) for \(r\le1\), \(\eta(r)=0\) for \(r\ge2\), and \(0\le\eta\le1\). Set
\[
\phi_R(y)=\eta(|y|/R)^2,\qquad A_R=\{R\le |y|\le2R\}.
\]
There is a constant \(C_\phi\), independent of \(R\), such that
\[
\|\nabla\phi_R\|_\infty\le C_\phi/R,\qquad
\|y\cdot\nabla\phi_R\|_\infty\le C_\phi.
\]

Multiplying (1) by \(\phi_R\Omega\), integrating over space, and integrating by parts gives
\[
\begin{aligned}
\frac12\frac{d}{ds}\int\phi_R|\Omega|^2
+\frac14\int\phi_R|\Omega|^2
+\nu\int\phi_R|\nabla\Omega|^2
&=\int\phi_R\,\Omega\cdot S(U)\Omega+B_R(s),\\
B_R(s)
&=\frac14\int(y\cdot\nabla\phi_R)|\Omega|^2
+\frac12\int(U\cdot\nabla\phi_R)|\Omega|^2\\
&\quad-\nu\sum_{i,j}\int(\partial_j\phi_R)\Omega_i(\partial_j\Omega_i).
\end{aligned} \tag{2}
\]
The coefficient \(1/4\) is the combination of the linear similarity drift and the vorticity scaling term in three dimensions. The antisymmetric part of \(\nabla U\) drops from the stretching contraction, so \(\Omega\cdot\nabla U\,\Omega=\Omega\cdot S(U)\Omega\).

## 3. Critical-tail closure

Suppose, uniformly for \(s\in[0,T]\) and \(|y|\ge1\),
\[
|U(y,s)|\le C_U|y|^{-1},\quad
|\nabla U(y,s)|\le C_1|y|^{-2},\quad
|\nabla^2U(y,s)|\le C_2|y|^{-3}. \tag{3}
\]
Then
\[
|\Omega|\le C_\Omega |y|^{-2},\qquad
|\nabla\Omega|\le C_{\nabla\Omega}|y|^{-3}
\]
for constants determined by \(C_1,C_2\). Direct radial integration gives
\[
\begin{aligned}
\int_{A_R}|\Omega|^2&\le 2\pi C_\Omega^2 R^{-1},\\
\int_{A_R}|U||\Omega|^2&\le \frac{3\pi}{2}C_UC_\Omega^2R^{-2},\\
\int_{A_R}|\nabla\Omega||\Omega|
&\le \frac{3\pi}{2}C_{\nabla\Omega}C_\Omega R^{-2}.
\end{aligned}
\]
Consequently the three terms in \(B_R\) satisfy
\[
\begin{aligned}
|B_R^{\rm drift}|&\le \frac{\pi C_\phi C_\Omega^2}{2R},\\
|B_R^{\rm transport}|&\le
\frac{3\pi C_\phi C_UC_\Omega^2}{4R^3},\\
|B_R^{\rm diffusion}|&\le
\frac{3\pi\nu C_\phi C_{\nabla\Omega}C_\Omega}{2R^3}.
\end{aligned} \tag{4}
\]
The tails of the principal integrals also vanish:
\[
\int_{|y|>R}|\Omega|^2\le4\pi C_\Omega^2R^{-1},\quad
\int_{|y|>R}|\nabla\Omega|^2
\le\frac{4\pi}{3}C_{\nabla\Omega}^2R^{-3},
\]
and
\[
\int_{|y|>R}|\nabla U|\,|\Omega|^2
\le\frac{4\pi}{3}C_1C_\Omega^2R^{-3}.
\]
All estimates are uniform in \(s\). Since \(\phi_R\) is radial, discrete self-similarity implies
\[
\int\phi_R|\Omega(y,T)|^2dy=\int\phi_R|\Omega(y,0)|^2dy.
\]
Integrating (2) over one period therefore removes the time-boundary term. Letting \(R\to\infty\) and using (4) yields the rigorous period-averaged identity
\[
\boxed{
\int_0^T\!\!\int_{\mathbb R^3}\Omega\cdot S(U)\Omega\,dy\,ds
=\frac14\int_0^T\|\Omega(s)\|_2^2ds
+\nu\int_0^T\|\nabla\Omega(s)\|_2^2ds.} \tag{5}
\]

In particular, the weighted stretching must supply both the similarity-drift contribution and viscous enstrophy dissipation. This is a necessary condition on a nonzero profile, not a construction of one.

## 4. Why the critical velocity tail is not an energy argument

The bound \(U=O(|y|^{-1})\) does not imply \(U\in L^2(\mathbb R^3)\). If its leading \(r^{-1}\) angular mode is nonzero in \(L^2(\mathbb S^2)\), the truncated kinetic energy grows linearly in \(R\). By contrast, (3) gives \(\Omega=O(r^{-2})\) and \(\nabla\Omega=O(r^{-3})\), so both are square-integrable. Thus the enstrophy identity can be justified even when the similarity profile's kinetic energy is not finite.

## 5. General power-law criterion

For a general tail model
\[
|U|=O(r^{-\alpha}),\quad |\Omega|=O(r^{-\beta}),\quad
|\nabla\Omega|=O(r^{-\gamma}),\quad |\nabla U|=O(r^{-\delta}),
\]
the radial cutoff errors have powers
\[
\begin{array}{c|c}
\text{quantity}&\text{power of }R\\ \hline
\text{drift boundary}&3-2\beta\\
\text{transport boundary}&2-\alpha-2\beta\\
\text{diffusion boundary}&2-\beta-\gamma\\
\text{stretching tail}&3-2\beta-\delta\\
\text{vorticity }L^2\text{ tail}&3-2\beta\\
\text{gradient-vorticity }L^2\text{ tail}&3-2\gamma
\end{array}
\]
A sufficient strict closure criterion is
\[
\beta>\frac32,\quad \gamma>\frac32,\quad
\alpha+2\beta>2,\quad \beta+\gamma>2,\quad 2\beta+\delta>3.
\]
For the critical candidate scaling \((\alpha,\beta,\gamma,\delta)=(1,2,3,2)\), the error powers are \((-1,-3,-3,-3)\). The companion exact-rational script checks these exponents and the borderline failures without floating-point arithmetic.

## 6. Remaining audit obligations

1. Match the exact decay and derivative hypotheses in the published discretely self-similar profile theorem to (3); do not infer derivative decay from a velocity bound alone.
2. Check that the paper's period/orthogonal-map convention gives the radial-cutoff endpoint identity used above.
3. Compare (5) term-by-term with the existing periodic enstrophy balance and weighted-strain threshold; avoid counting the same identity twice.
4. The lemma neither verifies the missing numerical certificate nor proves or refutes the announced blow-up theorem. Its contribution is to make the enstrophy integration-by-parts step explicit under a critical velocity tail.
