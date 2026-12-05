# Zero-trace exclusion from the phase-resolved global energy ODE

**Date:** 2026-12-05
**Status:** Conditional analytic theorem for the strong relative-periodic profile class. It gives an alternative to the anisotropic phase-interpolation route. It does not construct a profile or prove the unforced blow-up theorem.

## 1. Profile class and statement

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) and \(q\) be smooth, divergence-free, and solve
\[
\partial_s W+(W\cdot\nabla)W+\frac12(y\cdot\nabla)W+\frac12W+\nabla q
=\nu\Delta W,\qquad \nabla\cdot W=0,
\tag{1}
\]
with \(\nu>0\). Assume relative periodicity
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3),\quad P>0.
\tag{2}
\]
Assume uniform-in-phase tails
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},
\tag{3}
\]
and a canonical pressure gauge satisfying
\[
|q(s,y)-c(s)|\le C_q(1+|y|)^{-2}.
\tag{4}
\]
The pressure-value estimate (4) follows from the canonical Leray/Riesz pressure and the \(C^1\) tails in (3); a nonconstant harmonic pressure addition is excluded.

Define the period-integrated quantities
\[
\begin{aligned}
E(R)&=\int_0^P\int_{B_R}|W|^2\,dy\,ds,\\
G(R)&=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,\\
S(R)&=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds=E'(R).
\end{aligned}
\tag{5}
\]
Use the corrected finite-radius energy identity
\[
E(R)-4\nu G(R)=R S(R)+\mathcal R(R),
\qquad |\mathcal R(R)|\le C R^{-1},
\tag{6}
\]
and its finite-part consequence
\[
E(R)=LR+4\nu G_\infty+O(R^{-1}),\qquad
0\le G_\infty-G(R)\le C_G R^{-1}.
\tag{7}
\]
Here \(G_\infty=\lim_{R\to\infty}G(R)<\infty\) and \(L\ge0\) is the critical kinetic-tail coefficient. Equations (6)–(7) are the corrected-sign radial-energy results; the earlier opposite-sign conclusion \(L>0\) from nonnegativity alone is not used.

**Theorem (zero-trace exclusion).** Under (1)–(7), if \(L=0\), then
\[
\sup_{s\in\mathbb R}\|W(s)\|_{H^1(\mathbb R^3)}
+\sup_{s\in\mathbb R}\|W(s)\|_{L^3(\mathbb R^3)}<\infty.
\tag{8}
\]
Consequently, the reconstructed physical solution has bounded critical \(L^3\) norm and cannot develop a finite-time singularity at its DSS terminal time by the standard \(L^3\) mild-solution continuation criterion. Thus any profile in this class that genuinely generates a finite-time singularity must have \(L>0\).

## 2. Zero trace improves the radial shell flux

The pointwise gradient tail in (3) gives the quantitative exterior bound
\[
0\le G_\infty-G(R)
=\int_0^P\int_{|y|>R}|\nabla W|^2\,dy\,ds
\le C_G R^{-1}.
\tag{9}
\]
If \(L=0\), (7) gives \(E(R)=4\nu G_\infty+O(R^{-1})\). Hence
\[
E(R)-4\nu G(R)=O(R^{-1}).
\tag{10}
\]
Substituting (10) into the exact identity (6) yields
\[
R S(R)=E(R)-4\nu G(R)-\mathcal R(R)=O(R^{-1}),
\]
so
\[
\boxed{S(R)=O(R^{-2}),\qquad R S(R)\longrightarrow0.}
\tag{11}
\]
The same \(O(R^{-2})\) shell estimate is also used by the existing phase-interpolation route; the improvement here is to exploit it through the phase-resolved local-energy balance, avoiding that route's separate \(H^{-1}\)-in-time and anisotropic phase-interpolation steps. The decay uses both the corrected finite-part identity and the quantitative gradient-tail remainder.

## 3. Phase-resolved local energy identity

Dot (1) with \(W\). Using incompressibility and
\[
\frac12(y\cdot\nabla W)\cdot W+\frac12|W|^2
=\nabla\cdot\left(\frac14y|W|^2\right)-\frac14|W|^2,
\]
one obtains
\[
\partial_s\frac{|W|^2}{2}
+\nabla\cdot\left(
\frac12|W|^2W+(q-c(s))W
-\nu(\nabla W)^TW+\frac14y|W|^2
\right)
+\nu|\nabla W|^2-\frac14|W|^2=0.
\tag{12}
\]
For each phase define
\[
\begin{aligned}
e_R(s)&=\int_{B_R}|W(s,y)|^2\,dy,\\
g_R(s)&=\int_{B_R}|\nabla W(s,y)|^2\,dy,\\
\sigma_R(s)&=\int_{\partial B_R}|W(s,y)|^2\,dS.
\end{aligned}
\tag{13}
\]
Let \(K_R(s)\) denote the sum of the convective, pressure, and viscous boundary fluxes:
\[
K_R(s)=\int_{\partial B_R}
\left(\frac12|W|^2W\cdot n+(q-c(s))W\cdot n
-\nu W\cdot\partial_nW\right)dS.
\tag{14}
\]
The uniform tails (3)–(4) imply
\[
|K_R(s)|\le C R^{-1}
\tag{15}
\]
uniformly in phase. Integrating (12) over \(B_R\) gives
\[
\frac12\partial_s e_R(s)+\nu g_R(s)-\frac14e_R(s)
+\frac R4\sigma_R(s)+K_R(s)=0.
\tag{16}
\]

## 4. Passing to the whole-space energy equation

