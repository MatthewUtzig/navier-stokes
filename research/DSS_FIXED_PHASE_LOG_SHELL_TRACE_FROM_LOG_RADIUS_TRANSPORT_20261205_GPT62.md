# Fixed-phase log-shell trace from log-radius transport

**Date:** 2026-12-05
**Status:** conditional theorem; derives the fixed-phase shell estimate from the profile equation, relative DSS covariance, and a positive radial-trace limit. It is not a profile construction or an independent Navier–Stokes blow-up proof.

## 1. Hypotheses and notation

Let \(W(s,y)\) be a smooth backward similarity profile on \(\mathbb R\times\mathbb R^3\) satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
with relative discrete self-similarity
\[
W(s+P,y)=QW(s,Q^{-1}y),
\qquad P>0,\quad Q\in O(3).
\]

Assume the following bounds hold uniformly in \(s\), for \(r=|y|\ge1\):
\[
|W(s,y)|\le C_0r^{-1},\qquad
|\nabla W(s,y)|\le C_1r^{-2},\qquad
|D^2W(s,y)|\le C_2r^{-3},
\]
and
\[
|\nabla q(s,y)|\le C_qr^{-3}\log(2+r).
\tag{1.1}
\]
Finally assume the period-averaged spherical trace has a positive limit:
\[
S(R):=\int_0^P\int_{\partial B_R}|W(s,y)|^2\,dS\,ds
\longrightarrow L>0.
\tag{1.2}
\]
The period-averaged trace limit is supplied by `WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md`; multiplying its limit by P gives the period-integrated coefficient in (1.2). Strict positivity for a profile that genuinely reconstructs a finite-time singularity is supplied conditionally by `DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md`, which uses the corrected finite-radius identity, canonical pressure gauge, and similarity clock \(s=-\log(1-t)\). Here (1.2) is the period-integrated coefficient \(L=L_{\rm int}\); the averaged coefficient is \(L_{\rm av}=L/P\). This document keeps (1.2) explicit and does not re-prove those separate gates.

The purpose is to show that (1.2), which is averaged over similarity phase, determines a positive logarithmic-shell trace at **every** fixed phase once the log-radius transport structure is used. The average alone would not imply this conclusion.


## 2. Log-radius characteristic transport

Write \(r=e^\rho\), \(\theta=y/r\), and
\[
V(s,\rho,\theta)=rW(s,r\theta).
\]
The similarity drift has the exact cancellation
\[
r\left(\partial_sW+\frac12W+\frac12y\cdot\nabla W\right)
=\left(\partial_s+\frac12\partial_\rho\right)V.
\]
The nonlinear, viscous, and pressure terms in the profile equation, together with (1.1), therefore give
\[
\left|\left(\partial_s+\frac12\partial_\rho\right)V\right|
\le C(1+\rho)e^{-2\rho},\qquad \rho\ge0.
\tag{2.1}
\]
The logarithm in the pressure bound is retained; no \(O(r^{-3})\) pressure-gradient estimate without a logarithm is needed.

Set
\[
\eta=\rho-\frac{s}{2},\qquad
U(s,\eta,\theta)=V(s,\eta+s/2,\theta).
\]
Then (2.1) becomes
\[
|\partial_sU(s,\eta,\theta)|
\le C(1+\eta+s/2)e^{-2\eta-s}.
\tag{2.2}
\]
For any fixed \(\eta\in\mathbb R\), the characteristic eventually enters \(\rho=\eta+s/2\ge0\), so the derivative is integrable along its tail and the limit
\[
F(\eta,\theta):=\lim_{s\to\infty}U(s,\eta,\theta)
\]
exists. If the current point has \(s\ge0\) and \(\rho=\eta+s/2\ge0\), then the entire forward characteristic remains in the region where (2.2) holds, and integrating from that point to infinity gives
\[
|U(s,\eta,\theta)-F(\eta,\theta)|
\le C(1+\eta+s/2)e^{-2\eta-s}.
\]
Since \(\rho=\eta+s/2\), this is equivalently
\[
\boxed{
V(s,\rho,\theta)
=F(\rho-s/2,\theta)+O((1+\rho)e^{-2\rho}).
}
\tag{2.3}
\]
In velocity variables,
\[
\boxed{
W(s,r\theta)
=r^{-1}F(\log r-s/2,\theta)+O(r^{-3}\log(2+r)).
}
\tag{2.4}
\]
The error is uniform in similarity phase and angle for sufficiently large \(r\). In particular, the leading tail need not be a stationary angular field: it may be genuinely periodic in log-radius.


## 3. Relative DSS covariance fixes the scalar log-radius period

