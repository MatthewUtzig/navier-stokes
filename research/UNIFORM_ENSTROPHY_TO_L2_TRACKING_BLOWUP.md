# Quantitative DSS profile nondegeneracy closes the L2 tracking gap

**Date:** 2026-12-05  
**Status:** Conditional analytic result. This note does not establish existence of the candidate profile or verify its numerical certificate.

**Context:** The merged profile-tracking audit (PR #96) correctly observes that continuity, periodicity, and nontriviality do not by themselves imply a positive minimum of a periodic norm. The merged tracking lemma (PR #99) shows how a positive profile-gradient floor converts L2 tracking into full-limit gradient blowup. The result below supplies such a floor from the profile equation and its decay class.

## 1. Profile class and statement

Let \(\nu>0\). Suppose \(W:\mathbb R_s\times\mathbb R^3_y\to\mathbb R^3\) is a nonzero smooth divergence-free solution of the backward discretely self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]

Assume there are \(S_0>0\) and \(Q\in O(3)\) such that
\[
W(s+S_0,y)=QW(s,Q^{-1}y).
\]
Assume uniform spatial decay sufficient for the integrations below; a convenient sufficient class is
\[
|\nabla^j W(s,y)|\le C_j(1+|y|)^{-1-j},
\quad j=0,1,2,
\qquad
|\nabla q(s,y)|\le C_q(1+|y|)^{-3},
\]
with the pressure normalized to have \(q=O((1+|y|)^{-2})\). Assume also enough time regularity for \(s\mapsto\|\nabla W(s)\|_2^2\) to be \(C^1\). The profile equation and the stated bounds give the corresponding cutoff estimates.

Define
\[
X(s)=\|\nabla W(s)\|_{L^2(\mathbb R^3)},\qquad
Y(s)=\|\Delta W(s)\|_{L^2(\mathbb R^3)},\qquad
G(s)=X(s)^2.
\]

**Theorem (uniform profile-gradient floor).** Under these hypotheses,
\[
\boxed{\inf_{s\in\mathbb R}X(s)\ \ge\
X_*:=3\sqrt6\,\pi\,\nu^{3/4}.}
\]
The constant is an explicit lower bound from the scalar sharp Sobolev inequality and the trace-free matrix inequality; it is not claimed to be optimal for the constrained profile class.

## 2. Pointwise profile enstrophy identity

