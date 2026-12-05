# Relative-orthogonal DSS extension of the H^{-1} log-cylinder tail

**Date:** 2026-12-05
**Status:** conditional extension of the H^{-1} far-field argument. It removes the identity-isometry restriction and derives a fixed-phase shell trace for an orthogonal relative return map. It is not a profile construction or a blow-up proof.

## 1. Log-cylinder hypotheses

Let \(W(s,y)\) be a smooth backward similarity profile and define
\[
Y(s,\eta,\theta)
=e^{\eta+s/2}W(s,e^{\eta+s/2}\theta),
\qquad \theta\in\mathbb S^2.
\]
Assume relative DSS:
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3).
\tag{1.1}
\]

The H^{-1} tail argument in
DSS_LOG_PERIODIC_FAR_FIELD_PROFILE_20261205.md
provides the following slab estimates in the identity-isometry case. The estimates themselves are local consequences of the profile equation and the canonical pressure bound; their constants and norms are rotation invariant. We state them explicitly as hypotheses here, so the extension to \(Q\ne I\) is transparent.

For each unit slab \(C_a=[a,a+1]\times\mathbb S^2\), \(a\ge a_0\), and all \(s_2\ge s_1\ge0\), assume
\[
\|Y(s_2)-Y(s_1)\|_{H^{-1}(C_a)}
\le C e^{-2a-s_1},
\tag{1.2}
\]
\[
\|Y(s_2)-Y(s_1)\|_{H^1(C_a)}\le C,
\qquad
\|\nabla_{\eta,\theta}(Y(s_2)-Y(s_1))\|_{L^\infty(C_a)}
\le C.
\tag{1.3}
\]
The constants are independent of \(a,s_1,s_2\). The only change from the identity-isometry branch is the recurrence (1.1).


## 2. H^{-1} interpolation gives a uniform tail profile

For \(D=Y(s_2)-Y(s_1)\), interpolation between \(H^{-1}\) and \(H^1\) on the three-dimensional unit cylinder gives
\[
\|D\|_{L^2(C_a)}
\le \|D\|_{H^{-1}(C_a)}^{1/2}
     \|D\|_{H^1(C_a)}^{1/2}
\le C e^{-a-s_1/2}.
\]
The local Lipschitz-to-supremum inequality in dimension three is
\[
\|D\|_{L^\infty(C_a)}
\le C\|D\|_{L^2(C_a)}^{2/5}
       \|\nabla_{\eta,\theta}D\|_{L^\infty(C_a)}^{3/5}.
\]
Using (1.3),
\[
\boxed{
\|Y(s_2)-Y(s_1)\|_{L^\infty(C_a)}
\le C e^{-(2a+s_1)/5}.
}
\tag{2.1}
\]
Thus \(Y(s)\) is Cauchy in \(L^\infty(C_a)\) as \(s\to\infty\), on every fixed slab. The limits agree on overlaps and define a bounded profile tail \(F(\eta,\theta)\). Sending \(s_2\to\infty\) in (2.1) gives
\[
\|Y(s)-F\|_{L^\infty(C_a)}
\le C e^{-(2a+s)/5}.
\tag{2.2}
\]
Since \(\rho=\eta+s/2\), (2.2) implies
\[
V(s,\rho,\theta)
=F(\rho-s/2,\theta)+O(e^{-2\rho/5}),
\]
and hence
\[
\boxed{
W(s,r\theta)
=r^{-1}F(\log r-s/2,\theta)+O(r^{-7/5}).
}
\tag{2.3}
\]
The constants are uniform in \(s\ge0\) and \(\theta\). No pointwise estimate for \(\nabla q\) is used in this interpolation step; the pressure enters only through the H^{-1} slab estimate (1.2).


## 3. Relative DSS gives a half-periodic scalar trace

The recurrence (1.1) becomes
\[
Y(s+P,\eta,\theta)
=QY(s,\eta+P/2,Q^{-1}\theta).
\]
Passing to the limit \(s\to\infty\) in the slab topology gives the twisted tail relation
\[
\boxed{
F(\eta,\theta)=QF(\eta+P/2,Q^{-1}\theta).
}
\tag{3.1}
\]
The vector \(F\) need not be periodic. However, orthogonality of \(Q\) and invariance of spherical measure imply that
\[
g(\eta):=\int_{\mathbb S^2}|F(\eta,\theta)|^2\,d\theta
\quad\hbox{satisfies}\quad
\boxed{g(\eta+P/2)=g(\eta).}
\tag{3.2}
\]

Let the period-integrated spherical trace have a positive limit
\[
S(R):=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds
\longrightarrow L>0.
\tag{3.3}
\]
Here \(L=L_{\rm int}\); the period-averaged coefficient is \(L_{\rm av}=L/P\). For the candidate profile class, strict positivity is supplied conditionally by `DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md`.
From (2.3),
\[
RW(s,R\theta)=F(\log R-s/2,\theta)+O(R^{-2/5}).
\]
Consequently,
\[
\begin{aligned}
S(R)
&=\int_0^P g(\log R-s/2)\,ds+O(R^{-2/5})\\
&=2\int_{\log R-P/2}^{\log R}g(\eta)\,d\eta+O(R^{-2/5})\\
&=2\int_0^{P/2}g(\eta)\,d\eta+O(R^{-2/5}).
\end{aligned}
\]
Fix any \(\eta_*\ge a_0\). Since \(g\) is \(P/2\)-periodic, every full tail period has the same mass
\[
M_*:=\int_{\eta_*}^{\eta_*+P/2}g(\eta)\,d\eta.
\]
For \(R\) large enough that \(\log R-P/2\ge a_0\), the integral in the preceding display is exactly \(M_*\). Taking \(R\to\infty\) therefore gives
\[
\boxed{
\int_{\eta_*}^{\eta_*+P/2}g(\eta)\,d\eta=L/2.
}
\tag{3.4}
\]
Thus the positive period-averaged trace determines the same positive scalar log-shell mass for every tail phase, despite the twisted vector recurrence.


