# Weak DSS trace positivity and suitable finite-time singularity

**Status:** conditional analytic theorem from the literal weak-profile predicate in `lean/Challenge.lean`; no numerical certificate is supplied or replayed here. The argument strengthens the existing smooth-profile trace audits by working directly at the weak-profile regularity level.

## 1. Exact input and conclusion

Assume `WeakPeriodicSimilarityProfileExists` as defined in `lean/Challenge.lean`. Thus there are a period (P>0), an orthogonal linear isometry \(\mathcal R\), a velocity profile (W\), its weak gradient (G=\nabla W\), and a weak second derivative (H=\nabla G\), with:

- exact twisted recurrence \(W(s+P,y)=\mathcal R W(s,\mathcal R^{-1}y)\);
- \(\operatorname{div}W=0\);
- \(W\in L^\infty_sL^6_y\) and \(\nabla W\in L^\infty_sL^2_y\);
- \(\nabla^2W\in L^2([0,P]\times\mathbb R^3)\);
- the divergence-free distributional weak similarity equation;
- nontriviality, meaning \(W\ne0\) on a set of positive space-time measure.

The pressure is not an independent field in this predicate. It is reconstructed below.

**Conditional conclusion.** The canonical radial trace
\[
\ell=\lim_{R\to\infty}\frac1R\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds
\]
exists and satisfies \(\ell>0\). The physical reconstruction is a suitable weak solution near its terminal time and its local \(L^3\) norm is unbounded in essential supremum on every terminal time interval and every ball centered at the singular point. In particular it cannot be smooth through that point. This does not construct a weak profile or verify the external Appendix B certificate.

## 2. Canonical pressure and local energy equality

The weak equation says that the distribution
\[
F=\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W-\Delta W+\operatorname{div}(W\otimes W)
\]
annihilates every compactly supported space-time test field that is divergence-free in space. The distributional de Rham lemma gives \(F=\nabla\Pi\), and taking divergence yields
\[
\Delta\Pi=\partial_i\partial_j(W_iW_j).
\]
Define the canonical double-Riesz pressure
\[
q_0=R_iR_j(W_iW_j),
\]
with the standard Riesz convention \(-\Delta q_0=\partial_i\partial_j(W_iW_j)\). Since \(W\in L^\infty_sL^6_y\), Calderón–Zygmund boundedness gives \(q_0\in L^\infty_sL^3_y\). The difference \(h=\Pi+q_0\) is harmonic in space.

There is no nonconstant harmonic pressure remainder. To see this, pair \(\nabla h\) with a time test times a normalized radial bump
\[
\varphi_{R,y_0,e}(y)=R^{-3}\varphi((y-y_0)/R)e,
\qquad \int\varphi=1,
\]
where \(e\) is any fixed unit vector. The mean-value property makes this pairing independent of \(R\). The terms of \(F\), after integration by parts, are bounded respectively by \(O(R^{-1/2})\) for the time, zeroth-order and drift terms, \(O(R^{-5/2})\) for diffusion, and \(O(R^{-2})\) for convection. The canonical pressure pairing is also \(O(R^{-2})\). Sending \(R\to\infty\) forces every directional derivative of \(h\) to vanish. Thus the pressure is \(q_0+c(s)\); the time-only gauge is harmless because \(\operatorname{div}W=0\).

The reconstructed equation gives \(\partial_sW\in L^2H^{-1}_{\rm loc}\), while \(W\in L^2H^1_{\rm loc}\). The local Hilbert-triple chain rule and space-time mollification therefore justify testing by \(W\phi\). All local fluxes are integrable because
\[
W^3,q_0W\in L^\infty_sL^2_y,\qquad W\nabla W\in L^\infty_sL^{3/2}_y.
\]
The resulting local energy equality is
\[
\partial_s\frac{|W|^2}{2}
+\operatorname{div}\left(\frac14y|W|^2+\frac12|W|^2W+q_0W-\frac12\nabla|W|^2\right)
+|\nabla W|^2-\frac14|W|^2=0.
\tag{1}
\]
The drift coefficient \(-1/4\) in the energy density balance is essential.