Set
\[
N(s)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
Taking the L2 inner product of the profile equation with \(-\Delta W\), integrating by parts, and using incompressibility gives
\[
\boxed{\frac12G'(s)+\nu Y(s)^2+N(s)+\frac14G(s)=0.}\tag{2.1}
\]

The coefficient \(1/4\) comes from the similarity drift:
\[
\begin{aligned}
&\int\left(\frac12y\cdot\nabla W+\frac12W\right)\cdot(-\Delta W)\,dy\\
&=\int\left(\frac12y\cdot\nabla\nabla W+\nabla W\right):\nabla W\,dy\\
&=-\frac34\|\nabla W\|_2^2+\|\nabla W\|_2^2
=\frac14G.
\end{aligned}
\]
The pressure term vanishes after integration by parts because \(\nabla\cdot W=0\). The stated polynomial tails make the cutoff boundary terms vanish: the cubic-gradient flux is \(O(R^{-3})\) after integration over a sphere of radius \(R\), and the drift, pressure, and time-derivative cutoff errors also tend to zero. Thus (2.1) is an identity at each similarity time, not merely a period average.

## 3. Betchov identity and cubic-strain estimate

Let
\[
A=\nabla W,\qquad S=\frac12(A+A^T),\qquad
\Omega=\nabla\times W.
\]
For a decaying divergence-free field, the integrated Betchov identity is
\[
\int_{\mathbb R^3}\operatorname{tr}(A^3)\,dy=0.
\]
One useful divergence representation is
\[
\operatorname{tr}(A^3)
=\partial_j\left(W_iA_{jk}A_{ki}
-\frac12W_j\operatorname{tr}(A^2)\right).
\]
The flux is \(O(|y|^{-5})\), so its spherical integral tends to zero. Since \(A=S+K\), with \(K=(A-A^T)/2\) and
\[
K^2=\frac14(\Omega\otimes\Omega-|\Omega|^2I),
\]
we obtain
\[
\int\operatorname{tr}(S^3)\,dy
=-\frac34\int\Omega\cdot S\Omega\,dy.
\]
The usual vorticity enstrophy identity gives
\[
N=-\int\Omega\cdot S\Omega\,dy,
\]
and hence
\[
N=\frac43\int\operatorname{tr}(S^3)\,dy.\tag{3.1}
\]

For every symmetric trace-free \(3\times3\) matrix,
\[
|\operatorname{tr}(S^3)|\le\frac1{\sqrt6}|S|_F^3.
\]
The sharp scalar Sobolev inequality on \(\mathbb R^3\), together with Kato's inequality, is
\[
\|S\|_6\le C_S\|\nabla S\|_2,
\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Incompressibility and integration by parts give
\[
\|S\|_2^2=\frac12X^2,\qquad
\|\nabla S\|_2^2=\frac12Y^2.
\]
Interpolating \(L^3\) between \(L^2\) and \(L^6\), then using (3.1), yields
\[
\begin{aligned}
|N|
&\le\frac4{3\sqrt6}\|S\|_3^3\\
&\le\frac{C_S^{3/2}}{3\sqrt3}X^{3/2}Y^{3/2}\\
&=C_{\rm str}X^{3/2}Y^{3/2},
\end{aligned}
\]
where
\[
C_{\rm str}=\frac{2}{3^{9/4}\pi}.\tag{3.2}
\]

## 4. Differential barrier and explicit constant

If \(X>0\), then \(Y>0\); otherwise \(\Delta W=0\) and \(\nabla W\in L^2\) would force \(\nabla W=0\). Put \(r=Y/X\). Then
\[
\frac{\nu Y^2+\frac14X^2}{X^{3/2}Y^{3/2}}
=\frac1X\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]
The one-variable minimum is
\[
\inf_{r>0}\left(\nu r^{1/2}+\frac14r^{-3/2}\right)
=\left(\frac{4\nu}{3}\right)^{3/4},
\]
attained at \(r=\sqrt{3/(4\nu)}\). For an exact algebraic check, set \(z=\nu^{1/4}r^{1/2}\) and \(w=z^4\); the required inequality is equivalent to
\[
27(4w+1)^4-16384w^3
=(4w-3)^2(432w^2+56w+3)\ge0.
\]

Consequently, if
\[
X<X_*:=C_{\rm str}^{-1}\left(\frac{4\nu}{3}\right)^{3/4},
\]
then (3.2) implies
\[
|N|<\nu Y^2+\frac14X^2.
\]
Equation (2.1) therefore gives
\[
G'(s)<0\qquad\text{whenever }0<G(s)<X_*^2.\tag{4.1}
\]
Substituting \(C_{\rm str}=2/(3^{9/4}\pi)\) gives
\[
X_*=3\sqrt6\,\pi\,\nu^{3/4}.
\]

It remains to use periodicity correctly. The orthogonal similarity-periodicity makes \(G\) a nonnegative \(C^1\), \(S_0\)-periodic function. A nonnegative periodic \(C^1\) function satisfying (4.1) is either identically zero or is everywhere at least \(X_*^2\): if its positive minimum were below \(X_*^2\), the derivative would vanish at a minimum, contradicting (4.1); if it had a zero and a positive value, a connected component of \(\{G>0\}\) would have a left endpoint with value zero, but (4.1) makes \(G\) strictly decreasing immediately to the right of that endpoint, which is impossible. Finally, \(G\equiv0\) means \(W\) is spatially constant, and the decay forces \(W\equiv0\), contrary to the nonzero-profile hypothesis. Hence \(G(s)\ge X_*^2\) for every \(s\).

This proves the theorem without assuming that nontriviality at one phase automatically implies nonvanishing at every phase.

## 5. Closing the whole-space L2 tracking implication

Let \(\tau=T-t\), \(s=\log(T/\tau)\), and
\[
u_*(t,x)=\tau^{-1/2}W\left(s,\frac{x}{\sqrt\tau}\right).
\]
The similarity scaling is
\[
\|\nabla_xu_*(t)\|_2=\tau^{-1/4}X(s).
\]
Suppose an exact physical solution \(u\) satisfies the paper-matched global gradient tracking estimate
\[
\|\nabla_x(u(t)-u_*(t))\|_2
\le C\tau^{\kappa-1/4},
\qquad \kappa>0.
\]
Equivalently, the rescaled error obeys
\[
\|\nabla_y(U(s)-W(s))\|_2\le C\tau^\kappa.
\]
The reverse triangle inequality and the theorem give
\[
\begin{aligned}
\|\nabla_xu(t)\|_2
&\ge\tau^{-1/4}\big(X(s)-C\tau^\kappa\big)\\
&\ge\tau^{-1/4}\big(X_*-C\tau^\kappa\big).
\end{aligned}
\]
For all sufficiently small \(\tau\),
\[
\boxed{\|\nabla_xu(t)\|_2\ge\frac{X_*}{2}(T-t)^{-1/4}.}
\]
Thus, **conditional on existence of the exact profile and validity of the stated global L2 tracking estimate**, the gradient norm diverges at every sufficiently late time, not merely along a sequence of times.

## 6. Fixed-ball version for a periodic-domain localization estimate

Suppose instead the available tracking estimate is local on a fixed physical ball \(B_\rho\):
\[
\|\nabla_x(u_{\rm per}(t)-u_*(t))\|_{L^2(B_\rho)}
\le C\tau^{\kappa-1/4}.
\]
Under \(|\nabla W(s,y)|\le C_1(1+|y|)^{-2}\), for \(R\ge1\),
\[
\int_{|y|>R}|\nabla W(s,y)|^2\,dy
\le4\pi C_1^2\int_R^\infty r^2(1+r)^{-4}\,dr
\le\frac{4\pi C_1^2}{R}.
\]
Choose
\[
R_0\ge\max\left(1,\frac{16\pi C_1^2}{X_*^2}\right).
\]
Then for \(R\ge R_0\), the tail norm is at most \(X_*/2\), so
\[
\|\nabla W(s)\|_{L^2(B_R)}\ge\frac{\sqrt3}{2}X_*.
\]
The rescaled ball has radius \(R=\rho/\sqrt\tau\), which eventually exceeds \(R_0\). Rescaling the local tracking error therefore yields
\[
\|\nabla_xu_{\rm per}(t)\|_{L^2(B_\rho)}
\ge\tau^{-1/4}\left(\frac{\sqrt3}{2}X_*-C\tau^\kappa\right)
\ge\frac{\sqrt3}{4}X_*(T-t)^{-1/4}
\]
for all sufficiently late times. This gives the corresponding local blowup conclusion on the torus, conditional on the local tracking estimate.

## 7. Scope and remaining proof obligations

This result closes a specific logical gap: periodicity and nontriviality alone do not imply a positive minimum, but the profile enstrophy equation supplies an explicit uniform lower bound.

It does **not** establish:
- Existence of the nonzero discretely self-similar profile.
- The missing computer-assisted numerical certificate.
- The validity of every interval-arithmetic estimate in the candidate construction.
- The profile-to-solution stability theorem or its localization estimates.

Those remain independent proof obligations. The conclusion is conditional on the exact profile satisfying the stated decay and regularity class and on the relevant L2 tracking estimate. The coefficient \(X_*\) is a verified lower bound, not a prediction of the actual profile norm.

For \(\nu=1\), \(X_*=3\sqrt6\pi\), approximately \(23.1\). This is compatible with the paper's reported approximate-profile gradient norm of order \(10^4\); the bound does not by itself validate the approximate profile or certificate.
