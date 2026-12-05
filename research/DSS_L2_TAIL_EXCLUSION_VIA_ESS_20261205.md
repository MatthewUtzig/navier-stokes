# Excluding the zero radial tail coefficient for a strong DSS profile

**Date:** 2026-12-05  
**Status:** conditional analytic lemma; applies to the strong smooth profile class when the stated pointwise decay and pressure-gauge bounds are available. It is not an independent proof that the candidate profile exists.

## Main statement

Let \(W(s,y)\) be a nonzero smooth backward discretely self-similar profile of period \(\mathcal P>0\), with fixed orthogonal monodromy \(U\):
\[
W(s+\mathcal P,y)=U W(s,U^{-1}y).
\]
Assume
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla Q=\nu\Delta W,
\qquad \nabla\cdot W=0,
\]
and uniform-in-\(s\) bounds
\[
|W(s,y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_1(1+|y|)^{-2},
\]
\[
|Q(s,y)-c(s)|\le C_2(1+|y|)^{-2}
\]
for a spatially constant pressure gauge \(c(s)\).

Let
\[
\Sigma(R)=\int_0^{\mathcal P}\int_{\partial B_R}|W(s,y)|^2\,dS\,ds
\]
be the period-integrated spherical trace, and suppose the corrected trace estimate holds:
\[
|\Sigma(R)-L|\le C_\Sigma R^{-2}.
\]

Then
\[
\boxed{L>0.}
\]

The proof is by contradiction and uses the endpoint \(L^\infty_tL^3_x\) regularity theorem of Escauriaza–Seregin–Šverák.

## 1. Fixed-time ball energy identity

Define
\[
\begin{aligned}
M_s(R)&=\int_{B_R}|W(s,y)|^2\,dy,\\
\Sigma_s(R)&=\int_{\partial B_R}|W(s,y)|^2\,dS,\\
G_s(R)&=\int_{B_R}|\nabla W(s,y)|^2\,dy,\\
C_s(R)&=\int_{\partial B_R}|W|^2W\cdot n\,dS,\\
P_s(R)&=\int_{\partial B_R}(Q-c(s))W\cdot n\,dS,\\
D_s(R)&=\int_{\partial B_R}W\cdot\partial_nW\,dS.
\end{aligned}
\]

Pair the profile equation with \(W\) and integrate over \(B_R\):
\[
\frac12\partial_s M_s(R)
+\frac14\big(R\Sigma_s(R)-M_s(R)\big)
+\frac12 C_s(R)+P_s(R)
=-\nu G_s(R)+\nu D_s(R).
\]

Equivalently,
\[
\partial_s M_s(R)
=\frac12M_s(R)-\frac12R\Sigma_s(R)+h_s(R),
\]
where
\[
h_s(R)=-C_s(R)-2P_s(R)-2\nu G_s(R)+2\nu D_s(R).
\]

## 2. Uniform control of the non-spherical forcing terms

The stated pointwise bounds imply, uniformly for \(R\ge1\) and \(s\),
\[
|C_s(R)|\le C R^{-1},\qquad
|P_s(R)|\le C R^{-1},\qquad
|D_s(R)|\le C R^{-1}.
\]

Also,
\[
G_s(R)\le\int_{\mathbb R^3}C_1^2(1+|y|)^{-4}\,dy\le C.
\]
Consequently,
\[
|h_s(R)|\le H
\]
for a constant \(H\) independent of \(s\) and \(R\).

The pressure estimate uses the gauge \(c(s)\). A spatial constant does not affect the flux because
\(\int_{\partial B_R}W\cdot n\,dS=0\).

## 3. Use periodicity before taking a spatial limit

Orthogonality of \(U\) and invariance of \(B_R\) imply
\[
M_{s+\mathcal P}(R)=M_s(R),\qquad
\Sigma_{s+\mathcal P}(R)=\Sigma_s(R).
\]

Solve the scalar ODE
\[
M_s'=\frac12M_s-\frac12R\Sigma_s+h_s
\]
over one period and impose \(M_{s+\mathcal P}=M_s\). This gives
\[
M_s(R)=
\frac{1}{e^{\mathcal P/2}-1}
\int_s^{s+\mathcal P}
e^{(s+\mathcal P-\sigma)/2}
\left(\frac12R\Sigma_\sigma(R)-h_\sigma(R)\right)d\sigma.
\]

Since \(\Sigma_\sigma(R)\ge0\), the exponential weight is at most
\(e^{\mathcal P/2}\), and \(|h_\sigma(R)|\le H\),
\[
0\le M_s(R)\le
\frac{e^{\mathcal P/2}}{e^{\mathcal P/2}-1}
\left(\frac12R\Sigma(R)+\mathcal P H\right).
\]

If \(L=0\), the trace estimate gives
\[
0\le\Sigma(R)\le C_\Sigma R^{-2}.
\]
It follows that
\[
\sup_{s\in\mathbb R,\ R\ge1}M_s(R)<\infty.
\]
Monotone convergence in \(R\) therefore yields
\[
\sup_s\|W(s)\|_{L^2(\mathbb R^3)}<\infty.
\]

This step is important: it upgrades period-integrated \(L^2\) control to a uniform-in-slice \(L^\infty_sL^2_y\) bound. It uses the fixed-time energy ODE and DSS periodicity, not an unjustified exchange of a supremum with a time integral.

## 4. Convert the profile into a critical-space solution

The pointwise velocity bound gives \(\sup_s\|W(s)\|_\infty<\infty\). Hence
\[
\|W(s)\|_3^3
\le \|W(s)\|_\infty\|W(s)\|_2^2,
\]
so
\[
\sup_s\|W(s)\|_3<\infty.
\]

For \(t<T\), set \(\tau=T-t\), \(s=\log(T/\tau)\), and
\[
u(t,x)=\tau^{-1/2}W\left(s,\frac{x}{\sqrt\tau}\right).
\]
This is an exact smooth unforced Navier–Stokes solution for \(t<T\), and scaling gives
\[
\sup_{t<T}\|u(t)\|_3
=\sup_s\|W(s)\|_3<\infty.
\]

It is also a finite-energy suitable solution on every interval \([t_0,T)\):
\[
\|u(t)\|_2^2=\tau^{1/2}\|W(s)\|_2^2,
\]
and
\[
\int_{t_0}^{T}\|\nabla u(t)\|_2^2\,dt
=\int_{s_0}^{\infty}\tau^{1/2}\|\nabla W(s)\|_2^2\,ds<\infty.
\]
The uniform gradient bound follows from \(|\nabla W|\le C_1(1+|y|)^{-2}\).

By the Escauriaza–Seregin–Šverák endpoint regularity theorem, a suitable weak solution with
\(u\in L^\infty_tL^3_x\) is regular at \(T\). Thus \(u\) is bounded in a neighborhood of \((T,0)\).

For every fixed \(y\),
\[
W(s,y)=\sqrt{\tau}\,u(t,\sqrt{\tau}\,y)\longrightarrow0
\qquad(s\to\infty).
\]

## 5. DSS recurrence forces the profile to vanish

Iterating the monodromy relation gives
\[
W(s+n\mathcal P,y)=U^nW(s,U^{-n}y).
\]

Because \(U\in O(3)\) and \(O(3)\) is compact, there is a sequence
\(n_k\to\infty\) such that \(U^{n_k}\to I\). Continuity of \(W\) then gives
\[
W(s+n_k\mathcal P,y)\longrightarrow W(s,y).
\]
But the regularity conclusion in the previous section gives
\(W(s+n_k\mathcal P,y)\to0\). Therefore \(W(s,y)=0\) for every \(s,y\), contradicting the nonzero-profile assumption.

This contradiction excludes \(L=0\), proving \(L>0\).

## 6. Consequence for the certificate audit

For any nonzero profile in the strong smooth class above, the corrected every-sphere trace estimate now yields
\[
\Sigma(R)\ge L/2
\]
for all sufficiently large \(R\), with the threshold supplied by the quantitative trace estimate.

This is a useful necessary condition for the numerical certificate: a nonzero certified profile cannot have vanishing leading period-integrated spherical \(L^2\) trace.

## 7. Scope and proof obligations

- The result is conditional on the strong profile decay and pressure-gauge bounds stated above. These hypotheses must be matched line-by-line against the paper's profile-to-blowup theorem and the certificate-to-profile theorem.
- The endpoint regularity input is the established \(L^\infty_tL^3_x\) criterion of Escauriaza, Seregin and Šverák (2003).
- The argument does not establish existence of a DSS profile.
- The argument does not verify the missing numerical certificate.
- The argument does not by itself prove the full blow-up theorem.

The main contribution is a rigorous route from the corrected \(L=0\) finite-part branch to a contradiction, provided the strong profile hypotheses are indeed available.


## References

- L. Escauriaza, G. A. Seregin and V. Šverák, *\(L_{3,\infty}\)-solutions of Navier–Stokes equations and backward uniqueness*, Russian Mathematical Surveys **58** (2003), 211–250. Endpoint regularity input.
- L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (2026), profile-to-blowup theorem and its strong smooth profile hypotheses.


## Exact-rational regression

The companion script **check_dss_l2_tail_exclusion.py** checks the periodic scalar ODE solution formula, the \(R\Sigma(R)\) contribution, and the uniform-in-\(R\) mass bound using exact rational arithmetic. It checks only the scalar algebra; it does not verify the PDE profile, its decay hypotheses, suitability of the physical solution, or the Escauriaza--Seregin--Šverák theorem.