The profile recurrence gives
\[
V(s+P,\rho,\theta)=QV(s,\rho,Q^{-1}\theta).
\]
Using the definition of \(F\) along characteristics,
\[
\begin{aligned}
F(\eta,\theta)
&=\lim_{s\to\infty}V(s+P,\eta+(s+P)/2,\theta)\\
&=Q\lim_{s\to\infty}V(s,\eta+s/2+P/2,Q^{-1}\theta).
\end{aligned}
\]
Hence
\[
\boxed{
F(\eta,\theta)=QF(\eta+P/2,Q^{-1}\theta).
}
\tag{3.1}
\]
Define the scalar angular energy
\[
g(\eta)=\int_{\mathbb S^2}|F(\eta,\theta)|^2\,d\theta.
\]
Because \(Q\) is orthogonal and preserves spherical measure, (3.1) implies
\[
\boxed{g(\eta+P/2)=g(\eta).}
\tag{3.2}
\]
This scalar period holds even when \(Q\ne I\); vector-valued \(F\) itself need only be shift-periodic up to rotation.

By (2.4),
\[
RW(s,R\theta)=F(\log R-s/2,\theta)+O(R^{-2}\log R).
\]
Since \(F\) is bounded, the period-averaged spherical trace satisfies
\[
\begin{aligned}
S(R)
&=\int_0^P g(\log R-s/2)\,ds+O(R^{-2}\log R)\\
&=2\int_{\log R-P/2}^{\log R}g(\eta)\,d\eta
  +O(R^{-2}\log R)\\
&=2\int_0^{P/2}g(\eta)\,d\eta+O(R^{-2}\log R),
\end{aligned}
\tag{3.3}
\]
where the last equality uses (3.2). Taking \(R\to\infty\) and using (1.2) identifies the mass in one scalar log-radius period:
\[
\boxed{
\int_0^{P/2}g(\eta)\,d\eta=L/2.
}
\tag{3.4}
\]
Thus the averaged trace limit determines the same positive log-shell trace at every phase. The additional ingredient is the characteristic transport identity (2.4), not DSS periodicity by itself.


## 4. Uniform fixed-phase logarithmic shell trace

For \(n\ge0\) and \(s\in[0,P)\), define
\[
J_n(s)=
\int_{nP/2}^{(n+1)P/2}
\int_{\mathbb S^2}
|V(s,\eta+s/2,\theta)|^2\,d\theta\,d\eta.
\tag{4.1}
\]
On this range of \(s\), (2.3) gives
\[
V(s,\eta+s/2,\theta)
=F(\eta,\theta)+E(s,\eta,\theta),
\qquad
|E(s,\eta,\theta)|\le C(1+\eta)e^{-2\eta}
\]
for all sufficiently large \(\eta\), uniformly in \(s,\theta\). Boundedness of \(F\) therefore yields
\[
\left|
J_n(s)-\int_{nP/2}^{(n+1)P/2}g(\eta)\,d\eta
\right|
\le C(1+n)e^{-nP}.
\]
By (3.2)–(3.4), the integral of \(g\) over every interval of length \(P/2\) is \(L/2\). Thus
\[
\boxed{
J_n(s)=L/2+O((1+n)e^{-nP}),
}
\tag{4.2}
\]
uniformly for \(s\in[0,P)\). In particular, there is \(n_0\) such that
\[
J_n(s)\ge L/4,\qquad n\ge n_0,\quad s\in[0,P).
\tag{4.3}
\]

The recurrence for \(V\) and invariance of spherical measure instead give the index-shift identity
\[
J_n(s+P)=J_{n+1}(s).
\]
Since physical similarity time satisfies \(s\ge0\), write \(s=s_0+kP\) with \(s_0\in[0,P)\) and \(k\ge0\). Iterating the identity gives \(J_n(s)=J_{n+k}(s_0)\), so (4.3) holds uniformly for every physical phase \(s\ge0\) and every \(n\ge n_0\). No uniform assertion for negative similarity times is needed. In physical radial variables, \(J_n(s)\) is the fixed-phase logarithmic shell trace
\[
\int_{\log r_n(s)}^{\log r_{n+1}(s)}
\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,\frac{dr}{r},
\quad
r_n(s)=e^{nP/2+s/2}.
\]
This is the missing fixed-phase estimate; it is not obtained by interchanging the phase and radius quantifiers in the averaged trace bound.


## 5. A uniform all-phase \(L^3\) tail

