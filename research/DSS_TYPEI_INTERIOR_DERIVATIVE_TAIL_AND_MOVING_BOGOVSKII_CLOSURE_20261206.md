# Type-I interior regularity closes the DSS derivative-tail and moving-Bogovskii dependency

**Date:** 2026-12-06  
**Status:** Conditional theorem for a smooth profile; not a proof that the profile exists.

## Result

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) and \(q\) be a smooth solution of the backward-similarity profile equations
\[
\partial_s W+\frac12(W+y\cdot\nabla W)+(W\cdot\nabla)W+\nabla q
=\nu\Delta W,\qquad \nabla\cdot W=0,
\]
with \(\nu>0\), and suppose
\[
\sup_{s\in\mathbb R,\,y\in\mathbb R^3}(1+|y|)|W(s,y)|\le A_0.
\tag{1}
\]
Then, for each fixed integer \(k\ge1\),
\[
|\nabla_y^k W(s,y)|\le C_k(1+|y|)^{-k-1}.
\tag{2}
\]
In particular, \(|\nabla W|\lesssim(1+|y|)^{-2}\) and
\(|\nabla^2W|+|\Delta W|\lesssim(1+|y|)^{-3}\).

Combining (2) with the repository's pressure-gauge elimination lemma gives the canonical pressure estimate
\[
|\nabla q(s,y)|\le C_q(1+|y|)^{-3}.
\tag{3}
\]
These estimates imply that the moving annular Bogovskii correction below has similarity-time residual
\[
\|\mathcal L B_R(s)\|_{L^2(A_R)}\le C R(s)^{-3/2},
\qquad R(s)=R_0e^{s/2}.
\tag{4}
\]
The \(R^{-3/2}\) rate is integrable in similarity time.

The conclusions are conditional on a smooth profile satisfying (1). They do not establish the numerical certificate, the weak-to-smooth upgrade, or the existence of such a profile.

## 1. Physical reconstruction and Type-I bound

For any \(T\), set
\[
\tau=T-t,\qquad s=-\log\tau,\qquad y=x/\sqrt{\tau},
\]
and define
\[
u_T^*(x,t)=\tau^{-1/2}W(s,y),\qquad t<T.
\]
The profile equation implies that \(u_T^*\) is a smooth unforced Navier--Stokes solution on \(t<T\). Assumption (1) gives the scale-critical estimate
\[
|u_T^*(x,t)|
\le \frac{A_0}{\sqrt{\tau}+|x|}.
\tag{5}
\]

## 2. A backward cylinder with a uniform velocity bound