Under \(u(t,x)=\tau^{-1/2}W(\log(T/\tau),x/\sqrt\tau)\), \(\tau=T-t\), identity (1) transforms into the physical local energy equality. On each fixed ball \(B_A\), the profile bounds give
\[
\int_{B_A}|u|^2+\int_{B_A}|\nabla u|^2=O(\tau^{-1/2}),
\quad
\int_{B_A}|u|^3+\int_{B_A}|p|^{3/2}+\int_{B_A}|pu|=O(\tau^{-3/4}).
\]
All these powers are time-integrable at \(T\). Hence the reconstruction is suitable near \(T\), and standard subcritical Serrin regularity (\(u\in L^\infty_tL^6_x\) on compact preterminal intervals) gives smoothness strictly below \(T\).

## 3. Radial trace law

For almost every \(R\), define
\[
G_0(R)=\int_0^P\int_{B_R}|W|^2,\quad
D(R)=\int_0^P\int_{B_R}|\nabla W|^2,\quad
S(R)=\int_0^P\int_{\partial B_R}|W|^2.
\]
Let \(E(R)\) be the period-integrated outward flux through \(\partial B_R\) of the last three terms in the divergence in (1): convection, canonical pressure and diffusion. Integrating (1) over one twisted period and \(B_R\), the time traces cancel by exact recurrence and orthogonality. The drift flux is \(RS(R)/4\), so
\[
G_0(R)-RS(R)=4D(R)+4E(R),\qquad G_0'(R)=S(R)\quad\text{a.e.}
\tag{2}
\]
Consequently, for \(M(R)=G_0(R)/R\),
\[
M'(R)=-4\frac{D(R)+E(R)}{R^2}.
\tag{3}
\]
The global slice bounds imply
\[
W^3,q_0W\in L^\infty_sL^2_y,
\qquad W\nabla W\in L^\infty_sL^{3/2}_y.
\]
Using \(\||y|^{-2}\|_{L^2(|y|>R)}=O(R^{-1/2})\) and \(\||y|^{-2}\|_{L^3(|y|>R)}=O(R^{-1})\), coarea gives
\[
\int_R^\infty\frac{|E(r)|}{r^2}\,dr=O(R^{-1/2}).
\]
Also \(D(R)\le D_\infty<\infty\). Thus (3) is integrable at infinity, and a finite nonnegative limit exists:
\[
\frac{G_0(R)}R=\ell+O(R^{-1/2}),\qquad \ell\ge0.
\tag{4}
\]

## 4. The zero-trace branch contradicts ESS

Suppose \(\ell=0\). Equation (4) gives \(G_0(R)\le CR^{1/2}\). On a dyadic shell \(A_S=\{S<|y|<2S\}\), this implies
\[
\int_{[0,P]\times A_S}|W|^2\le CS^{1/2}.
\]
Combining this with the uniform \(L^6\) and \(\nabla W\in L^\infty_sL^2_y\) bounds gives the three shell estimates
\[
\int_{[0,P]\times A_S}|W|^3\le CS^{3/8},\quad
\int_{[0,P]\times A_S}|q_0W|\le CS^{3/4},\quad
\int_{[0,P]\times A_S}|W||\nabla W|\le CS^{1/4}.
\]
After multiplication by the coarea weight \(|y|^{-2}\) and summation over dyadic shells, the three flux tails are respectively \(O(R^{-13/8})\), \(O(R^{-5/4})\), and \(O(R^{-7/4})\). In particular
\[
\int_R^\infty\frac{|E(r)|}{r^2}\,dr=O(R^{-5/4})=o(R^{-1}).
\]
Integrating (3) from \(R\) to infinity, with \(M(\infty)=0\) and \(D(r)\to D_\infty\), now gives
\[
M(R)=4\int_R^\infty\frac{D(r)+E(r)}{r^2}\,dr
=\frac{4D_\infty}{R}+o(R^{-1}),
\]
so
\[
G_0(R)=4D_\infty+o(1),\qquad W\in L^2([0,P]\times\mathbb R^3).
\tag{5}
\]

