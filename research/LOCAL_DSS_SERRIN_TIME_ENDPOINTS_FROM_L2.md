# Time-endpoint completion for local-L2 DSS Serrin divergence

**Date:** 2026-12-05

**Status:** conditional endpoint corollary. It completes the time-exponent endpoints of the local-L2 tracking result and gives a conditional route to the Escauriaza–Seregin–Šverák endpoint. It is not a profile-existence result or a blow-up construction.

## 1. Starting point

Use the hypotheses and notation of LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md. In particular, a nonzero continuous relative-periodic profile orbit gives a fixed radius \(R>0\), a phase \(s_0\), and \(0<\delta<P/2\) such that the local-L2/H1 interpolation argument yields, for all sufficiently large \(n\), measurable sets
\[
G_n\subset[s_0-\delta+nP,s_0+\delta+nP]
\]
with
\[
|G_n|\ge\delta,\qquad
\|U(s)\|_{L^3(B_R)}\ge N/2>0
\quad(s\in G_n).
\tag{1}
\]
The similarity variables are
\[
\mu=T-t=e^{-s},\qquad y=x/\sqrt{\mu},\qquad
u(t,x)=\mu^{-1/2}U(s,y).
\tag{2}
\]
The sets \(G_n\) are disjoint, tend to \(s=+\infty\), and each has positive physical-time measure because \(dt=e^{-s}ds\).

## 2. The \(q=\infty\) time endpoint for every \(p>3\)

For every finite \(p>3\), finite-volume Hölder and (1) give
\[
\|U(s)\|_{L^p(B_R)}
\ge c_p,\qquad
c_p=(N/2)|B_R|^{1/p-1/3}>0,
\quad s\in G_n.
\]
For \(p=\infty\), the same inequality gives
\[
\|U(s)\|_\infty\ge c_\infty,\qquad
c_\infty=(N/2)|B_R|^{-1/3}>0.
\]
Under the physical scaling,
\[
\|u(t)\|_{L^p(B_{R\sqrt{\mu}})}
\ge c_p\mu^{\alpha_p}
=c_p e^{-\alpha_p s},
\qquad
\alpha_p=-\frac12+\frac{3}{2p}.
\tag{3}
\]
For every \(3<p\le\infty\), \(\alpha_p<0\). Therefore the lower bound in (3) tends to infinity uniformly on the late sets \(G_n\). Each corresponding physical-time set has positive measure, so
\[
\boxed{\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^p(\mathbb R^3)}=\infty
\quad\text{for every }3<p\le\infty.}
\tag{4}
\]
This supplies the \(q=\infty\) Serrin endpoint omitted from the finite-\(q\) statement in the preceding note. No pointwise-in-time tracking estimate is needed; positive-measure good sets suffice.

## 3. All finite Serrin exponents at \(p=\infty\)

For \(p=\infty\), \(\alpha_\infty=-1/2\). For every finite \(q\ge2\), (3) and \(dt=e^{-s}ds\) imply
\[
\begin{aligned}
\int_{\{t(s):s\in G_n\}}\|u(t)\|_\infty^q\,dt
&\ge c_\infty^q
\int_{G_n}e^{(q/2-1)s}\,ds\\
&\ge c_\infty^q\delta
\end{aligned}
\]
for all sufficiently late periods with \(s\ge0\). Summing over the disjoint periods gives
\[
\boxed{\int_{t_0}^T\|u(t)\|_\infty^q\,dt=\infty
\quad\text{for every }2\le q<\infty.}
\tag{5}
\]
The case \(q=2\) was already present in the preceding note; this extends it to every finite admissible \(q\). The \(q=\infty\) case is (4).

Consequently the local-L2 tracking assumptions force failure of every Serrin class with \(3<p\le\infty\):
\[
\frac2q+\frac3p\le1,\qquad 3<p\le\infty,\quad 2\le q\le\infty,
\]
with the usual convention \(2/\infty=0\).

## 4. The \(L^\infty_tL^3_x\) endpoint under a non-\(L^3\) profile tail

The fixed-radius result (1) gives only a fixed positive \(L^3\) lower bound. It cannot by itself prove divergence of the \(L^\infty_tL^3_x\) norm, because the \(p=3\) scaling exponent is zero.