Fix \((t,x)\), let \(a=|x|\), \(\tau=T-t>0\), and choose
\[
r=\frac12\max\{a,\sqrt{\tau}\}.
\]
For every \((t',x')\in Q_r(t,x)=B_r(x)\times(t-r^2,t]\), one has
\[
|x'|+\sqrt{T-t'}\ge r.
\tag{6}
\]
Indeed, if \(a\ge\sqrt{\tau}\), then \(|x'|\ge a-r=r\). If
\(a<\sqrt{\tau}\), then \(t'\le t\), so
\(\sqrt{T-t'}\ge\sqrt{\tau}=2r\). Thus (5) yields
\[
\sup_{Q_r(t,x)}|u_T^*|\le A_0/r.
\tag{7}
\]

## 3. Interior regularity gives every fixed derivative tail

Pineau--Vicol's interior estimates for bounded smooth Navier--Stokes solutions
(Lemma 9.1, Lemma 9.2 and Corollary 9.3 of arXiv:2607.09619v2) imply, for
each fixed \(k\ge1\), that
\[
|\nabla_x^k u_T^*(x,t)|
\le C(k,A_0)\,r^{-k-1}.
\tag{8}
\]
No separate pressure bound is needed for this interior estimate.

Since
\[
\nabla_x^k u_T^*=\tau^{-(k+1)/2}\nabla_y^kW,
\qquad
r=\frac12\sqrt{\tau}\max\{1,|y|\},
\]
we obtain
\[
|\nabla_y^kW|
\le C(k,A_0)2^{k+1}\max\{1,|y|\}^{-k-1}
\le C_k(1+|y|)^{-k-1}.
\]
This proves (2), including the \(k=1,2\) estimates needed by the cutoff argument.

## 4. Pressure gradient is then a consequence, not an independent tail hypothesis

Use the canonical pressure
\[
q_c=\partial_i\partial_j N*(W_iW_j),\qquad
N(x)=\frac{1}{4\pi|x|},\quad -\Delta N=\delta_0.
\]
The existing note
\`research/DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md\`
proves that the bounds on \(W,\nabla W,\Delta W\) imply
\[
|q_c(y)|\lesssim(1+|y|)^{-2},\qquad
|\nabla q_c(y)|\lesssim(1+|y|)^{-3}.
\]
It also eliminates a nonconstant entire harmonic pressure gauge by integrating
the profile equation over a finite similarity-time interval. Since (2) supplies
the required \(\Delta W\) bound, the actual profile pressure satisfies (3).

## 5. Rescaled profile derivative on a fixed annulus

Let \(A=\{z:1<|z|<2\}\), choose a fixed smooth radial cutoff
\(\chi\) equal to one on \(B_1\) and zero outside \(B_2\), and set
\[
R(s)=R_0e^{s/2},\qquad z=y/R(s),\qquad
\widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
Differentiating at fixed \(z\), using \(R'/R=1/2\), gives the exact identity
\[
\partial_s\widetilde W_R
=R\left[\partial_sW+\frac12W+\frac12y\cdot\nabla W\right]_{y=Rz}
=R\left[\nu\Delta W-(W\cdot\nabla)W-\nabla q\right]_{y=Rz}.
\tag{9}
\]
On \(A\), the derivative and pressure tails give
\[
|\partial_s\widetilde W_R(s,z)|\le C R^{-2},
\qquad
\|\partial_s\widetilde W_R(s)\|_{L^2(A)}\le C R^{-2}.
\tag{10}
\]

## 6. Moving Bogovskii correction

Define the fixed-annulus divergence defect
\[
h_R(s,z)=\nabla_z\chi(z)\cdot\widetilde W_R(s,z).
\]
It has zero mean on \(A\): the outer boundary contribution vanishes because
\(\chi=0\), and the inner flux vanishes because \(\widetilde W_R\) is
divergence-free in \(B_1\).

Let \(\mathcal B:L^2_0(A)\to H^1_0(A;\mathbb R^3)\) be a fixed Bogovskii
operator with \(\operatorname{div}\mathcal Bf=f\), and put
\[
b_R=-\mathcal B h_R,\qquad
B_R(s,y)=R(s)^{-1}b_R(s,y/R(s)).
\]
Then
\[
\operatorname{div}_y B_R=-\operatorname{div}_y(\chi_R W),
\qquad \chi_R(s,y)=\chi(y/R(s)),
\]
so \(V_R=\chi_R W+B_R\) is divergence-free. Since \(\mathcal B\) is fixed
and linear, (10) yields
\[
\|\partial_s b_R\|_{L^2(A)}
\le C_{\mathcal B}\|\partial_s h_R\|_{L^2(A)}
\le C R^{-2}.
\tag{11}
\]

For the similarity operator
\[
\mathcal L=\partial_s+\frac12(I+y\cdot\nabla_y),
\]
the moving-scale chain rule gives the exact cancellation
\[
\mathcal L\left[R^{-1}b_R(s,y/R)\right]
=R^{-1}(\partial_s b_R)(s,y/R).
\tag{12}
\]
The amplitude derivative \(-\tfrac12R^{-1}b_R\) cancels the
\(+\tfrac12 B_R\) term, and the moving-coordinate derivative cancels the
\(\tfrac12y\cdot\nabla_y B_R\) term.

Using \(dy=R^3dz\), (11)--(12) imply
\[
\begin{aligned}
\|\mathcal L B_R\|_{L^2(A_R)}
&=R^{1/2}\|\partial_s b_R\|_{L^2(A)}\\
&\le C R^{-3/2},
\qquad A_R=\{R<|y|<2R\}.
\end{aligned}
\]
Thus the moving-corrector time residual is integrable in \(s\), since
\(R(s)^{-3/2}=R_0^{-3/2}e^{-3s/4}\).

## 7. What this closes and what it does not

**Closed conditionally for a smooth Type-I profile:**
- first- and second-derivative spatial tails;
- the \(\Delta W=O(|y|^{-3})\) input;
- canonical pressure-gradient decay \(O(|y|^{-3})\);
- the moving Bogovskii similarity-time residual \(O(R^{-3/2})\), without a logarithmic loss.

**Still open:**
- independent reproduction of the Alpöge--Buckmaster numerical certificate;
- independent verification of the weak-profile-to-smooth-profile upgrade;
- construction of the required nonzero profile from the certificate;
- nonlinear transition matching and the full finite-energy gluing/stability argument.

The estimate does **not** say that \(\|B_R\|_2\) is small: its natural scaling can be
\(O(R^{1/2})\). Only the similarity-time residual in (4) is controlled here.
The nonlinear, viscous and pressure cutoff terms remain governed by their
separate estimates; this note does not replace them.

## References

1. Levent Alpöge and Tristan Buckmaster, *Finite-time blow-up for the
   Navier--Stokes equations*, 20 November 2026 manuscript, Remark 1.2:
   [authors' repository](https://github.com/tristanbuckmaster/navier-stokes).
2. Tristan Buckmaster? No: Pineau and Vicol, *On rotated backwards
   self-similar solutions of the incompressible 3D Navier--Stokes equations*,
   arXiv:2607.09619v2, Lemma 9.1, Lemma 9.2, Corollary 9.3:
   [arXiv HTML](https://arxiv.org/html/2607.09619v2).
3. Repository pressure-gauge lemma:
   \`research/DSS_PRESSURE_GAUGE_ELIMINATION_FROM_PROFILE_DECAY_20261205.md\`.
