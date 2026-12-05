# Independent audit — zero-trace exclusion for weak DSS profiles

**Date:** 2026-12-05 21:15 UTC
**Status:** conditional analytic chain independently checked; no Lean build or certificate replay.
**Target:** prove that the annular mass trace (L=lim_{R\to\infty}G(R)/R) cannot vanish for a nontrivial weak DSS profile, then use the positive-trace branch to obtain local (L^3) blow-up.

## 1. Exact conditional theorem

Assume (W) satisfies the literal `WeakPeriodicSimilarityProfileExists` predicate in `lean/Challenge.lean): exact twisted DSS periodicity, nontriviality, (W\in L^\infty_sL^6_y), (G=\nabla W\in L^\infty_sL^2_y), (H=\nabla G\in L^2_{s,y}), divergence-free condition, and the divergence-free weak similarity equation.

The pressure gauge and local energy lemmas below are derived from these hypotheses, not added as independent assumptions.

Then the following conditional conclusions hold:

1. The radial trace
   [
   L=\lim_{R\to\infty}\frac1R\int_0^P\!\!\int_{B_R}|W|^2
   ]
   exists and is strictly positive.
2. The physical DSS reconstruction is a suitable weak solution near its terminal time (T).
3. For every fixed (A>0), its local (L^3(B_A)) norm is unbounded in essential supremum on every interval ((t_0,T)), with high-(L^3) values on positive-measure time sets.
4. On every compact cylinder strictly below (T), the reconstruction is smooth by the subcritical Serrin criterion (u\in L^\infty_tL^6_x).
5. Therefore the reconstruction has a genuine finite-time singularity at ((T,0)).

This is a theorem **conditional on existence of the weak profile**. It does not establish that the missing numerical certificate produces such a profile.

## 2. Pressure gauge and local energy equality are justified

The weak equation says the distribution
[
F=\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W-\Delta W+\operatorname{div}(W\otimes W)
]
annihilates every compactly supported divergence-free spacetime test field. The distributional de Rham lemma gives (F=\nabla\Pi). Taking divergence gives
[
\Delta\Pi=\partial_i\partial_j(W_iW_j).
]
The canonical solution is (\Pi_0=-q_0), where
[
q_0=R_iR_j(W_iW_j)\in L^\infty_sL^3_y.
]
For (h=\Pi-\Pi_0), (\Delta_yh=0).

To remove a nonconstant harmonic remainder, pair (\nabla h) with a time test times a normalized radial bump
[
\varphi_R(y)=R^{-3}\varphi((y-y_0)/R).
]
The mean-value property makes this pairing independent of (R). The terms of (F) are respectively (O(R^{-1/2})), (O(R^{-1/2})), (O(R^{-1/2})), (O(R^{-5/2})), and (O(R^{-2})), using only (W\in L^\infty L^6) and (\nabla W\in L^\infty L^2). The canonical pressure pairing is (O(R^{-2})). Sending (R\to\infty) forces (\nabla h=0). Thus (q=q_0+c(s)), and the time-only constant is harmless.

On each bounded spatial set, the normalized equation gives (\partial_sW\in L^2H^{-1}_{loc}), while (W\in L^2H^1_{loc}). The local Hilbert-triple chain rule and space-time mollification justify testing by (W\phi). All fluxes are locally integrable:
[
W^3\in L^\infty_sL^2_{loc},\quad
q_0W\in L^\infty_sL^2_{loc},\quad
W\nabla W\in L^\infty_sL^{3/2}_{loc}.
]
The resulting local energy equality is
[
\partial_s\frac{|W|^2}{2}
+\operatorname{div}\left(
\frac14y|W|^2+\frac12|W|^2W+q_0W-\frac12\nabla|W|^2
\right)
+|\nabla W|^2-\frac14|W|^2=0.
\tag{1}
]
The (+1/4) drift coefficient is essential and has the correct sign.

## 3. Radial trace law

Define
[
G(R)=\int_0^P\!\!\int_{B_R}|W|^2,\quad
D(R)=\int_0^P\!\!\int_{B_R}|\nabla W|^2,\quad
S(R)=\int_0^P\!\!\int_{\partial B_R}|W|^2.
]
For almost every (R), coarea gives (G'(R)=S(R)). Integrating (1) over a period and (B_R), the time traces cancel by exact twisted periodicity and orthogonality. The drift flux is (RS(R)/4). Hence
[
G(R)-RG'(R)=4D(R)+4E(R),
	ag{2}
]
where (E(R)) is the sum of the convective, canonical-pressure, and diffusive boundary fluxes.

The global slice bounds give
[
W^3,q_0W\in L^\infty_sL^2_y,
\qquad W\nabla W\in L^\infty_sL^{3/2}_y.
]
Coarea with the weights (r^{-2}) yields
[
\int_R^\infty\frac{|E(r)|}{r^2}\,dr
\le C(R^{-1/2}+R^{-1}).
]
Since (D(r)\le D_\infty<\infty), the function (M(R)=G(R)/R) has integrable derivative
[
M'(R)=-4\frac{D(R)+E(R)}{R^2}.
]
Therefore a finite (L\ge0) exists and
[
\left|\frac{G(R)}R-L\right|\le CR^{-1/2}.
\tag{3}
]
In particular, the zero-trace branch (L=0) implies (G(R)\le CR^{1/2}).

## 4. Zero trace forces finite global space-time kinetic mass

Assume for contradiction (L=0). On a dyadic shell (A_S=\{S<|y|<2S\}), (3) gives
[
\int_0^P\!\!\int_{A_S}|W|^2\le CS^{1/2}.
]
Using the uniform (L^6) and gradient (L^2) bounds:
[
\int_{[0,P]\times A_S}|W|^3\le CS^{3/8},
]
[
\int_{[0,P]\times A_S}|q_0W|\le CS^{3/4},
]
[
\int_{[0,P]\times A_S}|W||\nabla W|\le CS^{1/4}.
]
After the coarea weight (r^{-2}), summing dyadic shells gives
[
\int_R^\infty\frac{|E(r)|}{r^2}\,dr
\le C(R^{-13/8}+R^{-5/4}+R^{-7/4})
=O(R^{-5/4})=o(R^{-1}).
\tag{4}
]

Integrating (2) from (R) to infinity, using (M(\infty)=0), (D(r)\to D_\infty), and (4), gives
[
M(R)=4\int_R^\infty\frac{D(r)}{r^2}dr
+4\int_R^\infty\frac{E(r)}{r^2}dr
=\frac{4D_\infty}{R}+o(R^{-1}).
]
Thus
[
\boxed{G(R)=4D_\infty+o(1),\qquad W\in L^2([0,P]\times\mathbb R^3).}
\tag{5}
]

## 5. Global energy ODE gives uniform-in-phase (L^2)

From (5) and the uniform (L^6) bound, interpolation gives (W\in L^4_{s,y}). Consequently
[
W\otimes W\in L^2_{s,y},\quad
q_0\in L^2_{s,y},\quad
q_0W,\ W^3,\ W\nabla W\in L^1_{s,y}.
]
These integrable fluxes allow the spatial cutoff in (1) to tend to one. The global energy identity follows in distributions in (s):
[
\frac{d}{ds}\frac12Y(s)+D(s)-\frac14Y(s)=0,
\quad
Y(s)=\|W(s)\|_2^2,\quad D(s)=\|\nabla W(s)\|_2^2.
\tag{6}
]
Initially (Y\in L^1(0,P)), and (D\in L^\infty(0,P)). Equation (6) implies (Y\in W^{1,1}(0,P)). Twisted DSS periodicity gives (Y(s+P)=Y(s)) almost everywhere, so its absolutely continuous representative is bounded. Hence
[
W\in L^\infty_sL^2_y.
]
Interpolating with (W\in L^\infty_sL^6_y) yields
[
\boxed{W\in L^\infty_sL^3_y.}
\tag{7}
]

## 6. ESS contradiction excludes zero trace

The physical reconstruction is
[
u(t,x)=\tau^{-1/2}W\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right),
\qquad \tau=T-t.
]
It obeys the critical scaling identity
[
\|u(t)\|_3=\|W(s)\|_3,
]
so (7) gives (u\in L^\infty((t_0,T);L^3(\mathbb R^3))).

The pressure-normalized local energy equality (1), transformed to physical variables, gives the local energy inequality. The local bounds needed to pass to (T) are integrable:
[
\int_{B_A}|u|^3=O(\tau^{-3/4}),\quad
\int_{B_A}|p|^{3/2}=O(\tau^{-3/4}),\quad
\int_{B_A}|\nabla u|^2=O(\tau^{-1/2}).
]
Thus the reconstruction is suitable near (T). The Escauriaza–Seregin–Šverák endpoint criterion now implies regularity near ((T,0)).

But nontriviality and exact DSS give a phase (s_0) and a finite ball (B_{R_0}) with
[
c_0=\int_{B_{R_0}}|W(s_0,y)|^6dy>0.
]
At phases (s_0+nP), the same mass is preserved by the orthogonal rotation. For
[
\tau_n=Te^{-(s_0+nP)},\quad t_n=T-\tau_n,
]
exact scaling gives, for every fixed (A>0) and large (n),
[
\int_{B_A}|u(t_n,x)|^6dx
\ge c_0\tau_n^{-3/2}\longrightarrow\infty.
]
This contradicts regularity near ((T,0)). Therefore (L=0) is impossible:
[
\boxed{L>0.}
	ag{8}
]

No backward-uniqueness theorem is needed; the ESS endpoint regularity plus the DSS-recurrent local (L^6) lower bound closes the contradiction.

## 7. Positive trace yields local (L^3) blow-up without phase Hölder regularity

When (L>0), (3) gives
[
\frac1R\int_R^{2R}S(r)dr\longrightarrow L.
]
Hölder on ([0,P]\times\mathbb S^2), with
(Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta)), gives
[
\int_{\log R}^{\log(2R)}\!\!\int_0^P\!\!\int_{\mathbb S^2}|Z|^3
\,d\theta ds d\rho\ge c_L>0.
]
Summing dyadic annuli yields
[
\int_0^P\!\!\int_{B_R}|W(s,y)|^3dy ds\ge c_*\log R.
	ag{9}
]

The pressure-normalized weak equation gives (W\in C([0,P];L^2_{loc})). Together with the uniform (L^6) bound, this implies weak continuity (W(s_n)\rightharpoonup W(s)) in global (L^6). For finite (R), the map (L^6(\mathbb R^3)\to L^3(B_R)) is bounded, so
[
h_R(s)=\int_{B_R}|W(s,y)|^3dy
]
is lower semicontinuous. From (9), for each large (R) the set
[
E_R=\left\{s:h_R(s)>\frac{c_*}{2P}\log R\right\}
]
is nonempty, relatively open, and hence has positive measure. Relative DSS periodicity repeats the same phase set every period.

For (t_n(s)=T-Te^{-(s+nP)}), exact critical scaling gives
[
\int_{B_A}|u(t_n(s),x)|^3dx
=\int_{B_{A/\sqrt{T-t_n(s)}}}|W(s+nP,y)|^3dy.
]
Choose (n) large enough that the rescaled ball contains (B_R) for all (s\in[0,P]). Then on the positive-measure image of (E_R),
[
\int_{B_A}|u(t_n(s),x)|^3dx
\ge\frac{c_*}{2P}\log R.
]
As (R\to\infty), this proves
[
u\notin L^\infty((t_0,T);L^3(B_A))
]
for every (A>0), (t_0<T). A smooth continuation through ((T,0)) is impossible.

The local suitability correction is important: the earlier period-integrated (G(R)) bound cannot be used as a pointwise-in-phase kinetic-energy bound. The correct pointwise estimates come from the uniform slice bounds, followed by the transformed local energy identity and its integrable fluxes.

## 8. Mathematical disposition and remaining external dependency

**Independently checked:** pressure gauge, local energy equality, radial trace law, (L=0\Rightarrow W\in L^2_{s,y}), global energy ODE, ESS contradiction, and the positive-trace lower-semicontinuity argument.

**Result:** any nontrivial weak DSS profile satisfying the literal weak predicate reconstructs a suitable weak solution that is smooth below (T) and singular at ((T,0)). This closes the zero/positive annular trace dichotomy without the earlier uniform phase-Hölder bootstrap and without backward uniqueness.

### Pressure-exponent correction

The literal weak-profile predicate does not contain a pressure field. The pressure gauge argument derives the canonical slice bound \(q_0\in L^\infty_sL^3_y\), not \(L^\infty_sL^{3/2}_y\). Do not attribute an \(L^{3/2}\) slice bound to the predicate. After physical scaling, the correct local estimate is \(\int_{B_A}|p(t,x)|^{3/2}dx=O((T-t)^{-3/4})\), which is time-integrable. Together with the corresponding \(u\in L^3_{t,x,loc}\) estimate, this is sufficient for the local pressure-energy flux. The zero-trace global (q_0\in L^2_{s,y}\) estimate is used only after finite space-time kinetic mass has been proved.

**Still not established:**
- Existence of the weak DSS profile.
- The actual Appendix B numerical certificate bytes and their provenance.
- Independent replay of all extended certificate predicates with rigorous interval arithmetic.
- The paper's separate compactly supported smooth-data perturbation theorem beyond the already-formalized conditional `WeakPeriodicSimilarityProfileExists -> BreakdownOnSpace` Lean chain.
- A clean pinned Lean build and paper/formal statement audit.

The formal package proves the conditional implication from a weak profile to `BreakdownOnSpace`; it does not itself supply the profile or certificate. No unconditional Navier–Stokes claim is made here.

**Operational status:** analytic note only. No Lean build, Python search, Git stage, commit, merge, push, worker dispatch, or cross-VPC artifact transfer was performed.
