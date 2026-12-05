# Aubin–Lions extraction of a nonzero DSS velocity tangent and quadratic drift closure

**Date:** 2026-12-05
**Status:** conditional compactness theorem; no profile-existence or blow-up theorem is claimed.
**Purpose:** obtain a nonzero far-field velocity tangent with strong local \(L^2\) and \(L^3\) convergence, then use that strong compactness to pass the period-averaged quadratic similarity-drift term. This closes one specific defect identified in the weak-* tangent analysis.

## 1. Hypotheses and established inputs

Let \(W(s,y)\) be a smooth divergence-free solution of the unforced backward profile equation
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with relative period \(P>0\) and rotation \(Q\in SO(3)\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the uniform first-order tails
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2}.
\]
Use the canonical whole-space Riesz pressure, with no additional nonconstant harmonic pressure gradient, and the uniform local \(H^{-1}\) estimate for similarity-time derivatives in
[DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md](DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md). The \(r^{-1}\) tail and smooth compact core give \(\sup_s\|W(s)\|_4<\infty\), as required by the pressure estimate.

Define the period-averaged spherical trace
\[
S(R)=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds.
\]
Assume the strong-profile hypotheses of
[CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md](CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md) and
[QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md](QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md). For every nonzero profile in this class, those results give a number \(L>0\) and a radius \(R_*\ge1\) such that
\[
|S(R)-L|\le C_{\rm tr}R^{-2},
\qquad
S(R)\ge L/2\quad(R\ge R_*).
\]
This is an every-sphere lower bound, stronger than selecting one good radius in each dyadic shell.

## 2. A fixed log-annulus with positive mass

Set
\[
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),
\qquad \theta\in\mathbb S^2.
\]
The first-order tails imply the uniform spatial envelope
\[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le M
\]
on the exterior logarithmic cylinder.

Fix \(J=(-1/2,1/2)\), choose
\[
\rho_0>\log R_*+1/2,
\qquad \rho_n=\rho_0+2n,
\]
and define
\[
Z_n(s,\sigma,\theta)=Z(s,\rho_n+\sigma,\theta),
\qquad (s,\sigma,\theta)\in K:=(0,P)\times J\times\mathbb S^2.
\]
For every \(\sigma\in J\), the corresponding physical radius is at least \(R_*\), and
\[
\int_0^P\int_{\mathbb S^2}|Z_n(s,\sigma,\theta)|^2\,d\theta\,ds
=S(e^{\rho_n+\sigma})\ge L/2.
\]
Since \(|J|=1\), integration in \(\sigma\) gives
\[
\boxed{\int_K|Z_n|^2\,ds\,d\sigma\,d\theta\ge L/2.}
\tag{1}
\]
The physical annuli corresponding to the \(Z_n\) are pairwise disjoint: their logarithmic centers are separated by \(2\), while each has logarithmic width \(1\).

The envelope gives a uniform bound
\[
\sup_n\|Z_n\|_{L^2(0,P;H^1(J\times\mathbb S^2))}<\infty.
\tag{2}
\]

## 3. Aubin–Lions compactness

Let \(D_a=(a-1,a+1)\times\mathbb S^2\). The annular time-derivative estimate in
[DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md](DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md) gives
\[
\|\partial_s Z(s)\|_{H^{-1}(D_a)}
\le C\left[
M+\nu M e^{-2(a-1)}
+M^2e^{-2(a-1)}
+e^{-3a/2}\sup_s\|W(s)\|_4^2
\right].
\]
The constant is independent of the annulus center \(a\). Restricting from \(D_{\rho_n}\) to \(J\times\mathbb S^2\), which is compactly contained in \(D_{\rho_n}\), therefore yields
\[
\sup_n\|\partial_s Z_n\|_{L^2(0,P;H^{-1}(J\times\mathbb S^2))}<\infty.
\tag{3}
\]
No pointwise second-derivative bound is used: the Laplacian is transferred to the test function in the cited weak-form estimate.

On the compact cylinder,
\[
H^1(J\times\mathbb S^2)\Subset L^2(J\times\mathbb S^2)
\hookrightarrow H^{-1}(J\times\mathbb S^2).
\]
The Aubin–Lions–Simon compactness theorem applied to (2)–(3) gives a subsequence and a limit \(Z_\infty\) such that
\[
Z_n\longrightarrow Z_\infty
\quad\hbox{strongly in }L^2(K).
\tag{4}
\]
The uniform \(L^\infty\) envelope passes to the limit, so
\[
\|Z_n-Z_\infty\|_{L^\infty(K)}\le 2M.
\]
Consequently
\[
\boxed{
\|Z_n-Z_\infty\|_{L^3(K)}^3
\le 2M\|Z_n-Z_\infty\|_{L^2(K)}^2
\longrightarrow0.
}
\tag{5}
\]
Thus the convergence is strong in both local \(L^2\) and local \(L^3\).

## 4. The tangent is quantitatively nonzero

Strong \(L^2\) convergence and (1) imply
\[
\boxed{\int_K|Z_\infty|^2\ge L/2>0.}
\tag{6}
\]
In particular, \(Z_\infty\) is a nonzero velocity blow-down tangent. Since the sequence is uniformly bounded in \(L^\infty\), strong \(L^2\) convergence also identifies its local weak-* \(L^\infty\) limit.

There is a quantitative \(L^3\) lower bound. The measure of \(K\) is \(4\pi P\), so Hölder gives
\[
\int_K|Z_\infty|^3
\ge \frac{\left(\int_K|Z_\infty|^2\right)^{3/2}}{(4\pi P)^{1/2}}
\ge \frac{(L/2)^{3/2}}{(4\pi P)^{1/2}}.
\]
Equivalently,
\[
\boxed{
\left(\int_K|Z_\infty|^3\right)^2
\ge \frac{L^3}{32\pi P}
\ge \frac{7L^3}{704P},
}
\tag{7}
\]
where the final rational lower bound uses \(\pi<22/7\).

