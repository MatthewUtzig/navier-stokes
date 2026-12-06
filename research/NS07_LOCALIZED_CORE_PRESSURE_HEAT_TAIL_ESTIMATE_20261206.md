# Localized DSS core: exterior pressure and heat-tail decoupling

**Task:** NS-07-S1 (localized-core / outer-tail gluing)  
**Date:** 2026-12-06  
**Status:** conditional kernel estimates; not a nonlinear stability theorem or a finite-energy blow-up construction.

## 1. Setup

Let \(u(t,x)\) be divergence-free on \([0,T_0]\times\mathbb R^3\) and suppose, uniformly in time,
\[
|u(t,x)|\le \frac{C_0}{1+|x|}.
\tag{1.1}
\]
Choose a smooth radial cutoff \(\chi_R\) with
\[
0\le\chi_R\le1,\qquad
\chi_R=1\text{ on }B_R,\qquad
\chi_R=0\text{ outside }B_{2R}.
\]
Set \(u^R=\chi_Ru\) and
\[
F_R=u\otimes u-u^R\otimes u^R=(1-\chi_R^2)u\otimes u.
\]
Note that \(u^R\) is generally **not divergence-free**. For the kernel comparison below, define the quadratic pressure functional \(\Pi[v]=R_iR_j(v_i v_j)\) for any vector field \(v\). The quantity \(\Pi[u^R]\) is a comparison functional, not asserted to be the actual Navier–Stokes pressure of a truncated solution.
Then \(F_R\) is supported in \(\{|y|\ge R\}\) and
\[
|F_R(t,y)|\le C_0^2(1+|y|)^{-2}.
\tag{1.2}
\]

The purpose is to quantify how much the omitted exterior tail changes the instantaneous pressure and linear heat evolution inside a smaller core.

## 2. Pressure tail estimate

Use the canonical pressure
\[
p[u]=R_iR_j(u_i u_j),
\]
and compare it with the quadratic functional \(\Pi[u^R]\). The pressure kernel consists of a local distributional term plus a principal-value kernel \(K_{ij}\) satisfying
\[
|K(z)|\le C|z|^{-3},\qquad
|\nabla K(z)|\le C|z|^{-4}\quad(z\ne0).
\]
The local term cancels in \(p[u]-p[u^R]\) on \(B_{R/2}\), because \(F_R\) vanishes there.

For \(x\in B_{R/2}\) and \(|y|\ge R\),
\[
|x-y|\ge |y|/2.
\]
Consequently, using (1.2),
\[
\begin{aligned}
|p[u](t,x)-p[u^R](t,x)|
&\le C C_0^2\int_{|y|\ge R}|x-y|^{-3}(1+|y|)^{-2}\,dy\\
&\le C C_0^2\int_R^\infty r^{-3}\,dr\\
&\le C_1 C_0^2 R^{-2}.
\end{aligned}
\tag{2.1}
\]
Differentiating the nonlocal kernel gives
\[
\begin{aligned}
|\nabla p[u](t,x)-\nabla p[u^R](t,x)|
&\le C C_0^2\int_{|y|\ge R}|x-y|^{-4}(1+|y|)^{-2}\,dy\\
&\le C C_0^2\int_R^\infty r^{-4}\,dr\\
&\le C_2 C_0^2 R^{-3}.
\end{aligned}
\tag{2.2}
\]
The constants are absolute for the fixed Riesz-transform normalization. The estimates hold uniformly in \(t\in[0,T_0]\) provided (1.1) holds uniformly on that interval.

## 3. Linear heat propagation of the omitted tail

Let \(v_R=(1-\chi_R)u(0,\cdot)\). It is supported in \(|y|\ge R\) and satisfies \(|v_R(y)|\le C_0/R\). For \(x\in B_{R/2}\), the heat kernel representation gives
\[
\begin{aligned}
|e^{t\Delta}v_R(x)|
&\le \frac{C_0}{R}
\int_{|y|\ge R}(4\pi t)^{-3/2}
e^{-|x-y|^2/(4t)}\,dy\\
&\le \frac{C C_0}{R}
\exp\!\left(-\frac{R^2}{C t}\right),
\qquad t>0.
\end{aligned}
\tag{3.1}
\]
Thus the *linear* influence of the omitted initial tail on the inner core is exponentially small when \(R^2\gg t\).

## 4. What this contributes to finite-energy gluing

For every finite \(R\), \(u^R(0)\) is compactly supported and has finite kinetic energy, but it is not generally solenoidal and therefore is not yet admissible Navier–Stokes initial data. The estimates above show:

1. the instantaneous pressure difference on \(B_{R/2}\) is \(O(R^{-2})\);
2. the pressure-gradient difference is \(O(R^{-3})\);
3. the linear heat evolution of the omitted initial tail is exponentially small on \(B_{R/2}\) for fixed bounded time as \(R\to\infty\).

These are useful quantitative inputs for a localized-core construction around a candidate DSS singularity. They do not by themselves control the nonlinear Duhamel term, the evolution of the exterior envelope, or the nonlinear flux through the moving core boundary.

## 5. The missing nonlinear estimate

To turn this into a gluing theorem one still needs a stability estimate for the difference \(w=u-u^R_{\mathrm{evolved}}\) on a time-dependent core, with constants that do not grow uncontrollably as the core radius expands. In particular, one must control:

- the nonlinear transport terms involving \(u\cdot\nabla w\) and \(w\cdot\nabla u^R_{\mathrm{evolved}}\);
- the pressure difference after the two flows evolve, not merely at the initial time;
- the boundary flux and cutoff commutator in the localized energy inequality;
- a divergence-free cutoff construction (for example, a Bogovskii correction on the annulus solving \(\nabla\cdot b_R=\nabla\cdot(\chi_Ru)\)), together with quantitative bounds on that correction and its pressure contribution.
- the continuation norm needed to keep the candidate core close to the DSS dynamics up to the proposed singular time.

The uniform envelope (1.1) for the evolved full and cutoff solutions is itself a conditional hypothesis, not something proved by these kernel estimates. A successful proof must derive it from a closed stability/bootstrap argument or replace it with weaker integrable exterior controls.

## 6. Relation to the positive-trace obstruction

The positive-trace results show that a global exact DSS profile may fail to have finite \(L^p_x\) norm on positive-measure phase sets for \(1\le p\le3\). Therefore it cannot simply be used as finite-energy initial data at those phases. The present estimates suggest a different route: use the DSS object only as an inner-core comparison field, and estimate the effect of a finite-energy outer truncation. The \(R^{-2}\) pressure and \(R^{-3}\) pressure-gradient errors quantify one part of that program.

No conclusion about blow-up follows until the nonlinear localized stability estimate is proved.

## 7. Evidence boundary

The estimates are conditional analytic kernel bounds from (1.1), the Riesz pressure representation, and the heat kernel. They do not verify the external Appendix B certificate, establish a DSS profile, prove a nonlinear cutoff stability theorem, or construct finite-energy initial data whose solution blows up. No P=NP implication is used.