A sufficient additional hypothesis is that at one phase
\[
W(s_0)\notin L^3(\mathbb R^3).
\tag{6}
\]
Since \(W(s_0)\in L^6(\mathbb R^3)\), it is locally in \(L^3\), and monotone convergence gives
\[
N_R:=\|W(s_0)\|_{L^3(B_R)}\longrightarrow\infty
\quad(R\to\infty).
\]
Assume, in addition, that the local-L2/H1 tracking hypotheses of the preceding note hold on every fixed finite radius: for each \(R>0\),
\[
A_n(R)\to0,\qquad
\sup_n\int_{I_n}\|U-W\|_{H^1(B_{2R})}^{q_0}\,ds
\le B_R<\infty
\]
for one \(q_0>3\), with the local Sobolev estimate on \(B_R\). The constants and the onset period may depend on \(R\).

Fix any \(M>0\). Choose \(R_M\) with \(N_{R_M}\ge2M\). Continuity of \(s\mapsto\|W(s)\|_{L^3(B_{R_M})}\), which follows from continuity of the profile orbit into \(X\), continuity of \(V:X\to L^6\), and the finite-volume embedding \(L^6(B_{R_M})\hookrightarrow L^3(B_{R_M})\), gives a phase width \(\delta_M>0\) on which
\[
\|W(s)\|_{L^3(B_{R_M})}\ge 3N_{R_M}/4.
\]
Apply the local-L2/H1 interpolation estimate at this fixed radius. Its cubic \(L^3_sL^3_x\) tracking error tends to zero on late periods. Chebyshev therefore removes a bad-time set of measure at most \(\delta_M\) from the phase window. On the remaining positive-measure set,
\[
\|U(s)\|_{L^3(B_{R_M})}
\ge N_{R_M}/2\ge M.
\]
The \(L^3\) norm is invariant under the Navier–Stokes backward similarity scaling. Thus for every \(M>0\) there is a positive-measure physical-time set arbitrarily close to \(T\) on which
\[
\|u(t)\|_{L^3(\mathbb R^3)}\ge M.
\]
It follows that
\[
\boxed{\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.}
\tag{7}
\]
This is the endpoint obstruction needed for the Escauriaza–Seregin–Šverák \(L^\infty_tL^3_x\) criterion, conditional on (6) and the local tracking estimates at every finite radius.

A nonzero \(1/|y|\) lower tail on a cone of positive solid angle is sufficient for (6), since its cubed integral grows logarithmically. An upper bound of order \(1/|y|\) alone is not sufficient. See LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md for the tail audit and its limitations.

## 5. Exact exponent bookkeeping

For finite \(p>3\),
\[
\alpha_p=-\frac{p-3}{2p}<0,\qquad
q_p=\frac{2p}{p-3},\qquad q_p\alpha_p=-1.
\]
For finite \(q\ge q_p\), \(q\alpha_p+1\le0\), so each good period contributes a positive lower bound to the Serrin integral. For \(q=\infty\), \(\alpha_p<0\) makes the lower bound grow on positive-measure sets. At \(p=\infty\), \(\alpha_\infty=-1/2\), so the finite-time integrability threshold is exactly \(q=2\). At \(p=3\), \(\alpha_3=0\), explaining why a non-\(L^3\) profile tail and the all-radii tracking assumption are needed for (7).

## 6. Scope and proof boundary

- Equations (4) and (5) are consequences of the fixed-radius theorem in LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md; they do not strengthen its PDE hypotheses.
- Equation (7) adds the non-\(L^3\) profile condition and local tracking at every finite radius.
- No result here proves that the Alpöge–Buckmaster profile has a nonzero \(1/|y|\) lower tail.
- No result here proves the periodwise local-L2 convergence or the \(q_0>3\) local-H1 moment for the candidate solution.
- The numerical certificate, exact profile, and transfer/stability theorem remain separate proof obligations.
- This is a conditional regularity-obstruction result, not a finite-time blow-up theorem.

## 7. Reproducibility

Run from the repository root:

    python3 -B research/check_local_dss_serrin_time_endpoints_from_l2.py

The checker verifies exact rational scaling, the full finite Serrin-admissible exponent inequalities, the \(q=\infty\) growth sign, the \(p=\infty\) threshold \(q=2\), and the \(p=3\) scaling endpoint. It does not verify profile tails, local tracking, or any Navier–Stokes PDE estimate.
