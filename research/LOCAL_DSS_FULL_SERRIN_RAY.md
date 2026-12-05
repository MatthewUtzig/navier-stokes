# Local DSS concentration forces divergence throughout the Serrin-admissible region

**Date:** 2026-12-05

**Status:** Conditional corollary from a nonzero discretely self-similar profile orbit and a physical-solution transfer estimate. Under those hypotheses it excludes every Serrin-admissible norm with \(3<p\le\infty\), except that the \(p=3,q=\infty\) endpoint remains open to this argument. This is not a profile construction or a blow-up theorem.

## 1. Inputs and formal interfaces

Let \(X\) be the profile space and \(w:\mathbb R\to X\) a discretely self-similar orbit with period \(P>0\), recurring up to an orthogonal spatial rotation \(Q\in SO(3)\). Let
\[
V_\infty:X\longrightarrow L^6(\mathbb R^3)
\]
be the bounded global field-reading map, and for each finite radius \(r>0\) let \(V_r\) be its restriction to \(B_r\).

The argument uses the following hypotheses.

1. The orbit \(s\mapsto w(s)\) is strongly continuous in \(X\).
2. The profile recurrence is \(w(s+P)=\rho_Q(w(s))\), where \(Q(B_r)=B_r\).
3. There is a phase \(s_0\) with \(V_\infty(w(s_0))\ne0\) in \(L^6(\mathbb R^3)\). Since the balls \(B_r\) exhaust \(\mathbb R^3\), choose a finite \(r>0\) such that \(V_r(w(s_0))\ne0\).
4. For a physical solution \(u\) on \([0,1)\), the transfer estimate holds for \(s\ge s_*\):
\[
\|D_{e^{-s}}u(1-e^{-s})-w(s)\|_X
\le C e^{-\kappa s},
\qquad C,\kappa>0.
\]
Applying the bounded map \(V_r\) gives
\[
\|V_r(D_\mu u(t))-V_r(w(s))\|_{L^6(B_r)}
\le \|V_r\|\,C e^{-\kappa s},
\qquad \mu=1-t=e^{-s}.
\]
5. **Rotation covariance:** for the induced action \(\rho_Q\),
\[
V_\infty(\rho_Q x)=U_QV_\infty(x),
\qquad (U_Q f)(y)=Qf(Q^{-1}y).
\]
Since \(Q(B_r)=B_r\), \(|\det Q|=1\), and \(Q\) preserves vector norms, the restricted action is an isometry on \(L^p(B_r)\) for every finite \(p\ge1\).
6. **Dilation covariance:** the profile dilation is represented on velocity by
\[
V_\infty(D_\mu x)=\mathcal D_\mu V_\infty(x),
\qquad
(\mathcal D_\mu f)(y)=\sqrt{\mu}\,f(\sqrt{\mu}\,y).
\]
This identifies the rescaled profile-space field with the physical rescaling used in the similarity-scaling identity.

For the concrete frequency realization, the formal source contains the relevant ingredients:
- Strong orbit continuity is the field cont : Continuous w in MildFramework.IsOrbit in lean/Breakdown/Base/Framework.lean.
- The global field-reading map is Freq.velocity : X →L[ℝ] L6R in lean/Breakdown/FreqTr/Basic.lean.
- Rotation and dilation covariance are proved in lean/Breakdown/FreqTr/Realization.lean as velocityCov_holds.1 and velocityCov_holds.2.
- embeddedProfileOrbit_holds is assembled in lean/Breakdown/Profile/Orbit.lean; embeddedOrbitOfParts_holds in lean/Breakdown/Profile/OrbitParts.lean uses the nonzero profile hypothesis hne and Rlz.embed_ne_zero.
- Freq.velocityDecay_holds identifies the velocity of an embedded decay profile with the profile itself. It is a left-inverse on this embedded decay-profile class, hence gives the required injectivity there. This transfers nonzeroness to the global velocity field; exhaustion by finite balls then gives the required local L6 mass.

The formal interfaces must be instantiated in the actual certificate-to-profile chain. Merely defining these structures is not sufficient.

## 2. The range \(3<p<6\): local positivity and continuity

