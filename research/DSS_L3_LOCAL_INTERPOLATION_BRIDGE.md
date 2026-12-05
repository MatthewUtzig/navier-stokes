# Local L2-to-critical-L3 interpolation bridge for DSS phase overlap

**Date:** 2026-12-05
**Status:** conditional sufficient criterion for the phase-overlap hypothesis; no Navier–Stokes profile or blow-up construction.

## 1. Research objective

The minimal DSS transfer theorem requires, for each target amplitude M, positive-measure overlap between a high-profile phase set and times at which the physical similarity solution U is close to the profile W in local L3.

A useful way to obtain that overlap is to control the tracking error in two local norms:
- vanishing periodwise L2-in-time, L2-in-space error;
- bounded periodwise Lq-in-time, H1-in-space error for some q>3.

Local Sobolev embedding and interpolation then force the time-integrated local L3 error to vanish. The strict threshold is q>3, not q>=6, because the H1 norm dominates the L2 norm and this additional pointwise-in-time inequality permits a truncation argument.

## 2. Setup and hypotheses

Let P>0, R>0, and define the similarity periods
\[
I_n=[nP,(n+1)P],\qquad n=1,2,\ldots.
\]
Let v(s)=U(s)-W(s) be the tracking error. Use the standard H1 norm, so
\[
a(s):=\|v(s)\|_{L^2(B_{2R})}
\le b(s):=\|v(s)\|_{H^1(B_{2R})}.
\]
Assume local Sobolev embedding with a constant S_R:
\[
\|v(s)\|_{L^6(B_R)}
\le S_R b(s)
\quad\text{for a.e. }s.
\]
Define
\[
A_n(R)=\int_{I_n}a(s)^2\,ds,\qquad
B_{n,q}(R)=\int_{I_n}b(s)^q\,ds.
\]
Assume for some q>3 that
\[
A_n(R)\longrightarrow0,\qquad
\sup_n B_{n,q}(R)\le B_R<\infty.
\tag{H_q}
\]

## 3. Interpolation theorem

**Theorem.** Under (H_q),
\[
\boxed{
\int_{I_n}\|U(s)-W(s)\|_{L^3(B_R)}^3\,ds
\longrightarrow0.
}\tag{1}
\]

More quantitatively, for any K>0,
\[
\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}
\left[
P^{1/4}K^{3/2}A_n(R)^{3/4}
+K^{3-q}B_{n,q}(R)
\right].
\tag{2}
\]
For all sufficiently large n, A_n<1. If A_n=0 the conclusion is immediate; otherwise choose
\[
K_n=A_n(R)^{-3/[4(q-3/2)]}.
\]
Then (2) gives
\[
\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}(P^{1/4}+B_R)
A_n(R)^{\,\theta(q)},
\qquad
\theta(q)=\frac{3(q-3)}{4q-6}>0.
\tag{3}
\]
This proves (1).

**Proof.** Interpolation between L2 and L6 and the local Sobolev bound give
\[
\|v(s)\|_{L^3(B_R)}^3
\le S_R^{3/2}a(s)^{3/2}b(s)^{3/2}.
\]
Split the period into the regions b(s)<=K and b(s)>K. On the first, use
\[
a^{3/2}b^{3/2}\le K^{3/2}a^{3/2}.
\]
On the second, use a<=b and q>3:
\[
a^{3/2}b^{3/2}\le b^3\le K^{3-q}b^q.
\]
Finally,
\[
\int_{I_n}a(s)^{3/2}\,ds
\le P^{1/4}\left(\int_{I_n}a(s)^2\,ds\right)^{3/4}
\]
by Hölder. Combining these bounds yields (2). The choice K_n balances the powers of A_n and yields (3). QED.

For q>=6, the direct Hölder estimate is sharper:
\[
\int_{I_n}\|v(s)\|_{L^3(B_R)}^3\,ds
\le S_R^{3/2}A_n(R)^{3/4}
B_{n,q}(R)^{3/(2q)}
P^{\,1/4-3/(2q)}.
\]
The truncation estimate is what extends the sufficient criterion to every q>3.

