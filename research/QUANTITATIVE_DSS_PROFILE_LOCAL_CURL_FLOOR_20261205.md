# Quantitative local curl-energy floor for a nonzero DSS profile

**Date:** 2026-12-05
**Classification:** R1 analytic lemma; measurable-phase selection.
**Target:** strengthen the nonzero-profile-to-local-vorticity step in PR #597.

## 1. Statement on an arbitrary phase window

Let \(W(s,y)\) be a divergence-free DSS profile, periodic in similarity time
up to a fixed spatial rotation. Let \(J\subset\mathbb R\) be any finite
interval of length \(\ell>0\) on which
\[
W\in L^\infty(J;L^6(\mathbb R^3))
\cap L^2(J;W^{1,2}_{\rm loc}(\mathbb R^3)).
\]
Assume
\[
A_J=\int_J\|W(s)\|_6^6\,ds>0,\qquad
M_J=\mathop{\rm ess\,sup}_{s\in J}\|W(s)\|_6.
\]
Let \(C_S\) be any fixed constant in the homogeneous Sobolev inequality
\(\|f\|_6\leq C_S\|\nabla f\|_2\) on \(\mathbb R^3\), and set
\[
C_A=(28\pi/3)^{1/3},\qquad
m_J=(A_J/(2\ell))^{1/6}.
\]
Then there exist a finite radius \(R>0\) and a measurable set
\(E_R\subset J\) such that
\[
|E_R|\geq\frac{A_J}{4M_J^6},\qquad
\|\operatorname{curl}W(s)\|_{L^2(B_{2R})}
\geq\frac{m_J}{2C_S}
\quad\text{for a.e. }s\in E_R.
\tag{1}
\]
Consequently,
\[
\boxed{
\int_{E_R}\int_{B_{2R}}|\operatorname{curl}W|^2\,dy\,ds
\geq
E_J:=\frac{A_J^{4/3}}
{16\,2^{1/3}C_S^2\ell^{1/3}M_J^6}>0.}
\tag{2}
\]
The radius \(R\) depends on the spatial tail of \(W\); no uniform radius
independent of the profile is asserted.

## 2. A local div-curl Sobolev inequality

Choose a radial Lipschitz cutoff \(\eta_R\) with
\[
0\leq\eta_R\leq1,\quad \eta_R=1\text{ on }B_R,\quad
\operatorname{supp}\eta_R\subset B_{2R},\quad
|\nabla\eta_R|\leq R^{-1}.
\]
For a.e. phase \(s\), set \(F=\eta_R W(s)\in H^1_0(B_{2R})\). The whole-space
div-curl identity for compactly supported vector fields gives
\[
\|\nabla F\|_2^2=\|\operatorname{curl}F\|_2^2+\|\nabla\cdot F\|_2^2.
\tag{3}
\]
Since \(\nabla\cdot W=0\),
\[
\operatorname{curl}F=\eta_R\operatorname{curl}W+\nabla\eta_R\times W,
\qquad
\nabla\cdot F=\nabla\eta_R\cdot W.
\tag{4}
\]
The pointwise identity
\[
|a\times b|^2+|a\cdot b|^2=|a|^2|b|^2
\tag{5}
\]
and the triangle inequality in the direct sum of curl and divergence
spaces imply
\[
\|\nabla F\|_2
\leq\|\operatorname{curl}W\|_{L^2(B_{2R})}
+\|W\nabla\eta_R\|_2.
\tag{6}
\]
Apply Sobolev to \(F\), then use \(\eta_R=1\) on \(B_R\):
\[
\|W\|_{L^6(B_R)}
\leq C_S\left(
\|\operatorname{curl}W\|_{L^2(B_{2R})}
+\|W\nabla\eta_R\|_2\right).
\tag{7}
\]

The annulus \(A_R=B_{2R}\setminus B_R\) has volume
\(|A_R|=(28\pi/3)R^3\). Hölder and the cutoff-gradient bound give
\[
\|W\nabla\eta_R\|_2
\leq R^{-1}|A_R|^{1/3}\|W\|_{L^6(A_R)}
=C_A\|W\|_{L^6(A_R)}.
\]
Thus (7) implies the pointwise-in-phase inequality
\[
\|\operatorname{curl}W(s)\|_{L^2(B_{2R})}
\geq C_S^{-1}\|W(s)\|_{L^6(B_R)}
-C_A\|W(s)\|_{L^6(A_R)}.
\tag{8}
\]

## 3. Uniform radius on a positive-measure phase set

