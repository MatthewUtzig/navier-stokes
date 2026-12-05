# Zero radial trace is impossible for the claimed smooth DSS profile class

**Date:** 2026-12-05
**Status:** Conditional theorem from the manuscript's profile hypotheses and established regularity theory. This is a necessary-condition result, not a construction of the profile or a proof of the full blow-up claim.

## Theorem

Let \((W,q)\) be a nonzero smooth DSS profile satisfying the uniform spatial decay and derivative bounds in the Alpöge–Buckmaster profile class. Let \(P\) be a full DSS period, allowing the profile to return up to a fixed orthogonal isometry. Define the period-integrated and period-averaged shell traces
\[
S_{\rm int}(R)=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds,
\qquad
\bar S(R)=\frac{S_{\rm int}(R)}{P}.
\]
The pressure-gauge and every-sphere shell-law estimates give
\[
S_{\rm int}(R)=L_{\rm int}+O(R^{-2}),\qquad
\bar S(R)=L_{\rm av}+O(R^{-2}),
\]
where \(L_{\rm int}=P L_{\rm av}\) and \(L_{\rm av}\geq0\). The theorem proves
\[
\boxed{L_{\rm av}>0}
\]
and hence \(L_{\rm int}>0\).

The proof is by contradiction. If \(L_{\rm av}=0\), the profile generates a suitable weak Navier–Stokes solution in \(L^\infty_tL^3_x\), and the Escauriaza–Seregin–Šverák endpoint regularity theorem rules out the blow-up asserted by the profile construction.

## 1. Inputs already established

The proof uses the following independent results:

