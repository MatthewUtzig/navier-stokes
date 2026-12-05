# Quantitative radius and phase-window dependency in the DSS L3 transfer

**Date:** 2026-12-05
**Parent:** `DSS_L3_TRANSFER_MINIMAL_CONTAMINATION_THRESHOLD.md`
**Status:** conditional quantitative bookkeeping; no profile or Navier–Stokes solution constructed.

## 1. Explicit radius required for a target L3 level

Assume the profile satisfies, for all sufficiently large R,
\[
\int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds
\ge K\log(R/R_*),\qquad K>0.
\]
To guarantee that the period average exceeds (2M)^3, it is sufficient to choose
\[
R>R_*\exp\left(\frac{8P}{K}M^3\right).
\]
Indeed, this choice makes K log(R/R*)/P > 8M^3. Therefore at some phase s_M,
\[
\|W(s_M)\|_{L^3(B_R)}>2M.
\]
If the profile is continuous into L3(B_R), there is an open phase interval I_M around s_M on which the norm exceeds 3M/2.

## 2. The hidden quantitative dependency

The interval length ell_M=|I_M| depends on the local L3 continuity modulus of W at radius R(M). The logarithmic averaged lower bound alone gives no lower bound for ell_M. In particular, it does not imply that inf_M ell_M is positive.

Consequently, the minimal-contamination hypothesis must be checked at the M-dependent scale:
\[
\limsup_{S\to\infty}\sup_{a\ge S}
|\{s\in[a,a+P]:e_{R(M)}(s)>M/2\}|<\ell_M.
\]
A fixed absolute bad-time measure bound is not enough unless it is known to sit below every required ell_M. A quantitative theorem would need an explicit continuity modulus or a direct lower bound for the measure of the profile's high-norm phase set.

## 3. What is proved and what remains open

The radius formula is a direct consequence of the assumed logarithmic period-integral lower bound. The existence of I_M follows from continuity, but its length is not quantified by that assumption.

This isolates a concrete next mathematical target: derive a usable lower bound for ell_M from the profile equation and its regularity estimates, then compare it with a tracking-error bad-set bound. Without that comparison, the transfer theorem remains conditional.

This note does not construct W, prove the tracking estimate, verify a numerical certificate, or establish blow-up.