## 4. Fixed-phase shell trace and annular \(L^3\) mass

Fix \(\eta_*\ge a_0\) as in (3.4). For \(n\ge0\) and \(s\in[0,P)\), set
\[
J_n(s)=
\int_{\eta_*+nP/2}^{\eta_*+(n+1)P/2}
\int_{\mathbb S^2}|Y(s,\eta,\theta)|^2\,d\theta\,d\eta.
\]
The tail estimate (2.2) is \(O(e^{-nP/5})\) on this shell, with a constant depending on the fixed \(\eta_*\). Since \(F\) is bounded,
\[
J_n(s)
=\int_{\eta_*+nP/2}^{\eta_*+(n+1)P/2}g(\eta)\,d\eta+O(e^{-nP/5})
=L/2+O(e^{-nP/5}),
\tag{4.1}
\]
uniformly for \(s\in[0,P)\). Choose \(n_0\) so that
\[
J_n(s)\ge L/4,\qquad n\ge n_0,\quad 0\le s<P.
\tag{4.2}
\]

The relative recurrence gives the exact index shift
\[
J_n(s+P)=J_{n+1}(s).
\]
For \(s=s_0+kP\ge0\), \(s_0\in[0,P)\), \(k\ge0\), this implies
\[
J_n(s)=J_{n+k}(s_0)\ge L/4
\qquad(n\ge n_0).
\tag{4.3}
\]
In physical radial variables, the corresponding annulus is
\[
\mathcal A_{n,s}
=\left\{e^{\eta_*+nP/2+s/2}<|y|<e^{\eta_*+(n+1)P/2+s/2}\right\}.
\]
As \(V=rW=Y(s,\log r-s/2,\theta)\), Hölder on
\([nP/2,(n+1)P/2]\times\mathbb S^2\), whose measure is \(2\pi P\), yields
\[
\boxed{
\int_{\mathcal A_{n,s}}|W(s,y)|^3\,dy
\ge m_*:=\frac{(L/4)^{3/2}}{\sqrt{2\pi P}},
\qquad n\ge n_0,\quad s\ge0.
}
\tag{4.4}
\]
Reducing \(s\) modulo \(P\) preserves radial \(L^3\) integrals. Summing the disjoint shells at a representative phase \(s_0\in[0,P)\) gives
\[
\boxed{
\int_{B_R}|W(s,y)|^3\,dy
\ge c_0\log R-O(1),
\qquad c_0:=\frac{2m_*}{P}>0,
}
\tag{4.5}
\]
uniformly in physical similarity phase \(s\ge0\).

## 5. Scope and significance

This extension shows that the H^{-1} far-field mechanism is compatible with any orthogonal relative DSS return map. The vector tail is twisted-periodic, while its scalar angular energy is genuinely \(P/2\)-periodic. Therefore the fixed-phase shell and all-phase \(L^3\) conclusions do not require \(Q=I\).

The result assumes the H^{-1}/H^1/Lipschitz slab estimates (1.2)–(1.3) and the positive radial-trace limit (3.3). The zero-trace exclusion and the profile-existence/certificate arguments remain separate proof obligations. Combined with a valid global \(\dot H^1\) tracking theorem, (4.5) supplies the profile-side input for the conditional shrinking-ball concentration result.

No numerical certificate is checked here, and no unforced blow-up theorem is claimed.


## 6. Conditional all-time \(L^\infty\) blow-up lower bound

Suppose the candidate finite-energy solution also satisfies the global rescaled tracking estimate
\[
\|\nabla_y(U(s)-W(s))\|_2\le C e^{-\kappa s},
\qquad 0<\kappa<1/4,
\]
with \(s=\log(T/(T-t))\) and
\[
U(s,y)=\sqrt{T-t}\,u(t,x_0+\sqrt{T-t}\,y).
\]
Sobolev and Hölder imply
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le C R^{1/2}e^{-\kappa s}.
\]
Choose \(R_s=e^{2\kappa s}s^{-\beta}\), \(\beta>0\). The tracking error is \(O(s^{-\beta/2})=o(1)\), while (4.5) gives profile cubic mass \(c_0\log R_s-O(1)\). Therefore
\[
\int_{B_{R_s}}|U(s,y)|^3\,dy
\ge 2\kappa c_0s+o(s).
\]
Returning to physical variables, with
\[
\rho(t)=\sqrt{T-t}\,R_s
=T^{2\kappa}(T-t)^{1/2-2\kappa}
\left(\log\frac{T}{T-t}\right)^{-\beta},
\]
gives
\[
\int_{|x-x_0|<\rho(t)}|u(t,x)|^3\,dx
\ge 2\kappa c_0\log\frac{T}{T-t}
+o\!\left(\log\frac{T}{T-t}\right).
\]
Since the volume of this ball is \(O(\rho(t)^3)\), the localized \(L^3\)-to-\(L^\infty\) inequality yields the pointwise lower bound
\[
\boxed{
\|u(t)\|_{L^\infty(B_{\rho(t)}(x_0))}
\ge c\,(T-t)^{-1/2+2\kappa}
\left(\log\frac{T}{T-t}\right)^{\beta+1/3}
}
\]
for all sufficiently late times, with a constant depending on the profile and tracking bounds.

This is a conditional lower blow-up rate, not a construction. It requires the profile hypotheses, \(L>0\), and the global \(\dot H^1\) tracking estimate.