For a tangent on all compact logarithmic slabs, repeat the same local compactness argument on an increasing sequence of \(\sigma\)-intervals and take a diagonal subsequence. The nonzero lower bound on \(J\) persists. The DSS rotation relation passes to the limit in distributions after extracting on bounded similarity-time intervals.

## 5. Strong compactness closes the averaged quadratic drift defect

The weak-* tangent argument alone does not pass products such as \(Z_n\cdot\partial_\sigma Z_n\) to the limit. Here it does.

The spatial derivative envelope gives, after another subsequence,
\[
\partial_\sigma Z_n\rightharpoonup^*
\partial_\sigma Z_\infty
\quad\hbox{locally in }L^\infty.
\]
For every smooth compactly supported test function \(\varphi\), write
\[
\begin{aligned}
&\int_K\varphi\,
  (Z_n\cdot\partial_\sigma Z_n
   -Z_\infty\cdot\partial_\sigma Z_\infty)\\
&=\int_K\varphi\,(Z_n-Z_\infty)\cdot\partial_\sigma Z_n
 +\int_K\varphi\,Z_\infty\cdot
   (\partial_\sigma Z_n-\partial_\sigma Z_\infty).
\end{aligned}
\]
The first term tends to zero by strong \(L^2\) convergence and the uniform \(L^\infty\) derivative bound. The second tends to zero by weak-* convergence, since \(\varphi Z_\infty\in L^1(K)\). Hence
\[
\boxed{
Z_n\cdot\partial_\sigma Z_n
\longrightarrow
Z_\infty\cdot\partial_\sigma Z_\infty
\quad\hbox{in distributions on }K.
}
\tag{8}
\]

Now define
\[
M_n(\sigma)=\int_0^P\int_{\mathbb S^2}|Z_n|^2\,d\theta\,ds
=S(e^{\rho_n+\sigma}).
\]
The quantitative trace law implies \(M_n\to L\) uniformly on \(J\). Strong \(L^2(K)\) convergence implies \(M_n\to M_\infty\) in \(L^1(J)\), where
\[
M_\infty(\sigma)=\int_0^P\int_{\mathbb S^2}|Z_\infty|^2\,d\theta\,ds.
\]
Thus \(M_\infty=L\) almost everywhere. Using (8) and the distributional identity
\[
\int_0^P\int_{\mathbb S^2}
Z_\infty\cdot\partial_\sigma Z_\infty\,d\theta\,ds
=\frac12\partial_\sigma M_\infty,
\]
we obtain
\[
\boxed{
\int_0^P\int_{\mathbb S^2}
Z_\infty\cdot\partial_\sigma Z_\infty\,d\theta\,ds=0
\quad\hbox{in }\mathcal D'(J).
}
\tag{9}
\]

For \(r=e^{\rho_n+\sigma}\) and \(Z_n=rW(s,r\theta)\), the similarity-drift density satisfies
\[
|W|^2+W\cdot(y\cdot\nabla W)
=r^{-2}Z_n\cdot\partial_\sigma Z_n.
\]
Therefore (9) rules out a nonzero period- and sphere-averaged quadratic drift defect in this tangent limit. This closes the specific strong-compactness gap identified in
[DSS_VELOCITY_TANGENT_LIOUVILLE.md](DSS_VELOCITY_TANGENT_LIOUVILLE.md).

## 6. Relation to the other DSS results

The nonzero tangent is compatible with the weak vorticity transport theorem in
[DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md](DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md). Combining that theorem with the harmonic Liouville argument in
[DSS_VELOCITY_TANGENT_LIOUVILLE.md](DSS_VELOCITY_TANGENT_LIOUVILLE.md) gives the velocity-level transport law
\[
(\partial_s+\tfrac12\partial_\sigma)Z_\infty=0
\]
in distributions, and hence a log-periodic tangent modulo the DSS rotation.

The nonzero-tangent result can also be inserted into
[NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md](NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md), which gives essential unboundedness of the profile's strong \(L^3\) norm. Independently, the direct logarithmic \(L^3\) lower bound in
[DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md](DSS_CRITICAL_L3_LOGARITHMIC_LOWER_BOUND.md) already gives that endpoint obstruction. The new result's additional value is the nonzero strong-\(L^3_{\rm loc}\) tangent and the quadratic drift-defect passage, not a new blow-up theorem.

## 7. Scope and remaining obligations

- This is conditional on the smooth DSS profile, its uniform first-order tails, canonical Riesz pressure, the annular \(H^{-1}\) time-derivative estimate, and the quantitative every-sphere trace law.
- The compactness argument does not establish existence of the profile or validate the Alpöge–Buckmaster numerical certificate.
- Equation (9) closes only the period- and sphere-averaged quadratic similarity-drift defect on fixed log-annuli. It does not by itself pass every pressure, viscous, nonlinear, or cutoff-boundary term in a global energy identity.
- The profile-level conclusion does not independently establish a finite-energy physical solution or prove finite-time blow-up.
- The companion exact-rational checker verifies the scalar mass, Hölder, disjoint-annulus and \(L^2\)-to-\(L^3\) bookkeeping only. It does not prove Aubin–Lions compactness, the PDE estimates, or profile existence.

**Research conclusion:** under the stated profile hypotheses, every sufficiently remote log-annulus has positive \(L^2\) mass. Aubin–Lions converts this into a nonzero strong-\(L^3_{\rm loc}\) velocity tangent. That stronger convergence is sufficient to pass the averaged quadratic drift product and eliminate its tangent-level defect.