When \(L=0\), (7) and monotone convergence imply
\[
e(s):=\int_{\mathbb R^3}|W(s,y)|^2\,dy\in L^1(0,P),
\qquad
\int_0^P e(s)\,ds=4\nu G_\infty.
\tag{17}
\]
Also set
\[
g(s):=\int_{\mathbb R^3}|\nabla W(s,y)|^2\,dy.
\tag{18}
\]
The gradient tail (3), together with smoothness on the compact core and relative periodicity, gives
\[
0\le g(s)\le G_*<\infty
\tag{19}
\]
uniformly for every phase. The truncated quantities \(e_R\) and \(g_R\) converge to \(e\) and \(g\) in \(L^1\) on every bounded phase interval.

It remains to justify the dilation boundary term in (16). The phase function \(\sigma_R(s)\) is nonnegative and \(P\)-periodic by (2), and
\[
\int_0^P R\sigma_R(s)\,ds=R S(R)\longrightarrow0
\tag{20}
\]
by (11). Therefore, for every compactly supported smooth test function \(\varphi(s)\),
\[
\int_{\mathbb R}\varphi(s)R\sigma_R(s)\,ds\longrightarrow0.
\tag{21}
\]
Indeed, cover the support of \(\varphi\) by finitely many periods and use nonnegativity. The flux term (15) also vanishes in distributions. Testing (16), integrating by parts in \(s\), and passing \(R\to\infty\) now gives
\[
\frac12 e'(s)+\nu g(s)-\frac14e(s)=0
\quad\text{in distributions},
\]
or
\[
\boxed{e'(s)=\frac12e(s)-2\nu g(s).}
\tag{22}
\]
Relative periodicity makes both \(e\) and \(g\) \(P\)-periodic almost everywhere.

## 5. The periodic ODE gives uniform \(L^2\)

The unique \(P\)-periodic solution of (22) is
\[
e(s)=\frac{2\nu}{1-e^{-P/2}}
\int_0^P e^{-t/2}g(s+t)\,dt.
\tag{23}
\]
Since \(g(s)\le G_*\) and
\[
\int_0^P e^{-t/2}\,dt=2(1-e^{-P/2}),
\]
we obtain the period-independent estimate
\[
\boxed{e(s)\le4\nu G_*.}
\tag{24}
\]
Equation (23) first bounds the absolutely continuous representative of \(e\), hence the actual integral for almost every phase. To include an exceptional phase \(s_0\), choose \(s_n\to s_0\) from that full-measure set. Smoothness gives \(W(s_n,y)\to W(s_0,y)\) pointwise, so Fatou's lemma yields
\[
\int_{\mathbb R^3}|W(s_0,y)|^2\,dy
\le\liminf_{n\to\infty}e(s_n)
\le4\nu G_*.
\tag{25}
\]
Thus the actual phase-wise \(L^2\) norm is uniformly bounded for every \(s\). Together with (19), this proves the \(L^\infty_s H^1_y\) part of (8).

## 6. Critical \(L^3\) continuation

The three-dimensional Sobolev and interpolation inequalities give
\[
\|W(s)\|_3
\le \|W(s)\|_2^{1/2}\|W(s)\|_6^{1/2}
\le C_S^{1/2}\|W(s)\|_2^{1/2}\|\nabla W(s)\|_2^{1/2}.
\tag{26}
\]
Equations (19) and (24) therefore imply
\[
\sup_s\|W(s)\|_3
\le C_S^{1/2}(4\nu G_*)^{1/4}G_*^{1/4}<\infty.
\tag{27}
\]
For the backward-DSS reconstruction
\[
u(t,x)=(T-t)^{-1/2}
W\left(-\log(T-t),\,\frac{x}{\sqrt{T-t}}\right),
\tag{28}
\]
with the corresponding orthogonal rotation in the relative-periodic case, the \(L^3\) norm is scale invariant:
\[
\|u(t)\|_{L^3_x}=\|W(-\log(T-t))\|_{L^3_y}.
\tag{29}
\]
Thus (27) gives \(u\in L^\infty((t_0,T);L^3(\mathbb R^3))\). The standard Kato \(L^3\) continuation theorem extends the mild solution beyond \(T\), contradicting a claimed finite-time singularity. Hence \(L=0\) is excluded for a profile that genuinely reconstructs such a singular solution.

## 7. Exact scope and remaining obligations

This route replaces the phase-Hölder/\(H^{-1}\) interpolation step with a phase-resolved local-energy passage. It still requires:

1. The strong smooth profile equation (1), relative periodicity (2), and uniform full-phase tails (3).
2. The canonical pressure gauge and pressure-value tail (4), with no uncontrolled nonconstant harmonic pressure.
3. The corrected finite-radius identity (6), its \(O(R^{-1})\) flux remainder, and the finite-part law (7).
4. A valid distributional passage in (16); the vanishing dilation flux specifically uses the nonnegative phase shell density and (11).
5. The actual profile-to-physical reconstruction (28) and the standard uniqueness/continuation hypotheses for the \(L^3\) mild solution.

The result does **not** construct the DSS profile, verify the external numerical certificate, establish its tail hypotheses, prove the stable-manifold transfer to smooth finite-energy initial data, or solve the Clay problem. It is a conditional exclusion of the \(L=0\) branch for the stated strong profile class.

## References within this repository

- CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md — corrected radial-energy sign and finite-part law.
- DSS_PRESSURE_VALUE_DECAY_FROM_C1_PROFILE.md — canonical pressure-value decay from the \(C^1\) velocity tail.
- ANISOTROPIC_PHASE_INTERPOLATION_ZERO_TRACE.md — the alternative phase-interpolation route and its separate hypotheses.
- DSS_L3_NONEXTENDIBILITY_FINAL_GATE_20261205.md — endpoint regularity/continuation hypotheses.
