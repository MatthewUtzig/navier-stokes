# Strict positivity of the DSS spherical trace via local ESS regularity

**Status:** conditional analytic theorem under the first-order profile-tail, canonical-pressure, log-annular time-modulus, and spherical-trace hypotheses. It corrects the finite-part sign/positivity inference. It does not verify the numerical certificate or the paper's weak-to-smooth upgrade.

## 1. Hypotheses and claim

Let \(W,q\) be a nonzero smooth backward discretely self-similar profile on \(\mathbb R^3\):
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with period \(P>0\) up to an orthogonal map \(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume the uniform first-order tails
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2}.
\]
Use the canonical whole-space Riesz pressure, normalized up to a function of \(s\), and the canonical pressure-value estimate
\[
|q(s,y)-c(s)|\le C_q(1+|y|)^{-2}.
\]
Assume the uniform log-annular time-modulus lemma:
\[
\|Z(s)-Z(s')\|_{L^\infty(D_a)}
 \le C|s-s'|^{1/5},
\quad
Z(s,\rho,\theta)=e^\rho W(s,e^\rho\theta),
\]
on every sufficiently far-out fixed-width log annulus
\(D_a=(a-1,a+1)\times\mathbb S^2\), with a constant independent of \(a\). This is the conditional estimate in
DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md; it uses the canonical-pressure \(H^{-1}\) estimate and only the first-order tail envelope.

Finally assume the period-averaged spherical trace law
\[
S(R):=\int_0^P\int_{\mathbb S^2}|RW(s,R\theta)|^2\,d\theta\,ds
=L+O(R^{-2}),\qquad L\ge0.
\]
Then **\(L>0\)**.

The trace law is a separate energy-flux result. Strict positivity uses a critical-space regularity contradiction, not the finite-part energy constant alone.

## 2. Zero trace forces a stronger velocity tail

Suppose for contradiction that \(L=0\). For \(R\ge1\), set
\[
Z_R(s,\theta)=RW(s,R\theta),
\qquad (s,\theta)\in[0,P]\times\mathbb S^2.
\]
Then
\[
\|Z_R\|_{L^2([0,P]\times\mathbb S^2)}^2=S(R)\le CR^{-2}.
\tag{1}
\]
The first-order spatial tail gives a uniform angular Lipschitz bound:
\[
|D_\theta Z_R|\le R^2|\nabla W(s,R\theta)|\le C.
\]
The log-annular time-modulus lemma gives, on the slice \(\rho=\log R\),
\[
|Z_R(s,\theta)-Z_R(s',\theta)|
\le C|s-s'|^{1/5}.
\tag{2}
\]

Let \(A_R=\|Z_R\|_\infty\). Equations (1)--(2) and the angular Lipschitz bound first imply \(A_R\to0\): if \(A_R\) stayed above a positive number, a time interval of fixed length and an angular disk of fixed radius around a maximum point would carry a fixed positive \(L^2\) mass.

For large \(R\), take a maximum point \((s_R,\theta_R)\). The time modulus (2) keeps \(|Z_R|\ge A_R/2\) on a time interval of length comparable to \(A_R^5\). The angular Lipschitz bound keeps \(|Z_R|\ge A_R/2\) on a spherical disk of radius comparable to \(A_R\), whose two-dimensional area is comparable to \(A_R^2\). Periodicity handles a maximum at the endpoint of \([0,P]\). The product cylinder therefore has three-dimensional measure at least \(cA_R^7\), and
\[
\|Z_R\|_2^2\ge cA_R^2A_R^7=cA_R^9.
\]
Combining with (1),
\[
A_R\le CR^{-2/9}.
\]
Consequently
\[
\boxed{|W(s,y)|\le C(1+|y|)^{-11/9}}
\tag{3}
\]
uniformly in similarity time. In particular,
\[
\sup_s\|W(s)\|_3^3
\le C+C\int_1^\infty r^{2-11/3}\,dr<\infty.
\tag{4}
\]
The common integrable majorant in (3), together with smoothness on compact sets, also gives continuity of \(s\mapsto W(s)\) in \(L^3\). Orthogonal DSS recurrence preserves the \(L^3\) norm, so (4) holds for all \(s\in\mathbb R\).

## 3. Pressure and local finite-energy bounds

Let \(F=W\otimes W\). From (3) and the first derivative tail,
\[
|F(y)|\le C(1+|y|)^{-22/9},
\qquad
|\nabla F(y)|\le C(1+|y|)^{-29/9}.
\]
The canonical pressure is \(q_R=\mathcal R_i\mathcal R_jF_{ij}\). The double-Riesz kernel has degree \(-3\) and zero spherical mean. Splitting its integral into the near region (subtract \(F(x)\)), the inner region \(|y|<|x|/2\), the comparable annulus, and the outer region gives
\[
|q_R(s,x)|\le C(1+|x|)^{-20/9}.
\tag{5}
\]
Indeed, the near contribution is bounded by
\(|x|^{-29/9}\int_0^{|x|}d\rho=O(|x|^{-20/9})\);
the inner, comparable, outer, and local delta contributions have the same or faster decay. Since
\[
2-\frac32\frac{20}{9}=-\frac43<-1,
\]
(5) gives \(q_R\in L^\infty_sL^{3/2}_y\). The pressure-value estimate implies that \(q-c(s)\to0\) at infinity; \(q_R\to0\) as well. Their difference is an entire harmonic function with a finite limit at infinity, hence a spatial constant. Fixing the pressure gauge identifies \(q\) with \(q_R\).

For \(\tau=T-t\), define
\[
u(t,x)=\tau^{-1/2}W\!\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right),
\qquad
p(t,x)=\tau^{-1}q\!\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right).
\]
Critical scaling and (4)--(5) give
\[
u\in L^\infty_tL^3_x,\qquad p\in L^\infty_tL^{3/2}_x
\quad (t<T).
\]
The tail (3) yields, on each fixed spatial ball \(B_A\),
\[
\|u(t)\|_{L^2(B_A)}^2
\le C_A\tau^{1/2}\left(1+(A/\sqrt\tau)^{5/9}\right)
\le C_A'\tau^{2/9}.
\tag{6}
\]
The first derivative tail gives
\[
\|\nabla u(t)\|_{L^2(B_A)}^2
\le \tau^{-1/2}\sup_s\|\nabla W(s)\|_2^2
\le C\tau^{-1/2},
\tag{7}
\]
which is integrable in time near \(T\). Thus \(u\) has local finite energy up to \(T\) and \(u(t)\to0\) strongly in \(L^2_{\rm loc}\).