Fix \(3<p<6\). Since \(B_r\) has finite measure,
\[
L^6(B_r)\hookrightarrow L^p(B_r),
\qquad
\|f\|_{L^p(B_r)}
\le |B_r|^{1/p-1/6}\|f\|_{L^6(B_r)}.
\tag{2}
\]
Thus
\[
V_{r,p}:X\longrightarrow L^p(B_r)
\]
obtained by composing \(V_r\) with this embedding is bounded. Strong continuity of \(w\) makes
\[
F_p(s)=\|V_{r,p}(w(s))\|_{L^p(B_r)}
\]
continuous. Since \(V_r(w(s_0))\ne0\) in \(L^6(B_r)\), it is nonzero on a set of positive measure, and
\[
N_p:=F_p(s_0)>0.
\]
Choose \(0<\delta_p\le\delta_6\) such that
\[
F_p(s_0+\theta)\ge \frac{3N_p}{4}
\qquad (|\theta|\le\delta_p).
\tag{3}
\]

The recurrence must be passed through the field-reading map. Rotation covariance gives
\[
V_r(w(s+P))=U_QV_r(w(s)),
\]
so the local \(L^p(B_r)\) norm is periodic. Iterating gives the same lower bound on every translated phase window \(s_n+[-\delta_p,\delta_p]\), where \(s_n=s_0+nP\).

The transfer error also passes from \(L^6\) to \(L^p\) by (2):
\[
\|V_{r,p}(D_\mu u(t))-V_{r,p}(w(s))\|_{L^p(B_r)}
\le |B_r|^{1/p-1/6}\|V_r\|C e^{-\kappa s}.
\tag{4}
\]
For all sufficiently large \(n\), (4) is at most \(N_p/4\) throughout the \(n\)-th phase window. Combining (3) and (4),
\[
\|V_{r,p}(D_\mu u(t))\|_{L^p(B_r)}
\ge \frac{N_p}{2}.
\tag{5}
\]

The exact similarity dilation identity is
\[
\|u(t)\|_{L^p(B_{r\sqrt{\tau}})}
=\tau^{-\frac12+\frac{3}{2p}}
\|V_{r,p}(D_\mu u(t))\|_{L^p(B_r)},
\qquad \tau=1-t.
\]
Consequently, for every fixed \(3<p<6\), there is \(c_p>0\) such that
\[
\boxed{
\|u(t)\|_{L^p(B_{r\sqrt{\tau}})}
\ge c_p\tau^{-\frac12+\frac{3}{2p}}
}
\tag{6}
\]
on every sufficiently late band
\[
J_{n,p}=
\left[
1-e^{-(s_n-\delta_p)},\
1-e^{-(s_n+\delta_p)}
\right].
\]
The constants and phase widths may depend on \(p\); uniformity in \(p\) is not needed.

This is stronger than trying to obtain a lower \(L^p\) bound from the \(L^6\) bound alone. For \(p<6\), finite-volume Hölder gives an upper bound on \(L^p\) from \(L^6\), not the needed lower bound. The invalid shortcut can be exposed by a concentrating family: for nonzero \(\phi\in C_c^\infty(\mathbb R^3)\), let
\[
f_\varepsilon(x)=\varepsilon^{-1/2}\phi(x/\varepsilon).
\]
Then
\[
\|f_\varepsilon\|_6=\|\phi\|_6,\qquad
\|f_\varepsilon\|_\infty=\varepsilon^{-1/2}\|\phi\|_\infty,
\qquad
\|f_\varepsilon\|_p=\varepsilon^{3/p-1/2}\|\phi\|_p\longrightarrow0
\]
for \(3<p<6\). Thus fixed \(L^6\) mass and growing \(L^\infty\) do not force a positive \(L^p\) lower bound. The present proof instead uses nonzero local \(L^p\) mass at one profile phase, continuity, rotation covariance, and transfer-error control.

## 3. The range \(6\le p<\infty\): finite-volume monotonicity

For \(6\le p<\infty\), Hölder on the shrinking ball gives
\[
\|u(t)\|_{L^p(B_{r\sqrt{\tau}})}
\ge |B_{r\sqrt{\tau}}|^{1/p-1/6}
\|u(t)\|_{L^6(B_{r\sqrt{\tau}})}.
\]
Since \(|B_{r\sqrt{\tau}}|=|B_r|\tau^{3/2}\), the interval-wise \(L^6\) estimate from the preceding local-concentration note yields
\[
\|u(t)\|_{L^p(B_{r\sqrt{\tau}})}
\ge c_6|B_r|^{1/p-1/6}
\tau^{-\frac12+\frac{3}{2p}}.
\tag{7}
\]
Combining (6) and (7), for every finite \(p>3\) there are \(c_p,\delta_p>0\) such that
\[
\boxed{
\|u(t)\|_{L^p(\mathbb R^3)}
\ge c_p\tau^{-\frac12+\frac{3}{2p}}
}
\tag{8}
\]
on infinitely many disjoint physical-time bands accumulating at \(t=1\).