From (5) and \(W\in L^\infty_sL^6_y\), interpolation gives \(W\in L^2_{s,y}\cap L^4_{s,y}\cap L^3_{s,y}\). Hence \(W\otimes W\in L^2_{s,y}\), \(q_0\in L^2_{s,y}\), and the non-drift fluxes \(W^3,q_0W,W\nabla W\) are globally integrable over one period. The drift cutoff term is controlled separately by the vanishing tail of \(\int |W|^2\). Letting a spatial cutoff tend to one in (1) yields the global energy ODE in distributions:
\[
\frac12Y'(s)+D(s)-\frac14Y(s)=0,
\qquad Y(s)=\|W(s)\|_2^2,\quad D(s)=\|\nabla W(s)\|_2^2.
\tag{6}
\]
Since \(Y\in L^1(0,P)\) and \(D\in L^\infty(0,P)\), (6) gives \(Y\in W^{1,1}(0,P)\). Twisted recurrence preserves the global \(L^2\) norm, so \(Y\) is periodic and its absolutely continuous representative is bounded. Therefore
\[
W\in L^\infty_sL^2_y\cap L^\infty_sL^6_y
\quad\Longrightarrow\quad W\in L^\infty_sL^3_y.
\]

The physical reconstruction is now a global energy-class solution on every interval \((t_0,T)\):
\[
\|u(t)\|_2^2=\tau^{1/2}Y(s),\qquad
\|\nabla u(t)\|_2^2=\tau^{-1/2}D(s).
\]
It is suitable by Section 2 and belongs to \(L^\infty((t_0,T);L^3(\mathbb R^3))\). The Escauriaza–Seregin–Šverák endpoint regularity criterion therefore makes it regular near \((T,0)\).

This contradicts nontriviality on a positive-measure phase set, not merely at one exceptional phase. Indeed, for some finite \(R_0\),
\[
\int_0^P\int_{B_{R_0}}|W(s,y)|^6\,dy\,ds>0.
\]
Thus there are \(\delta>0\) and a measurable set \(E\subset[0,P]\) of positive measure on which \(\int_{B_{R_0}}|W(s)|^6\ge\delta\). Twisted recurrence preserves this integral. For fixed \(A>0\), choose \(n\) large enough that \(B_{R_0}\subset B_{A/\sqrt{\tau_n(s)}}\) for all \(s\in[0,P]\), where \(\tau_n(s)=Te^{-(s+nP)}\). Then on the positive-measure time image of \(E\),
\[
\int_{B_A}|u(t_n(s),x)|^6\,dx
\ge \delta\,\tau_n(s)^{-3/2}
\ge \delta T^{-3/2}e^{3nP/2}\longrightarrow\infty.
\]
The map \(s\mapsto t_n(s)=T-\tau_n(s)\) has derivative \(\tau_n(s)>0\), so it maps positive-measure phase sets to positive-measure time sets. This contradicts regularity near \((T,0)\). Hence \(\ell=0\) is impossible and
\[
\boxed{\ell>0.}
\]

## 5. Positive trace forces local critical \(L^3\) blow-up

Let \(Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta)\), \(\rho=\log r\). From (4) and \(\ell>0\),
\[
G_0(2R)-G_0(R)=\int_R^{2R}S(r)\,dr=\ell R+O(R^{1/2})\ge\frac\ell2R
\]
for all sufficiently large \(R\). Therefore
\[
\int_0^P\int_{\log R}^{\log(2R)}\int_{\mathbb S^2}|Z|^2\,d\theta\,d\rho\,ds
=\int_R^{2R}\frac{S(r)}r\,dr
\ge\frac\ell4.
\]
Hölder on the fixed-measure cylinder \([0,P]\times[\log R,\log(2R)]\times\mathbb S^2\) gives a constant \(c_\ell>0\), independent of \(R\), such that
\[
\int_0^P\int_{R<|y|<2R}|W(s,y)|^3\,dy\,ds
=\int_0^P\int_{\log R}^{\log(2R)}\int_{\mathbb S^2}|Z|^3
\ge c_\ell.
\]
Summing disjoint dyadic annuli yields
\[
\int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds\ge c\log R
\tag{7}
\]
for large \(R\).