Put \(f(s)=\|W(s)\|_6\) and
\(E=\{s\in J:f(s)\geq m_J\}\). On \(E^c\), \(f^6\leq m_J^6\), so
\[
\int_E f(s)^6\,ds\geq A_J-\ell m_J^6=A_J/2.
\]
Since \(f\leq M_J\) a.e.,
\[
|E|\geq A_J/(2M_J^6).
\tag{9}
\]
Choose
\[
\epsilon=\min\{m_J/4,\ m_J/(4C_SC_A)\}>0.
\tag{10}
\]
For a.e. \(s\in J\), the spatial \(L^6\) tail
\[
T_R(s)=\|W(s)\|_{L^6(\{|y|>R\})}
\]
tends to zero as \(R\to\infty\). Dominated convergence applied to
\(\mathbf 1_{\{s\in E:T_R(s)>\epsilon\}}\) permits a finite \(R\) for which
the bad subset of \(E\) has measure at most \(|E|/2\). Define
\[
E_R=\{s\in E:T_R(s)\leq\epsilon\}.
\]
Then \(|E_R|\geq |E|/2\geq A_J/(4M_J^6)\). For a.e. \(s\in E_R\),
\[
\|W(s)\|_{L^6(B_R)}\geq f(s)-T_R(s)\geq m_J-\epsilon\geq3m_J/4,
\]
and \(\|W(s)\|_{L^6(A_R)}\leq\epsilon\). Substitution into (8) gives
\[
\|\operatorname{curl}W(s)\|_{L^2(B_{2R})}
\geq\frac{3m_J}{4C_S}-C_A\epsilon
\geq\frac{m_J}{2C_S}.
\]
Squaring and integrating over \(E_R\) proves (1)--(2).

The argument needs only local \(W^{1,2}\) regularity, \(L^\infty_sL^6_y\),
and divergence freedom. In the PR #597 setting, the local \(W^{1,2}\)
regularity follows from the profile regularity/local interpolation package.

## 4. Aligning the phase set with the short Kato window

The local lemma is stated on an arbitrary interval \(J\), not necessarily a
full DSS period. This matters because the Kato smoothing estimate may only
be available on a short similarity-time window.

Let \(g(s)=\|W(s)\|_6^6\), extended periodically with period \(P\). For any
fixed \(0<\ell\leq P\), define
\[
A(\theta)=\int_{\theta}^{\theta+\ell}g(s)\,ds.
\]
Fubini and periodicity give
\[
\int_0^P A(\theta)\,d\theta
=\ell\int_0^P g(s)\,ds.
\tag{11}
\]
Thus if \(W\not\equiv0\), there is a phase shift \(\theta\) for which
\(A(\theta)>0\). In particular, for the Kato window
\(h\in[\delta/2,\delta]\), take \(\ell=\delta/2\) and choose \(\theta\)
so that
\[
J=[\theta+\delta/2,\theta+\delta]
\]
has positive \(L^6\) spacetime mass. The preceding lemma then gives
\(R\), \(E_R\subset J\), and \(E_J>0\) entirely inside the window where the
Kato and interpolation estimates are available. Set \(s_n=nP+\theta\).
Twisted DSS rotations preserve the ball, annulus, and all norms used above.

## 5. Consequence for the BKM transfer

Suppose on this selected phase window \(J\) the rescaled solution satisfies
\[
\operatorname{curl}U(s_n+\cdot)\longrightarrow
\operatorname{curl}W(\cdot)
\quad\text{in }L^2(J\times B_{2R}),
\tag{12}
\]
as supplied by the \(L^2_sH^1_y\) tracking conclusion. Let
\[
E_J=\int_{E_R\times B_{2R}}|\operatorname{curl}W|^2>0.
\]
For all sufficiently large \(n\), (12) implies
\[
\int_{E_R}\|\operatorname{curl}U(s_n+s)\|_{L^2(B_{2R})}^2\,ds
\geq E_J/4.
\tag{13}
\]
If the Kato/local-Caccioppoli estimates also give
\[
\sup_{s\in E_R}
\|\operatorname{curl}U(s_n+s)\|_{L^2(B_{2R})}\leq C_R
\tag{14}
\]
uniformly in \(n\), then
\[
\begin{aligned}
\int_{E_R}\|\operatorname{curl}U(s_n+s)\|_\infty\,ds
&\geq |B_{2R}|^{-1/2}
\int_{E_R}\|\operatorname{curl}U(s_n+s)\|_2\,ds\\
&\geq \frac{E_J}{4C_R|B_{2R}|^{1/2}}>0.
\end{aligned}
\tag{15}
\]
Here \(|B_{2R}|=(32\pi/3)R^3\). Since
\(\omega(t,x)=\tau^{-1}\operatorname{curl}U(s,y)\) and \(dt=\tau\,ds\),
the BKM integral is invariant under this change of variables. The sets
\(s_n+E_R\) are disjoint because \(E_R\subset J\) and \(|J|\leq P\).
Thus (15) gives a fixed positive BKM contribution on every period.

This is a measurable-phase version of the positive local curl-energy
receipt. It does not require a contiguous phase interval.

## 6. Scope

The lemma quantifies the local curl energy forced by a nonzero profile and
aligns the selected phases with the short Kato window. The BKM conclusion
still depends on the nonzero DSS profile, the tracking convergence, and
the uniform local curl bound. It does not construct such a profile or prove
finite-time blow-up.