## 4. Consequence: quantitative positive phase overlap

Suppose W has a P-periodic centered-ball L3 norm and, for a fixed M>0, there are a finite radius R_M and a measurable E_M subset [0,P), with
\[
|E_M|=\delta_M>0,\qquad
\|W(s)\|_{L^3(B_{R_M})}>\frac{3M}{2}
\quad\text{for a.e. }s\in E_M.
\]
Apply (3) at R=R_M. Chebyshev gives
\[
\begin{aligned}
&\left|\left\{s\in I_n:
\|U(s)-W(s)\|_{L^3(B_{R_M})}\ge M/2
\right\}\right|\\
&\qquad\le
\left(\frac2M\right)^3
S_{R_M}^{3/2}(P^{1/4}+B_{R_M})
A_n(R_M)^{\,\theta(q)}
\longrightarrow0.
\end{aligned}
\]
For all sufficiently large n, this bad-time measure is at most delta_M/2. Since E_M+nP is contained in I_n and has measure delta_M, the good overlap satisfies
\[
\boxed{
\left|\left\{s\in E_M+nP:
\|U(s)-W(s)\|_{L^3(B_{R_M})}<M/2
\right\}\right|
\ge\delta_M/2
}\tag{4}
\]
for every sufficiently large n.

Thus (H_q) implies the minimal subsequential-overlap condition and, in fact, a uniform positive-measure overlap in every sufficiently late period. Combining (4) with the phase-set transfer theorem yields critical-L3 divergence and its shrinking-ball localization corollary, provided the profile condition and physical similarity representation also hold.

## 5. Sharpness of q>3

The threshold q>3 is sharp for this two-norm implication. Let a period have length 1, choose delta_n=2^(-3n), and set
\[
a_n(s)=b_n(s)=2^n
\]
on a measurable set of measure delta_n and zero off that set. Then a_n<=b_n, and
\[
\int a_n^2\,ds=2^{-n}\longrightarrow0.
\]
For every q<=3,
\[
\int b_n^q\,ds=2^{(q-3)n}\le1,
\]
but
\[
\int a_n^{3/2}b_n^{3/2}\,ds=1
\]
for every n. Hence bounded Lq time control with q<=3 and vanishing L2-time error do not force the interpolated L3-time error to vanish.

This is a scalar norm counterexample, not a Navier–Stokes solution. It shows that q>3 is the sharp threshold for this interpolation/truncation argument, not that alternative PDE estimates below q=3 are impossible.

## 6. Relation to the energy-class obstruction

The standard Leray–Hopf energy inequality controls an unweighted physical-time L2 norm of the gradient. It does not automatically provide either:
- the periodwise local similarity-variable L2 convergence A_n(R)->0;
- the periodwise similarity-variable Lq-time H1 bound B_{n,q}(R)<=B_R for any q>3.

The existing research note DSS_L3_ENERGY_CLASS_OBSTRUCTION.md explains why the similarity-time weights are not supplied by the unweighted energy-dissipation integral. Thus this theorem is a precise target for a new local stability, compactness, or parabolic-smoothing estimate; it is not a consequence of energy alone.

A possible PDE route is to establish local L2 convergence of the perturbation on similarity periods and then derive a time moment q>3 of its local H1 norm from the perturbation equation. The exponent margin can be arbitrarily small above 3, although the decay rate in (3) degenerates as q approaches 3.

## 7. Scope and unresolved obligations

This result:
- proves a rigorous interpolation bridge from (H_q) to positive-measure L3 tracking;
- identifies q>3 as the sharp time-integrability threshold for this interpolation route;
- does not prove (H_q) for any Navier–Stokes solution;
- does not construct W, U, or smooth finite-energy initial data;
- does not verify the Alpöge–Buckmaster certificate or prove unforced blow-up.

## 8. Reproducibility

Run:
python3 research/check_dss_l3_local_interpolation_bridge.py

The exact-rational checker verifies the q=4 decay estimate, the phase-overlap budget, and the q=3 spike counterexample. It does not verify local Sobolev constants or any PDE estimate.