For \(n\ge n_0\), define the annulus
\[
\mathcal A_{n,s}
=\left\{e^{nP/2+s/2}<|y|<e^{(n+1)P/2+s/2}\right\}.
\]
Since \(V=rW\), \(d\eta=dr/r\), and \(dy=r^2\,dr\,d\theta\),
\[
\int_{\mathcal A_{n,s}}|W(s,y)|^3\,dy
=
\int_{nP/2}^{(n+1)P/2}
\int_{\mathbb S^2}|V(s,\eta+s/2,\theta)|^3\,d\theta\,d\eta.
\]
The cylinder \([nP/2,(n+1)P/2]\times\mathbb S^2\) has measure \(2\pi P\). Hölder and (4.3) therefore give
\[
\boxed{
\int_{\mathcal A_{n,s}}|W(s,y)|^3\,dy
\ge m_*:=
\frac{(L/4)^{3/2}}{\sqrt{2\pi P}}>0,
\qquad n\ge n_0,\quad s\ge0.
}
\tag{5.1}
\]
For a representative phase \(s_0\in[0,P)\), these annuli are disjoint and have logarithmic radial width \(P/2\). The number of complete shells \(\mathcal A_{n,s_0}\) inside \(B_R\) is
\[
N(R,s_0)=\frac{2}{P}\log R+O(1),
\]
where the \(O(1)\) is uniform in \(s_0\). For arbitrary \(s\ge0\), write \(s=s_0+kP\). Relative DSS and orthogonal invariance of the ball give
\[
\int_{B_R}|W(s,y)|^3\,dy=\int_{B_R}|W(s_0,y)|^3\,dy.
\]
Thus summing (5.1) at \(s_0\) proves
\[
\boxed{
\int_{B_R}|W(s,y)|^3\,dy
\ge c_0\log R-O(1),
\qquad
c_0:=\frac{2m_*}{P}>0,
}
\tag{5.2}
\]
uniformly in similarity phase. In particular, every phase has an infinite \(L^3\) tail.

This proves the all-phase profile-tail estimate from the stronger log-radius transport and positive-trace hypotheses. It does not follow from the period-averaged trace bound alone.

## 6. Consequence for a localized finite-energy solution

Suppose, in addition, that a finite-energy solution with candidate singular time \(T\) satisfies the global rescaled tracking estimate
\[
\|\nabla_y(U(s)-W(s))\|_2\le C_{\rm stab}e^{-\kappa s},
\qquad 0<\kappa<1/4,
\]
where \(s=\log(T/(T-t))\) and
\[
U(s,y)=\sqrt{T-t}\,u(t,x_0+\sqrt{T-t}\,y).
\]
Sobolev and finite-volume Hölder give
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le C R^{1/2}e^{-\kappa s}.
\]
For any \(\beta>0\), choose \(R_s=e^{2\kappa s}s^{-\beta}\). The tracking error on \(B_{R_s}\) is \(O(s^{-\beta/2})=o(1)\), while (5.2) gives profile cubic mass \(c_0\log R_s+O(1)\). Critical \(L^3\) scaling and the reverse triangle inequality then yield
\[
\boxed{
\liminf_{t\uparrow T}
\frac{\displaystyle\int_{|x-x_0|<\rho(t)}|u(t,x)|^3\,dx}
{\log(T/(T-t))}
\ge 2\kappa c_0,
}
\]
with
\[
\rho(t)=\sqrt{T-t}\,R_s
=T^{2\kappa}(T-t)^{1/2-2\kappa}
\left(\log\frac{T}{T-t}\right)^{-\beta}.
\]
This is an all-time shrinking-ball concentration conclusion **conditional** on the profile hypotheses, the positive radial-trace limit, and the global stability estimate. It is not an independent proof that the profile exists or that the stability estimate applies to the proposed construction.

## 7. Proof boundary and next obligations

1. The period-integrated trace limit S(R) -> L is supplied by the weak radial-flux closure after multiplying its period-averaged limit by P. Strict positivity for a genuine finite-time singularity requires the separate zero-trace exclusion and its additional hypotheses.
2. The log-radius transport uses the uniform \(r^{-1}\), \(r^{-2}\), \(r^{-3}\) velocity derivative bounds and the logarithmic pressure-gradient bound in (1.1).
3. The vector tail is only shift-periodic up to \(Q\); the scalar angular energy \(g\) is genuinely \(P/2\)-periodic.
4. The shell estimate is a statement about the profile. Transfer to the finite-energy solution still requires the stated global \(\dot H^1\) tracking theorem.
5. No numerical certificate, profile-existence theorem, or paper-to-Lean correspondence is verified here.

**Conclusion:** under the strong profile decay and positive radial-trace limit, the missing fixed-phase log-shell estimate follows from the profile equation's characteristic transport. This closes the quantifier gap for the all-phase \(L^3\) tail and supplies the profile input needed by the conditional all-time localized transfer. It does not establish the Millennium problem's blow-up claim.
