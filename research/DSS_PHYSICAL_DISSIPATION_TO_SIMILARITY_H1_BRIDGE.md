# Physical dissipation to similarity-time local H1 bridge

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_ENERGY_CLASS_MEASURE_OVERLAP.md\`  
**Status:** conditional scaling estimate; no profile construction or blow-up theorem.

## 1. Objective

The energy-class phase-overlap theorem requires
\[
A_n(R)=\int_{I_n}\|U-W\|_{L^2(B_{2R})}^2\,ds\to0,
\qquad
B_n(R)=\int_{I_n}\|U-W\|_{H^1(B_{2R})}^2\,ds
\]
or, more generally, \(A_n(R)B_n(R)\to0\).

This note translates the physical Navier–Stokes dissipation into a bound on the similarity-time gradient contribution to \(B_n(R)\). It identifies the precise decay rate on the local \(L^2\) tracking error that lets finite physical dissipation close the product condition.

## 2. Similarity scaling

Let
\[
\tau=T-t,\qquad s=-\log\tau,\qquad y=x/\sqrt{\tau},
\qquad U(y,s)=\sqrt{\tau}\,u(x,t).
\]
For \(I_n=[nP,(n+1)P]\), the corresponding physical interval is
\[
J_n=[T-e^{-nP},\,T-e^{-(n+1)P}].
\]
For a fixed similarity ball \(B_{2R}\), the physical region is \(B_{2R\sqrt{\tau}}\). The scaling identities are
\[
\nabla_yU=\tau\nabla_xu,\qquad dy=\tau^{-3/2}dx,\qquad ds=dt/\tau.
\]
Therefore
\[
\begin{aligned}
\int_{I_n}\|\nabla_yU(s)\|_{L^2(B_{2R})}^2\,ds
&=\int_{J_n}\tau^{-1/2}
\|\nabla_xu(t)\|_{L^2(B_{2R\sqrt{\tau}})}^2\,dt\\
&\le e^{(n+1)P/2}D_n,
\end{aligned}
\]
where
\[
D_n=\int_{J_n}\|\nabla_xu(t)\|_{L^2(\mathbb R^3)}^2\,dt.
\]
For a Leray–Hopf solution with finite total dissipation, \(\sum_nD_n<\infty\), hence \(D_n\to0\).

## 3. Periodwise perturbation H1 bound

Let \(v=U-W\), where \(W\) has uniformly bounded periodwise local gradient energy
\[
G_R=\sup_n\int_{I_n}\|\nabla_yW(s)\|_{L^2(B_{2R})}^2\,ds<\infty.
\]
With
\[
A_n(R)=\int_{I_n}\|v(s)\|_{L^2(B_{2R})}^2\,ds,
\]
the triangle inequality and the scaling estimate give
\[
\boxed{
B_n(R)\le
A_n(R)+2G_R+2e^{(n+1)P/2}D_n.}\tag{1}
\]
No physical-time bound on the weighted similarity \(H^1\) norm is assumed; (1) derives its gradient part from the exact change of variables.

## 4. Product criterion for phase overlap

Multiplying (1) by \(A_n(R)\) yields
\[
A_nB_n
\le A_n^2+2G_RA_n+
2e^{(n+1)P/2}A_nD_n.
\]
Thus
\[
\boxed{
A_n(R)\to0,\qquad
e^{nP/2}A_n(R)D_n\to0
\quad\Longrightarrow\quad
A_n(R)B_n(R)\to0.}\tag{2}
\]
The convergence-in-measure estimate from the parent note then gives, for every \(\eta>0\),
\[
|\{s\in I_n:\|U(s)-W(s)\|_{L^3(B_R)}\ge\eta\}|
\le C_R\eta^{-2}\sqrt{A_n(R)B_n(R)}
\to0.
\]
The positive-measure high-profile phase overlap follows.

## 5. Exponential tracking thresholds

Because \(D_n\to0\), the critical exponential rate
\[
A_n(R)=O(e^{-nP/2})
\]
is sufficient for (2):
\[
e^{(n+1)P/2}A_nD_n
=O(e^{P/2}D_n)\to0.
\]
Any faster rate \(A_n=O(e^{-\gamma nP})\), \(\gamma>1/2\), is sufficient even if \(D_n\) is only bounded. A slower rate is not enough from finite dissipation alone.

For example, with \(P=2\log2\) and indices \(n=4m\), the scalar sequences
\[
A_{4m}=D_{4m}=2^{-2m}
\]
both tend to zero and \(D_{4m}\) is summable, but
\[
e^{(4m+1)P/2}A_{4m}D_{4m}=2
\]
does not tend to zero. Thus unquantified \(A_n\to0\) plus finite physical dissipation is insufficient.

## 6. Remaining obligations and scope

The route now has three explicit inputs:

1. A local tracking rate \(A_n(R)=O(e^{-nP/2})\), or the more general product condition in (2).
2. Finite physical dissipation of the actual solution, giving \(D_n\to0\).
3. Uniform periodwise local \(H^1\) energy of the candidate profile \(W\), giving \(G_R<\infty\).

The energy inequality supplies item 2. Profile regularity may supply item 3. The candidate perturbation/stability theorem must supply item 1 or a substitute product estimate. The required exponential rate must be checked against the actual theorem; it must not be assumed from qualitative tracking.

**Classification:** a scaling and energy bridge that turns quantitative similarity-time \(L^2\) tracking into the energy-class \(H^1\) bound needed for phase overlap. It does not prove that the candidate construction has the required tracking rate, verify the external certificate, or prove blow-up.