1. **Pressure gauge.** Merged PR [#480](https://github.com/MatthewUtzig/navier-stokes/pull/480) added `DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md`, which proves, under the stated profile decay,
   \[
   q(s,y)-c(s)=q_c(s,y),\quad
   |q_c(s,y)|\leq C(1+|y|)^{-2},\quad
   |\nabla q_c(s,y)|\leq C(1+|y|)^{-3}.
   \]
2. **Every-sphere shell law.** The same merged PR added `DSS_EVERY_SPHERE_SHELL_LAW_DERIVATIVE_REMAINDER_20261205.md`; the quantitative consequence is recorded in `QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md\):
   \[
   S_{\rm int}(R)=L_{\rm int}+O(R^{-2}),\qquad
   \bar S(R)=L_{\rm av}+O(R^{-2}),\qquad L_{\rm int}=P L_{\rm av}.
   \]
   The corrected finite-part identity proves only nonnegativity of these limits; strict positivity is the conclusion of the present ESS contradiction.
3. **Profile-to-physical solution.** Proposition 4.1 of the manuscript constructs the associated smooth physical solution \(u^*\) on \(0\leq t<1\). Lemma 4.2 supplies its nonzero homogeneous-energy blow-up:
   \[
   \|\nabla u^*(t)\|_2\asymp(1-t)^{-1/4}.
   \]

The profile is periodic up to an orthogonal isometry. Full-space \(L^2\) and gradient \(L^2\) integrals are invariant under this isometry, so their phase functions are genuinely periodic.

## 2. Assume the zero-trace alternative

Suppose \(L_{\rm av}=0\) (equivalently \(L_{\rm int}=0\)). The shell law gives
\[
\bar S(R)=O(R^{-2}).
\]
The phase-averaged finite-part identity is
\[
\bar E(R)-4\nu\bar G(R)
=R\bar S(R)+\bar{\mathcal R}(R),
\qquad \bar{\mathcal R}(R)=O(R^{-1}),
\]
where
\[
\bar E(R)=\frac1P\int_0^P\int_{B_R}|W|^2,\qquad
\bar G(R)=\frac1P\int_0^P\int_{B_R}|\nabla W|^2.
\]
The profile gradient tail gives
\[
\sup_s\int_{\mathbb R^3}|\nabla W(s,y)|^2\,dy\leq M<\infty.
\]
Consequently \(\bar G(R)\leq M\), while \(R\bar S(R)=O(R^{-1})\) and \(\bar{\mathcal R}(R)=O(R^{-1})\). Thus
\[
\sup_{R\geq1}\bar E(R)<\infty.
\]
By monotone convergence, the full-space quantities
\[
E_\infty(s)=\int_{\mathbb R^3}|W(s,y)|^2\,dy,\qquad
G_\infty(s)=\int_{\mathbb R^3}|\nabla W(s,y)|^2\,dy
\]
are finite for almost every \(s\), with \(E_\infty\in L^1(0,P)\) and \(G_\infty\in L^\infty(0,P)\).

## 3. The whole-space energy ODE

For each finite \(R\), the local energy identity integrated over \(B_R\) is
\[
2\partial_s E_R-E_R+R S_R
+2\Phi_{\rm nl}+4\Phi_p-4\nu\Phi_\nu+4\nu G_R=0,
\]
where
\[
E_R(s)=\int_{B_R}|W|^2,\quad
G_R(s)=\int_{B_R}|\nabla W|^2,\quad
S_R(s)=\int_{\partial B_R}|W|^2.
\]
The boundary terms satisfy
\[
|\Phi_{\rm nl}|+|\Phi_p|+|\Phi_\nu|\leq CR^{-1}
\]
uniformly in \(s\), using the profile tails and the canonical pressure bound.

The only term not uniformly small pointwise in phase is \(R S_R(s)\). It is nonnegative, and
\[
\int_0^P R S_R(s)\,ds
=PR\bar S(R)=O(R^{-1}).
\]
It therefore tends to zero in \(L^1(0,P)\).

Monotone convergence gives \(E_R\to E_\infty\) and \(G_R\to G_\infty\) in \(L^1(0,P)\). Passing to the limit in the local energy identity yields, in distributions,
\[
2E_\infty'(s)-E_\infty(s)+4\nu G_\infty(s)=0,
\]
or
\[
E_\infty'(s)=\frac12E_\infty(s)-2\nu G_\infty(s).
\]

Both functions are \(P\)-periodic, and \(0\leq G_\infty(s)\leq M\). The unique periodic solution of this scalar ODE is
\[
E_\infty(s)
=2\nu\int_0^\infty e^{-\tau/2}G_\infty(s+\tau)\,d\tau.
\]
Hence
\[
0\leq E_\infty(s)\leq4\nu M
\]
for almost every \(s\), initially using the absolutely continuous representative supplied by the distributional ODE. The bound extends to every phase: fix \(s_0\), choose \(s_j\to s_0\) from the full-measure set where the bound holds, use smooth pointwise continuity \(W(s_j,y)\to W(s_0,y)\), and apply Fatou:
\[
\int_{\mathbb R^3}|W(s_0,y)|^2\,dy
\leq\liminf_{j\to\infty}E_\infty(s_j)
\leq4\nu M.
\]
Thus
\[
\sup_s\|W(s)\|_2<\infty,\qquad
\sup_s\|\nabla W(s)\|_2<\infty.
\]

## 4. The profile is uniformly in \(L^3\)

The homogeneous Sobolev inequality gives
\[
\|W(s)\|_6\leq C\|\nabla W(s)\|_2\leq C.
\]
Interpolation between \(L^2\) and \(L^6\) yields
\[
\|W(s)\|_3
\leq\|W(s)\|_2^{1/2}\|W(s)\|_6^{1/2}
\leq C.
\]
Thus
\[
\boxed{\sup_s\|W(s)\|_3<\infty.}
\]

## 5. The physical DSS solution is a suitable weak solution

Write \(\tau=1-t\), \(s=-\log\tau\), and \(y=x/\sqrt{\tau}\). This is the similarity clock that matches the profile equation and the coefficient \(2\partial_s E_R\) in the local energy identity; see `DSS_ZERO_TRACE_ESS_TIME_COORDINATE_AUDIT_20261205.md` and its exact-rational regression. The physical DSS field and its pressure are
\[
u^*(t,x)=\tau^{-1/2}W(s,y),\qquad
p^*(t,x)=\tau^{-1}q_c(s,y).
\]
Critical scaling gives
\[
\|u^*(t)\|_3=\|W(s)\|_3\leq C.
\]
The \(L^2\) and dissipation scalings are
\[
\|u^*(t)\|_2^2=\tau^{1/2}E_\infty(s)\leq C\tau^{1/2},
\]
\[
\|\nabla u^*(t)\|_2^2=\tau^{-1/2}G_\infty(s)\leq C\tau^{-1/2}.
\]
Since \(\int_0^1(1-t)^{-1/2}\,dt<\infty\),
\[
u^*\in L^\infty(0,1;L^2)\cap L^2(0,1;H^1),
\qquad
u^*\in L^\infty(0,1;L^3).
\]
The smooth solution satisfies the global energy equality on every compact subinterval of \([0,1)\), so it has the Leray–Hopf energy bounds.

The pressure estimate from the pressure-gauge lemma gives
\[
|p^*(t,x)|
\leq\frac{C}{\tau+|x|^2}.
\]
For a fixed spatial ball \(B_A\),
\[
\int_{B_A}|p^*(t,x)|^{3/2}\,dx
\leq C\int_0^A\frac{r^2}{(r^2+\tau)^{3/2}}\,dr
\leq C_A(1+|\log\tau|).
\]
The right-hand side is integrable in time near \(\tau=0\). Thus \(p^*\in L^{3/2}_{\mathrm{loc}}(\mathbb R^3\times(0,1))\).

Because \(u^*\) is smooth and satisfies Navier–Stokes on every compact subinterval of \(0\leq t<1\), its local energy equality holds there. The energy-class bounds and pressure integrability make it a suitable weak solution on \(\mathbb R^3\times(0,1)\).

## 6. Endpoint regularity contradiction

The Escauriaza–Seregin–Šverák endpoint theorem states that a suitable weak solution with
\[
u\in L^\infty(0,1;L^3(\mathbb R^3))
\]
is regular up to the terminal time \(t=1\).

This contradicts the manuscript's Lemma 4.2:
\[
\|\nabla u^*(t)\|_2\asymp(1-t)^{-1/4}\longrightarrow\infty.
\]
Therefore the assumption \(L_{\rm av}=0\) is impossible. Since \(L_{\rm av}\geq0\),
\[
\boxed{L_{\rm av}>0,\qquad L_{\rm int}=P L_{\rm av}>0.}
\]

## 7. Mathematical significance and limitations

This establishes a necessary condition for any profile satisfying the manuscript's smooth DSS hypotheses: its phase-averaged radial energy trace cannot vanish.

The argument uses the suitable-weak-solution endpoint theorem rather than assuming, without proof, that the profile belongs to a particular Kato mild-solution uniqueness class.

It does **not** construct the profile, reproduce the missing numerical certificate, or prove the full blow-up theorem. It rules out the zero-trace branch conditional on the profile and physical-solution statements in the manuscript. The certificate must still be independently verified.

The pressure estimate also gives the explicit time-integrability bound
\[
\int_0^\epsilon \log\!\left(\frac{A}{\sqrt{\tau}}\right)d\tau
=\epsilon\log\!\left(\frac{A}{\sqrt{\epsilon}}\right)+\frac{\epsilon}{2},
\]
for \(0<\epsilon\leq A^2\), so the pressure belongs to \(L^{3/2}\) up to the terminal time on every bounded spatial ball.

## References

- L. Escauriaza, G. A. Seregin, and V. Šverák, “\(L_{3,\infty}\)-solutions of Navier–Stokes equations and backward uniqueness,” *Russian Mathematical Surveys* 58 (2003), no. 2, 211–250.
- Alpöge–Buckmaster manuscript under audit, Proposition 4.1 and Lemma 4.2 (profile-to-physical solution and homogeneous-energy blow-up statements).
