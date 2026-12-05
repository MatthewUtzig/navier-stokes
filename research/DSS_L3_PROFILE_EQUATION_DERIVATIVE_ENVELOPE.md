# PDE-derived local similarity-time derivative envelope for DSS L3 transfer

**Date:** 2026-12-05  
**Parent:** `DSS_L3_QUANTITATIVE_PHASE_WINDOW_LIPSCHITZ_BOUND.md`  
**Status:** conditional local estimate derived from the unforced similarity-profile equation; no profile or Navier–Stokes solution constructed.

## 1. Similarity-profile equation

For the convention \(u(t,x)=(T-t)^{-1/2}W(s,y)\), \(s=-\log(T-t)\), and \(y=(x-x_0)/\sqrt{T-t}\), the unforced profile equation is

\[
\partial_s W
=\nu\Delta W-(W\cdot\nabla)W
-\frac12(y\cdot\nabla)W-\frac12W-\nabla q,
\qquad \nabla\cdot W=0.
\]

The signs follow from the chain-rule audit in `SIMILARITY_PROFILE_EQUATION_AUDIT.md`.

## 2. Local L3 derivative envelope

For a fixed ball \(B_R\), define the period-uniform quantities

\[
\begin{aligned}
A_0(R)&=\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_{L^3(B_R)},\\
A_1(R)&=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla W(s)\|_{L^3(B_R)},\\
A_2(R)&=\operatorname*{ess\,sup}_{s\in[0,P]}\|\Delta W(s)\|_{L^3(B_R)},\\
A_\infty(R)&=\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_{L^\infty(B_R)},\\
A_q(R)&=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla q(s)\|_{L^3(B_R)}.
\end{aligned}
\]

Assume these quantities are finite and that the profile equation holds strongly enough to give an absolutely continuous L3(B_R)-valued representative. Since \(|y|\le R\) on \(B_R\), Hölder's inequality gives

\[
\|(W\cdot\nabla)W\|_{L^3(B_R)}
\le A_\infty(R)A_1(R),
\]

and

\[
\|(y\cdot\nabla)W\|_{L^3(B_R)}
\le R A_1(R).
\]

Consequently,

\[
\boxed{
\operatorname*{ess\,sup}_{s\in[0,P]}
\|\partial_sW(s)\|_{L^3(B_R)}
\le L_R^{\rm PDE}
:=\nu A_2+A_\infty A_1+\frac R2A_1+\frac12A_0+A_q.
}
\]

The estimate is local and explicit. It makes clear that a usable phase-window bound requires local control of the Laplacian, nonlinear transport, pressure gradient, and first derivative—not merely a spatially smooth-looking numerical profile.

## 3. Consequence for the phase interval

Substitute \(L_R^{\rm PDE}\) into the phase-window estimate:

\[
\delta_M(R)=
\begin{cases}
P/4,&L_R^{\rm PDE}=0,\\
\min\{P/4,M/(4L_R^{\rm PDE})\},&L_R^{\rm PDE}>0.
\end{cases}
\]

If the period-averaged profile lower bound selects \(R=R(M)\), the sliding-window tracking condition need only deliver

\[
\int_I\|U(s)-W(s)\|_{L^3(B_{R(M)})}^3\,ds
<\frac{M^3}{8}\,2\delta_M(R(M))
\]

on one recurrence window I. This is an explicit target for a future stability estimate.

## 4. Important limitations

- The finiteness of the five envelopes is an assumption, not a consequence of the weak-profile statement alone.
- The pressure-gradient envelope must use the same canonical pressure gauge as the profile equation; adding an arbitrary time-dependent spatial constant to q does not change its gradient, but pressure recovery and decay still require proof.
- Relative periodicity up to an orthogonal map preserves centered-ball L3 norms and the corresponding derivative norms.
- The bound can deteriorate badly as R(M) grows. No uniform-in-M lower bound for the phase-window length follows.
- This estimate does not establish the tracking property for a physical solution, the profile existence, or a blow-up theorem.

## 5. Next decisive estimate

A candidate profile construction should report certified bounds for \(A_0,A_1,A_2,A_\infty,A_q\) on every ball used by the radius-selection argument. The certificate should include exterior-tail bounds and the pressure gauge, not only values on a finite computational grid.

**Conclusion:** the local similarity-time Lipschitz constant needed by the quantitative L3 transfer can be bounded directly from five local profile norms through the unforced PDE. The remaining difficulty is to obtain those bounds for an actual profile and match them with a physical-solution tracking estimate.
