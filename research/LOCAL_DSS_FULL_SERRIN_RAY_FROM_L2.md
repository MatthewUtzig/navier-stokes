# Full critical Serrin-ray divergence from local L2 tracking

**Date:** 2026-12-05
**Status:** conditional profile-to-solution theorem; weakens the transfer hypothesis in `LOCAL_DSS_FULL_SERRIN_RAY.md`. It is not a profile-existence result or a blow-up construction.

## 1. Result

Let \(u\) be a smooth solution on \(\mathbb R^3\times(t_0,T)\), written in backward similarity variables
\[
\mu=T-t=e^{-s},\qquad
y=x/\sqrt{\mu},\qquad
u(t,x)=\mu^{-1/2}U(s,y).
\]
Suppose \(w\in C(\mathbb R;X)\) is a nonzero relative-periodic orbit with period \(P>0\), \(W(s)=Vw(s)\), and the field-reading map \(V:X\to L^6(\mathbb R^3)\) is continuous, linear, and injective. Assume the orthogonal recurrence preserves centered balls and the \(L^3\) norm, so
\[
\|W(s+P)\|_{L^3(B_R)}=\|W(s)\|_{L^3(B_R)}
\]
for every \(R>0\).

Fix a radius \(R>0\). For some \(q_0>3\), assume the local tracking error \(v=U-W\) satisfies, on the phase-aligned periods
\[
I_n=[s_0-\delta+nP,\ s_0-\delta+(n+1)P],
\]
the two bounds
\[
A_n:=\int_{I_n}\|v(s)\|_{L^2(B_{2R})}^2\,ds\longrightarrow0,
\qquad
B_n:=\int_{I_n}\|v(s)\|_{H^1(B_{2R})}^{q_0}\,ds\le B_R<\infty.
\tag{1}
\]
Here \(\delta\in(0,P/2)\) is chosen below, and the local Sobolev estimate
\[
\|v(s)\|_{L^6(B_R)}\le S_R\|v(s)\|_{H^1(B_{2R})}
\]
is assumed.

Then for every finite \(p>3\), and every finite \(q\) on or above the Serrin line
\[
q\ge q_p:=\frac{2p}{p-3},\qquad \frac2q+\frac3p\le1,
\]
the physical solution obeys
\[
\boxed{u\notin L^q((t_0,T);L^p(\mathbb R^3)).}
\tag{2}
\]
At \(p=\infty\), the same argument gives
\[
\boxed{\int_{t_0}^T\|u(t)\|_\infty^2\,dt=\infty.}
\tag{3}
\]
At \(p=3\), it gives a positive \(L^3\) lower bound on recurring positive-measure time sets, but does **not** prove \(L^\infty_tL^3_x\) divergence.

The new point is the tracking hypothesis: strong convergence in the full profile space is not needed. Periodwise local \(L^2\) convergence plus a bounded periodwise local \(L^{q_0}_sH^1_x\) moment, for any \(q_0>3\), suffices.

## 2. A nonzero recurring profile window

Choose \(s_0\) with \(w(s_0)\ne0\). Injectivity of \(V\) implies \(W(s_0)=Vw(s_0)\ne0\) in \(L^6(\mathbb R^3)\). Hence some finite \(R>0\) satisfies
\[
N:=\|W(s_0)\|_{L^3(B_R)}>0.
\]
This local \(L^3\) norm is finite because \(L^6(B_R)\hookrightarrow L^3(B_R)\).

Continuity of \(w:\mathbb R\to X\) and boundedness of \(V:X\to L^6\), followed by the finite-volume embedding \(L^6(B_R)\hookrightarrow L^3(B_R)\), show that
\[
F(s):=\|W(s)\|_{L^3(B_R)}
\]
is continuous. Choose \(0<\delta<P/2\) small enough that
\[
F(s)\ge\frac{3N}{4}
\qquad (s\in[s_0-\delta,s_0+\delta]).
\tag{4}
\]
Relative periodicity and orthogonal invariance of centered balls give the same inequality on every translated window
\[
E_n=[s_0-\delta+nP,\ s_0+\delta+nP].
\]
Each \(E_n\) has similarity-time measure \(2\delta\) and is contained in \(I_n\).

## 3. Local L2/H1 interpolation gives L3 convergence in measure

The local interpolation estimate in `DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md` applies to (1). For every \(q_0>3\), set
\[
\theta(q_0)=\frac{3(q_0-3)}{4q_0-6}>0.
\]
For all sufficiently large \(n\), it gives
\[
\int_{I_n}\|U(s)-W(s)\|_{L^3(B_R)}^3\,ds
\le
S_R^{3/2}(P^{1/4}+B_R)A_n^{\theta(q_0)}
\longrightarrow0.
\tag{5}
\]
This is convergence in \(L^3_sL^3_x\) on each late period; no pointwise-in-\(s\) convergence is asserted.

Define the bad set
\[
D_n=\left\{s\in E_n:
\|U(s)-W(s)\|_{L^3(B_R)}\ge\frac N4\right\}.
\]
Chebyshev and (5) imply
\[
|D_n|
\le \left(\frac4N\right)^3
\int_{I_n}\|U-W\|_{L^3(B_R)}^3\,ds
\longrightarrow0.
\]
For all sufficiently large \(n\), \(|D_n|\le\delta\). Thus the good set \(G_n=E_n\setminus D_n\) has
\[
|G_n|\ge\delta.
\tag{6}
\]
Combining (4) with the definition of \(G_n\),
\[
\boxed{\|U(s)\|_{L^3(B_R)}\ge\frac N2
\quad\text{for every }s\in G_n,\quad |G_n|\ge\delta.}
\tag{7}
\]