The same finite-volume estimate gives
\[
\|u(t)\|_{L^\infty(\mathbb R^3)}
\ge c_\infty(1-t)^{-1/2}
\tag{8a}
\]
on recurring bands.

## 4. Divergence throughout the Serrin-admissible region

For \(3<p<\infty\), set
\[
q_c(p)=\frac{2p}{p-3},
\qquad
\alpha_p=-\frac12+\frac{3}{2p}=-\frac1{q_c(p)}.
\]
The Serrin-admissible condition \(2/q+3/p\le1\), with finite \(q\), is exactly \(q\ge q_c(p)\). Define
\[
\gamma_{p,q}=-(q\alpha_p+1)=\frac{q}{q_c(p)}-1\ge0.
\]
Using (8), \(dt=e^{-s}ds\), and \(s=s_n+\theta\), every sufficiently late band satisfies
\[
\begin{aligned}
\int_{J_{n,p}}\|u(t)\|_{L^p(\mathbb R^3)}^q\,dt
&\ge c_p^q\int_{s_n-\delta_p}^{s_n+\delta_p}
e^{-(q\alpha_p+1)s}\,ds\\
&=c_p^q e^{\gamma_{p,q}s_n}
\int_{-\delta_p}^{\delta_p}e^{\gamma_{p,q}\theta}\,d\theta\\
&\ge 2\delta_p c_p^q e^{\gamma_{p,q}(s_n-\delta_p)}>0.
\end{aligned}
\]
At the critical line \(q=q_c(p)\), each band contributes a fixed positive amount. Above the critical line \(q>q_c(p)\), the contribution grows exponentially with \(n\). Summing over infinitely many disjoint bands gives
\[
u\notin L^q((t_0,1);L^p(\mathbb R^3))
\qquad(3<p<\infty,\ q_c(p)\le q<\infty).
\]
For \(q=\infty\), (8) has \(\alpha_p<0\), so the global \(L^p\) norm is unbounded on recurring bands and \(u\notin L^\infty_tL^p_x\).

For \(p=\infty\), (8a) has similarity exponent \(\alpha_\infty=-1/2\) and \(q_c(\infty)=2\). The same calculation proves non-membership for every \(2\le q<\infty\), and the pointwise lower bound also excludes \(q=\infty\).

Therefore, under the stated hypotheses,
\[
\boxed{
u\notin L^q((t_0,1);L^p(\mathbb R^3))
\quad\text{whenever }3<p\le\infty,\quad
\frac2q+\frac3p\le1,\quad 2\le q\le\infty.
}
\tag{9}
\]
The \(p=3,q=\infty\) endpoint is deliberately excluded: the local argument supplies only a positive, scale-invariant \(L^3\) lower bound, not divergence of the global \(L^\infty_tL^3_x\) norm. This fills the \(3<p<6\) gap left by the older \(p\ge6\) note and extends the result above the critical line.

## 5. Endpoints and limitations

- **\(p=3\):** The local-orbit argument gives a positive, time-uniform local \(L^3\) lower bound on recurring bands. It does not prove that the global \(L^\infty_tL^3_x\) norm is unbounded.
- **\(p=\infty\):** The finite-volume estimate gives \(\|u(t)\|_\infty\gtrsim(1-t)^{-1/2}\), excluding every Serrin-admissible time exponent \(q\ge2\). No endpoint regularity theorem is invoked.
- **Formal verification:** The exact-rational Python checker validates exponent identities, finite-volume powers, and the admissible \(q\)-range. It does not verify the functional-analytic argument, the profile, the transfer estimate, the numerical certificate, or the PDE solution. The X24-2 environment does not have the Lean toolchain installed, so no Lean build is claimed.
- **Certificate:** This supplies neither the missing Appendix B numerical certificate nor a replay of the external interval-arithmetic computation.
- **Construction:** This does not construct a profile, prove nonlinear stability, or establish matching to smooth finite-energy initial data.

**Classification:** conditional scaling and continuity corollary of the interval-wise local concentration lemma. The nonzero local profile mass, strong orbit continuity, rotation/dilation covariance, and transfer estimate force divergence throughout the Serrin-admissible region except the \(p=3,q=\infty\) endpoint. Profile existence, certificate verification, and perturbative matching remain independent proof obligations.
