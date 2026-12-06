# Single-phase reduction for log-periodic DSS tails

**Date:** 2026-12-06
**Status:** conditional analytic strengthening of the log-periodic tail and physical-transfer lemmas.
**Related:** `DSS_LOG_PERIODIC_INVERSE_RADIUS_L3_TAIL_20261206.md`, `AB_CRITICAL_L3_TAIL_TRANSFER_20261206.md`, and `AB_THEOREM_1_1_STRONG_H1_TRACKING_AUDIT_20261206.md`.

## Statement

Assume the smooth profile has exact relative DSS symmetry
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
Fix one similarity phase \(s_0\). Suppose, only at this phase,
\[
W(s_0,r\omega)=r^{-1}A_0(\log r,\omega)+R_0(r,\omega),
\]
where \(A_0\) is continuous and \(P\)-periodic in its first variable, and
\[
\operatorname*{ess\,sup}_{r\ge R_*}
\|rR_0(r,\cdot)\|_{L^3(S^2)}\longrightarrow0
\quad(R_*\to\infty).
\]
No uniform-in-\(s\) asymptotic expansion is assumed.

If \(A_0(\sigma_0,\omega_0)\ne0\) at one point, continuity gives an interval \(J\) in the radial phase circle and an open spherical cap \(\Omega\) on which \(|A_0|\ge c_0>0\). In particular,
\[
M_0=\frac1P\int_0^P\|A_0(\sigma,\cdot)\|_{L^3(S^2)}^3\,d\sigma>0,
\qquad
M_0\ge \frac{c_0^3|J||\Omega|}{P}.
\]
The log-periodic tail theorem then yields
\[
\lim_{R\to\infty}
\frac{\|W(s_0)\|_{L^3(B_R)}^3}{\log R}=M_0.
\]

## Why one similarity phase suffices

Relative DSS and orthogonality imply, for every \(n\in\mathbb Z\),
\[
\|W(s_0+nS)\|_{L^3(B_R)}
=\|W(s_0)\|_{L^3(B_R)}.
\]
Indeed, each DSS step only rotates the field and the ball, preserving vector magnitude and Lebesgue measure. Thus a tail lower bound at one phase recurs exactly along \(s_n=s_0+nS\). A positive-measure interval of similarity phases is unnecessary when the objective is to force an unbounded sequence of physical \(L^3\) norms.

A merely measurable representative that is nonzero at one isolated point is not enough: continuity (or an explicit positive-measure lower-bound box) is essential.

## Transfer to the physical torus solution

Assume the Theorem 1.1 local tracking estimate
\[
\|u_{\rm per}(t)-u_T^*(t)\|_{H^1(B_{1/16})}
\le C\tau^{\kappa-1/4},\quad
u_T^*(t,x)=\tau^{-1/2}W(\log(T/\tau),x/\sqrt\tau),
\]
where \(\tau=T-t\) and \(\kappa>0\). Choose
\[
0<\alpha<\min\{1/2,2\kappa\},\quad
s_n=s_0+nS,\quad \tau_n=Te^{-s_n},\quad R_n=e^{\alpha s_n}=(T/\tau_n)^\alpha.
\]
The physical radius \(\rho_n=R_n\sqrt{\tau_n}=T^\alpha\tau_n^{1/2-\alpha}\) tends to zero. Sobolev and Hölder give
\[
\|u_{\rm per}(t_n)-u_T^*(t_n)\|_{L^3(B_{\rho_n})}
\le C T^{\alpha/2}\tau_n^{\kappa-\alpha/2}\to0.
\]
Exact \(L^3\) scaling and the profile tail limit therefore imply
\[
\|u_{\rm per}(t_n)\|_{L^3(B_{\rho_n})}
\ge M_0^{1/3}\big(\alpha\log(T/\tau_n)\big)^{1/3}(1+o(1))
\longrightarrow\infty.
\]
Hence \(\limsup_{t\uparrow T}\|u_{\rm per}(t)\|_{L^3(\mathbb T^3)}=\infty\).

## Consequence and limitations

This sharpens the certificate target: it is enough to establish a continuous nonzero radial-phase/angular coefficient at one similarity phase, together with the angular \(L^3\) remainder condition at that phase. Exact DSS supplies recurrence; no uniform-in-s lower-tail certificate is needed.

This is a conditional critical-norm consequence of the paper's profile and tracking hypotheses. It does **not** prove that the Alpöge–Buckmaster profile has such a coefficient, verify the missing certificate, establish profile existence, or independently prove blow-up. The coefficient and remainder still require extraction and rigorous enclosure from the actual profile data.