## 4. Transfer from local L3 to the full Serrin ray

For every finite \(p>3\), finite-volume Hölder gives
\[
\|f\|_{L^3(B_R)}
\le |B_R|^{1/3-1/p}\|f\|_{L^p(B_R)}.
\]
Consequently (7) yields
\[
\|U(s)\|_{L^p(B_R)}
\ge c_p,\qquad
c_p:=\frac N2|B_R|^{1/p-1/3}>0,
\quad s\in G_n.
\tag{8}
\]

Under the backward Navier–Stokes scaling,
\[
\|u(t)\|_{L^p(B_{R\sqrt{\mu}})}
=\mu^{-1/2+3/(2p)}\|U(s)\|_{L^p(B_R)}.
\]
Set
\[
\alpha_p=-\frac12+\frac{3}{2p}
=-\frac{p-3}{2p}<0.
\]
For \(s\in G_n\), (8) gives
\[
\|u(t)\|_{L^p(\mathbb R^3)}
\ge c_p e^{-\alpha_p s}.
\tag{9}
\]
Since \(dt=\mu\,ds=e^{-s}ds\), for the critical exponent \(q_p=2p/(p-3)\) one has \(q_p\alpha_p=-1\), and therefore
\[
\begin{aligned}
\int_{\{t(s):s\in G_n\}}\|u(t)\|_{L^p} ^{q_p}\,dt
&\ge c_p^{q_p}\int_{G_n}e^{-(q_p\alpha_p+1)s}\,ds\
&=c_p^{q_p}|G_n|\
&\ge c_p^{q_p}\delta.
\end{aligned}
\tag{10}
\]
The physical-time sets are disjoint for distinct \(n\) and accumulate at \(T\). Summing (10) proves (2) on the critical Serrin line.

If \(q>q_p\), then \(q\alpha_p+1<0\). For all sufficiently late periods \(s\ge0\), the factor \(e^{-(q\alpha_p+1)s}\ge1\), so the same lower bound by \(c_p^q\delta\) applies on every late period. This proves (2) throughout the finite Serrin-admissible region \(q\ge q_p\).

For \(p=\infty\), finite-volume Hölder gives
\[
\|U(s)\|_\infty\ge |B_R|^{-1/3}N/2
\quad(s\in G_n).
\]
The physical scaling contributes \(\mu^{-1/2}\). Thus each late band contributes at least a fixed positive amount to \(\int\|u(t)\|_\infty^2dt\), proving (3).

For \(p=3\), the scaling exponent \(\alpha_3\) is zero. Equation (7) therefore gives only \(\|u(t)\|_3\ge N/2\) on positive-measure sets in every late similarity period. This is not a divergent lower bound for \(\operatorname*{ess\,sup}_{t<T}\|u(t)\|_3\).

## 5. Why the condition \(q_0>3\) matters

The exponent \(\theta(q_0)\) is positive exactly when \(q_0>3\). The spike construction in `DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md` shows that bounded periodwise \(L^{q_0}_sH^1_x\) control with \(q_0\le3\), together with vanishing periodwise local \(L^2\) error, does not force the cubic local \(L^3\) error to vanish. The threshold is sharp for this interpolation route.

This does not rule out a different PDE estimate at \(q_0\le3\); it only identifies the limit of this two-norm interpolation argument.

## 6. Relation to the stronger profile-space transfer result

`LOCAL_DSS_FULL_SERRIN_RAY.md` obtains the same finite Serrin-ray divergence from a strong profile-space transfer estimate and a continuous field-reading map. The present result replaces that transfer assumption by the weaker local hypotheses (1), using the already established L2/H1-to-L3 interpolation bridge. It therefore gives a concrete PDE target: prove periodwise local \(L^2\) convergence and a bounded local \(L^{q_0}_sH^1_x\) moment for some \(q_0>3\).

## 7. Proof boundary

This result is conditional on:
1. existence of a nonzero continuous relative-periodic profile orbit;
2. an injective continuous \(L^6\) field-reading map and orthogonal recurrence;
3. periodwise local \(L^2\) tracking convergence;
4. a bounded periodwise local \(L^{q_0}_sH^1_x\) moment for some \(q_0>3\);
5. the smooth physical-solution/similarity-variable correspondence before \(T\).

It does not prove any of these hypotheses for the Alpöge–Buckmaster candidate, does not verify their missing numerical certificate, and does not establish finite-time blow-up. It is a conditional necessary-norm consequence, not an independent solution of the Clay problem.

## 8. Reproducibility

Run from the repository root:

```sh
python3 -B research/check_dss_l3_local_interpolation_bridge.py
python3 -B research/check_local_dss_full_serrin_ray_from_l2.py
```

The first checker verifies the interpolation/truncation exponent and the sharp \(q_0=3\) spike obstruction. The second verifies the exact rational Serrin scaling exponents, the admissible \(q\)-range, and the \(p=3\) endpoint distinction. Neither checker verifies the PDE tracking hypotheses, the profile, or the numerical certificate.