Extend \(u,p\) by zero for \(t\ge T\). The strong local \(L^2\) convergence removes the time-boundary term in the weak formulation. The nonlinear and pressure fluxes are locally integrable because \(u\in L^\infty L^3\) and \(p\in L^\infty L^{3/2}\); the viscous term is integrable by (7). The zero extension therefore satisfies the Navier--Stokes equations distributionally across \(T\), with
\[
u\in L_{2,\infty}^{\rm loc}\cap L^2_{\rm loc}(dt;W^{1,2}_{\rm loc}),
\qquad p\in L^{3/2}_{\rm loc},
\qquad u\in L^\infty_tL^3_x.
\]
These are the hypotheses of the local endpoint regularity theorem of Escauriaza--Seregin--Šverák, Theorem 1.4: the velocity is Hölder continuous near \((T,0)\).

## 4. Nontriviality contradicts local Hölder regularity

Choose \(s_0,y_1\) with \(W(s_0,y_1)\ne0\). Since \(W(s_0,\cdot)\) decays at infinity, choose \(y_2\) sufficiently far away that
\[
\delta:=|W(s_0,y_1)-W(s_0,y_2)|>0.
\]
Set \(s_n=s_0+nP\), \(\tau_n=Te^{-s_n}\), \(t_n=T-\tau_n\), and
\[
x_{i,n}:=\sqrt{\tau_n}\,Q^ny_i,\qquad i=1,2.
\]
Both spatial points tend to the origin. DSS covariance gives
\[
W(s_n,Q^ny_i)=Q^nW(s_0,y_i),
\]
so the physical velocity difference is exactly
\[
|u(t_n,x_{1,n})-u(t_n,x_{2,n})|
=\tau_n^{-1/2}\delta\longrightarrow\infty.
\]
On the other hand,
\[
|x_{1,n}-x_{2,n}|=\sqrt{\tau_n}|y_1-y_2|.
\]
The local ESS theorem gives a parabolically Hölder continuous representative near \((T,0)\), with some exponent \(\alpha>0\). For all sufficiently large \(n\), both points lie in its regularity cylinder, and hence
\[
|u(t_n,x_{1,n})-u(t_n,x_{2,n})|
\le C|x_{1,n}-x_{2,n}|^\alpha
=C|y_1-y_2|^\alpha\tau_n^{\alpha/2}
\longrightarrow0,
\]
a contradiction. Therefore \(L\ne0\), and since \(L\ge0\), **\(L>0\)**.

## 5. Exact logical boundary

- The finite-part identity gives \(L\ge0\) and an expansion of the form \(E(R)=LR+4\nu G_\infty+O(R^{-1})\).
- If \(L=0\), this is compatible with \(G_\infty>0\). Nonnegativity of \(E(R)\) alone does **not** force \(G_\infty=0\).
- Strict positivity instead uses the PDE: zero trace, the log-annular \(H^{-1}\)-to-\(L^\infty\) time modulus, anisotropic phase-sphere interpolation, local endpoint regularity, and nontrivial DSS recurrence.
- The argument applies under the first-order tail and canonical-pressure hypotheses stated above, plus the cited log-annular time-modulus lemma. It does not itself establish the certificate, the weak-to-smooth upgrade, or a numerical lower bound \(L_0\le L\).
- Any later finite-Lorentz or tangent estimate requiring a quantitative \(L_0\) must still obtain that lower bound from independently verified data.

## References

- DSS_LOG_ANNULAR_HMINUS1_TIME_DERIVATIVE_20261205.md (uniform local \(H^{-1}\) time-derivative estimate and \(1/5\)-Hölder time modulus).
- ZERO_TRACE_CANONICAL_PRESSURE_HMINUS1_20261205.md (canonical-pressure \(H^{-1}\) estimate).
- L. Escauriaza, G. A. Seregin and V. Šverák, “\(L_{3,\infty}\)-solutions of the Navier--Stokes equations and backward uniqueness,” *Russian Math. Surveys* 58:2 (2003), 211--250, Theorem 1.4.
