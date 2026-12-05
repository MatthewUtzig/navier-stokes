# DSS zero-trace ESS proof: physical-time normalization audit

**Date:** 2026-12-05
**Status:** exact chain-rule correction to the physical reconstruction in open PR #491. This is an audit of one proof step, not a blow-up theorem.

## Finding

The profile equation in Alpöge–Buckmaster (1.2) is
\[
W_s+\tfrac12W+\tfrac12(y\cdot\nabla)W-\Delta W
 +(W\cdot\nabla)W+\nabla q=0.
\]
Their physical reconstruction (1.4) uses
\[
\tau=T-t,\quad y=x/\sqrt\tau,\quad
s=\log(T/\tau),\quad
u=\tau^{-1/2}W(s,y),\quad p=\tau^{-1}q(s,y).
\]
In contrast, open PR #491, `DSS_ZERO_TRACE_EXCLUSION_SUITABLE_WEAK_ESS_20261205.md`, §5 writes
\(s=-\tfrac12\log\tau\) while retaining the same profile equation and ansatz.

That factor of two is not a harmless change of period. It changes the coefficient of \(W_s\) in the physical Navier–Stokes residual.

## Exact calculation

For the general parameterization \(s=a\log(T/\tau)\), direct differentiation gives
\[
\partial_t u=\tau^{-3/2}
\left(\tfrac12W+aW_s+\tfrac12 y\cdot\nabla W\right).
\]
The remaining terms satisfy
\[
-\Delta_xu+(u\cdot\nabla_x)u+\nabla_xp
=\tau^{-3/2}
\left(-\Delta W+(W\cdot\nabla)W+\nabla q\right).
\]
Writing \(\mathcal P(W,q)\) for the left side of the profile equation, the physical residual is therefore
\[
\partial_tu-\Delta_xu+(u\cdot\nabla_x)u+\nabla_xp
=\tau^{-3/2}\left(\mathcal P(W,q)+(a-1)W_s\right).
\]
Thus a general profile solving (1.2) produces an exact physical solution only with \(a=1\), i.e. \(s=\log(T/\tau)\). For the PR #491 choice \(a=1/2\), the residual is
\[
-\tfrac12\tau^{-3/2}W_s,
\]
which need not vanish. It vanishes in this calculation only in the additional stationary case \(W_s\equiv0\), which is not a hypothesis of the DSS profile theorem.

The recurrence period also confirms the normalization: if \(W(s+S,y)=R W(s,R^{-1}y)\), then \(a=1\) gives physical scale factor \(\lambda=e^{-S}\), as in paper (1.5); \(a=1/2\) instead gives \(\lambda=e^{-2S}\).

## Correction and scope

Replace the PR #491 §5 definition by
\[
s=\log\frac{T}{T-t}=-\log\tau+\log T
\]
(or \(s=-\log\tau\) when \(T=1\)). The profile-time energy ODE and the spatial scaling identities are unchanged. In particular,
\[
\|u(t)\|_3=\|W(s)\|_3,\qquad
\|\nabla u(t)\|_2=\tau^{-1/4}\|\nabla W(s)\|_2.
\]
But the ESS application must use the corrected physical solution; the half-speed ansatz does not establish it for a general time-dependent profile.

This finding does not disprove the zero-trace conclusion. It identifies a precise correction required before the proof in PR #491 can claim that its reconstructed field solves the original Navier–Stokes equations. The independent local-ESS route in the research staging note uses \(s=\log(T/\tau)\), consistent with the paper.

## Sources

- Alpöge–Buckmaster, equations (1.2), (1.4), and (1.5): https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf
- Open audit target: https://github.com/MatthewUtzig/navier-stokes/pull/491

## Verification boundary

The companion script checks the exact time-reparameterization coefficient and the scale-period relation using rational arithmetic. It does not verify the profile, certificate, trace law, or ESS theorem.