For each large \(R\), let \(h_R(s)=\int_{B_R}|W(s,y)|^3dy\). Equation (7) implies that the set
\[
E_R=\left\{s\in[0,P]:h_R(s)>\frac{c}{2P}\log R\right\}
\]
has positive measure: otherwise the integral of \(h_R\) over a period would be at most \((c/2)\log R\). This elementary average argument is sufficient; no phase Hölder continuity or lower-semicontinuity upgrade is needed. Twisted recurrence preserves \(h_R\). For any fixed \(A>0\), choose \(n\) large enough that the rescaled ball contains \(B_R\) for all \(s\in[0,P]\). Critical scaling then gives on the positive-measure time image of \(E_R\)
\[
\int_{B_A}|u(t_n(s),x)|^3dx
=\int_{B_{A/\sqrt{\tau_n(s)}}}|W(s+nP,y)|^3dy
\ge\frac{c}{2P}\log R.
\]
Letting \(R\to\infty\) proves
\[
\operatorname*{ess\,sup}_{t\in(t_0,T)}\|u(t)\|_{L^3(B_A)}=\infty
\]
for every \(A>0\) and \(t_0<T\). Thus the reconstructed suitable weak solution has a genuine terminal singularity at the DSS center.

## 6. Quantitative time concentration from the weak-profile \(L^6\) bound

The already integrated `research/WEAK_DSS_LQ_TIME_CONCENTRATION_GENERALIZATION_20261205.md` gives the positive-trace time-concentration lemma for a uniform \(L^q\) profile bound. The literal weak-profile predicate supplies \(q=6\), so this theorem activates that result with an explicit rate. Let
\[
M_6=\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_6,
\qquad C_6=|B_1|^{1/2}=(4\pi/3)^{1/2}.
\]
For every phase,
\[
h_R(s)=\int_{B_R}|W(s,y)|^3dy\le C_6M_6^3R^{3/2}.
\]
Together with (7), the superlevel set
\[
E_R=\left\{s:h_R(s)>\frac{c}{2P}\log R\right\}
\]
therefore obeys the quantitative lower bound
\[
|E_R|\ge\frac{c}{2C_6M_6^3}\frac{\log R}{R^{3/2}}.
\tag{8}
\]
Fix a physical radius \(A>0\) and, for sufficiently large \(R\), choose
\[
n_R=\left\lceil\frac2P\log\frac{R\sqrt T}{A}\right\rceil,
\qquad \tau_R(s)=Te^{-(s+n_RP)},
\qquad t_R(s)=T-\tau_R(s).
\]
For every \(s\in[0,P]\),
\[
\frac{A^2e^{-2P}}{R^2}\le\tau_R(s)\le\frac{A^2}{R^2}.
\]
Thus \(t_R(E_R)\) lies in the terminal window
\[
\left[T-\frac{A^2}{R^2},\;T-\frac{A^2e^{-2P}}{R^2}\right],
\]
and \(t_R'(s)=\tau_R(s)\). The area formula and (8) yield
\[
|t_R(E_R)|\ge\frac{cA^2e^{-2P}}{2C_6M_6^3}\frac{\log R}{R^{7/2}}.
\tag{9}
\]
On this positive-measure set of times, DSS recurrence and critical scaling give
\[
\int_{B_A}|u(t,x)|^3dx\ge\frac{c}{2P}\log R.
\]
Hence the local critical norm diverges on time sets whose measure has the explicit lower bound (9), not merely on unspecified positive-measure sets. The exponent \(7/2\) is the sum of the phase concentration exponent \(3/2\) from \(q=6\) and the physical time-map Jacobian exponent \(2\).

## 7. Verification boundary

The proof uses standard distributional de Rham and Riesz-transform facts, the local Hilbert-triple energy chain rule, coarea, Hölder interpolation, and the Escauriaza–Seregin–Šverák endpoint criterion. The ESS reference is L. Escauriaza, G. A. Seregin and V. Šverák, “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58 (2003), 211–250. The companion exact-rational checker verifies the displayed shell exponents and physical scaling powers; it does not verify those analytic theorems or the weak-profile hypothesis.

The repository's Lean theorem `breakdown_on_space_of_weak` already states a conditional implication from `WeakPeriodicSimilarityProfileExists` to `BreakdownOnSpace`. The merged `research/DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md` treats the smoother DSS profile class; the merged `research/WEAK_DSS_LQ_TIME_CONCENTRATION_GENERALIZATION_20261205.md` supplies the positive-trace `L^q` concentration step. The contribution here is to derive strict trace positivity from the literal weak-profile predicate and thereby activate the latter at `q=6`. This note is an analytic trace/suitability audit, not an independent certificate-to-profile construction. Still outstanding are the actual Appendix B certificate bytes and provenance, a complete rigorous interval replay of its predicates, and independent end-to-end reproduction. No unconditional Navier–Stokes blow-up claim is made.
