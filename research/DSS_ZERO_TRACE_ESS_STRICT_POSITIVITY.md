# Strict positivity of the DSS spherical trace via local ESS regularity

**Status:** conditional analytic theorem under the smooth profile and spherical-trace hypotheses. This corrects the finite-part sign/positivity inference; it does not verify the numerical certificate or the weak-to-smooth upgrade.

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
Assume uniformly in \((s,y)\)
\[
|D_y^jW(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
Assume the period-averaged spherical trace law
\[
S(R):=\int_0^P\int_{\mathbb S^2}|RW(s,R\theta)|^2\,d\theta\,ds
=L+O(R^{-2}),\qquad L\ge0.
\]
Then **\(L>0\)**.

The trace law is a separate energy-flux result. Strict positivity uses a critical-space regularity contradiction, not the finite-part energy constant alone.

## 2. Zero trace forces a uniformly bounded critical \(L^3\) norm

Suppose for contradiction that \(L=0\). Put
\[
Z_R(s,\theta)=RW(s,R\theta),
\qquad (s,\theta)\in[0,P]\times\mathbb S^2.
\]
Then
\[
\|Z_R\|_{L^2([0,P]\times\mathbb S^2)}^2=S(R)\le CR^{-2}.
\tag{1}
\]

The profile equation and the assumed derivative/pressure bounds give
\[
|\partial_sW(s,y)|\le C(1+|y|)^{-1}.
\]
Consequently
\[
|\partial_s Z_R|\le C,
\qquad |D_\theta Z_R|\le R^2|\nabla W(s,R\theta)|\le C.
\]
Thus \(Z_R\) has a Lipschitz constant independent of \(R\) on the fixed three-dimensional compact cylinder \([0,P]\times\mathbb S^2\).

Write \(A_R=\|Z_R\|_\infty\). Equi-Lipschitz continuity and (1) first imply \(A_R\to0\): otherwise a fixed-radius ball around a maximum point would carry a fixed positive \(L^2\) mass. For large \(R\), a ball of radius comparable to \(A_R/M\) lies below the injectivity radius, and \(|Z_R|\ge A_R/2\) on that ball. Its three-dimensional volume is bounded below by a constant times \((A_R/M)^3\). Hence
\[
\|Z_R\|_2^2\ge cA_R^2(A_R/M)^3,
\qquad
A_R\le C M^{3/5}\|Z_R\|_2^{2/5}
\le C R^{-2/5}.
\]
It follows that
\[
\boxed{|W(s,y)|\le C(1+|y|)^{-7/5}}
\tag{2}
\]
uniformly in similarity time. In particular,
\[
\sup_s\|W(s)\|_3^3
\le C+C\int_1^\infty r^{2-21/5}\,dr<\infty.
\tag{3}
\]
The common integrable majorant in (2), together with smoothness on compact sets, also gives continuity of \(s\mapsto W(s)\) in \(L^3\). Orthogonal DSS recurrence preserves the \(L^3\) norm, so the bound holds for all \(s\in\mathbb R\).

## 3. Pressure and local finite-energy bounds

Let \(F=W\otimes W\). From (2) and the first derivative profile bound,
\[
|F(y)|\le C(1+|y|)^{-14/5},
\qquad |\nabla F(y)|\le C(1+|y|)^{-17/5}.
\]
The canonical pressure is \(q_R=\mathcal R_i\mathcal R_jF_{ij}\), up to a function of time. The double-Riesz kernel has degree \(-3\) and zero spherical mean. Splitting its integral into the near region (subtract \(F(x)\)), the inner region \(|y|<|x|/2\), the comparable annulus, and the outer region gives
\[
|q_R(s,x)|\le C(1+|x|)^{-12/5}.
\tag{4}
\]
For example, the near-region contribution is bounded by
\(|x|^{-17/5}\int_0^{|x|}d\rho=O(|x|^{-12/5})\); the other three contributions are \(O(|x|^{-14/5})\). The pressure-gradient hypothesis implies that the profile pressure has a spatial limit at infinity. After fixing the pressure gauge, it agrees with the canonical Riesz pressure. Thus (4) applies to \(q\), and
\[
\sup_s\|q(s)\|_{3/2}<\infty.
\]

For \(\tau=T-t\), define
\[
u(t,x)=\tau^{-1/2}W\!\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right),
\qquad
p(t,x)=\tau^{-1}q\!\left(\log\frac{T}{\tau},\frac{x}{\sqrt\tau}\right).
\]
Critical scaling and (3)--(4) give
\[
u\in L^\infty_tL^3_x,
\qquad p\in L^\infty_tL^{3/2}_x
\quad (t<T).
\]
On each fixed spatial ball, the improved velocity tail gives
\[
\|u(t)\|_{L^2(B_A)}^2\le C_A\tau^{2/5},
\]
while the original gradient decay gives
\[
\|\nabla u(t)\|_{L^2(B_A)}^2
\le \tau^{-1/2}\sup_s\|\nabla W(s)\|_2^2
\le C\tau^{-1/2}.
\]
The latter is integrable in time near \(T\). Hence \(u\) has local finite energy up to \(T\), and \(u(t)\to0\) strongly in \(L^2_{\rm loc}\).

Extend \(u,p\) by zero for \(t\ge T\). The strong local \(L^2\) convergence removes the time-boundary term in the weak formulation. The nonlinear and pressure fluxes are locally integrable because \(u\in L^\infty L^3\) and \(p\in L^\infty L^{3/2}\); the viscous term is integrable by the local gradient bound. Thus the zero extension satisfies the Navier--Stokes equations distributionally across \(T\), with
\[
u\in L_{2,\infty}^{\rm loc}\cap L^2_{\rm loc}(dt;W^{1,2}_{\rm loc}),
\qquad p\in L^{3/2}_{\rm loc},
\qquad u\in L^\infty_tL^3_x.
\]
These are the hypotheses of the local endpoint regularity theorem of Escauriaza--Seregin--Šverák, Theorem 1.4: the velocity is Hölder continuous near \((T,0)\). The Hölder conclusion alone is sufficient for the contradiction below.

## 4. Nontriviality contradicts local Hölder regularity

Choose \(s_0,y_1\) with \(W(s_0,y_1)\ne0\). Since \(W(s_0,\cdot)\) decays at infinity, choose \(y_2\) sufficiently far away that
\[
\delta:=|W(s_0,y_1)-W(s_0,y_2)|>0.
\]
Set \(s_n=s_0+nP\), \(\tau_n=Te^{-s_n}\), \(t_n=T-\tau_n\), and
\[
x_{i,n}:=\sqrt{\tau_n}\,Q^n y_i,\qquad i=1,2.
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
- Strict positivity instead uses the PDE: zero trace, phase-sphere Lipschitz control, local endpoint regularity, and nontrivial DSS gradient concentration.
- The argument applies to the smooth profile class above. It does not itself establish the certificate, the weak-to-smooth upgrade, or a numerical lower bound \(L_0\le L\).
- Any later finite-Lorentz or tangent estimate requiring a quantitative \(L_0\) must still obtain that lower bound from independently verified data.

## References

- L. Escauriaza, G. A. Seregin and V. Šverák, “\(L_{3,\infty}\)-solutions of the Navier--Stokes equations and backward uniqueness,” *Russian Math. Surveys* 58:2 (2003), 211--250, Theorem 1.4.
- L. Escauriaza, G. A. Seregin and V. Šverák, “On smoothness of suitable weak solutions to the Navier--Stokes equations,” *J. Math. Sci.* 130 (2005), 4884--4892.
