# Session continuation — quantitative enstrophy-to-local-\(L^2\) tracking threshold

**Date:** 2026-12-05  
**Branch:** research/enstrophy-local-gradient-nondegeneracy-20261205  
**Parent:** current `origin/main` after NS-U03 and NS-U04 merges.  
**Status:** analytic lemma and exact-rational tail regression added; publication pending.

## 1. New mathematical improvement

The local \(L^p\)-tracking criterion already proves that a profile-gradient norm lower bound \(c_W\) and a smaller tracking error \(e_E<c_W\) rule out smooth continuation. This continuation derives an explicit \(c_W\) from the profile's period-averaged enstrophy:
\[
B=\frac1S\int_0^S\int_{\mathbb R^3}|\omega(s,y)|^2\,dy\,ds.
\]
Some phase has \(\|\omega(s_0)\|_2^2\ge B\). With the certified uniform tail \(|\omega|\le C_\omega(1+|y|)^{-2}\), choose
\[
R\ge\max\{0,8\pi C_\omega^2/B-1\}.
\]
Then the exterior enstrophy is at most \(B/2\), the local vorticity mass is at least \(B/2\), and
\[
\|\nabla W(s_0)\|_{L^2(B_R)}\ge\sqrt B/2.
\]
DSS rotation repeats this norm along \(s_n=s_0+nS\). Thus the explicit sufficient tracking gate is
\[
\limsup_n\|\nabla E(s_n)\|_{L^2(B_R)}<\sqrt B/2.
\]
The local physical gradient then obeys
\[
\|\nabla u(t_n)\|_{L^2(B_{R\sqrt{\tau_n}})}
\ge c\,\tau_n^{-1/4}.
\]

## 2. Files added or updated

- LP_TRACKING_TO_SMOOTH_BREAKDOWN.md — quantitative enstrophy-based nondegeneracy and explicit tail radius added to the local \(L^p\) criterion.
- SELF_SIMILAR_PROFILE_L2_NONDEGENERACY_CLOSURE.md — corrected and quantified closure audit.
- MOANA_KERNEL_NS_PLUGIN.md — NS-U04 gate now includes \(B\), \(C_\omega\), \(R\), and \(\sqrt B/2\).
- check_enstrophy_tail_radius.py — exact-rational antiderivative, monotonicity, and radius-bound regression.
- README.md, research/README.md, MASTER_PROMPT.md, and prior session handoff updated.

## 3. Validation

- check_enstrophy_tail_radius.py
- check_lp_tracking_blowup_scaling.py
- check_joint_shifted_strain_vorticity_envelope.py
- git diff --check

The tests check scaling and tail algebra. They do not validate the profile certificate or the nonlinear PDE tracking estimate.

## 4. Remaining decisive proof obligation

Independently verify that the Alpöge–Buckmaster perturbation theorem supplies
\[
\limsup_n\|\nabla E(s_n)\|_{L^2(B_R)}<\sqrt B/2
\]
for a radius \(R\) supported by the certified vorticity tail. The period enstrophy \(B\), decay constant \(C_\omega\), profile regularity, and numerical tail bounds must come from the actual profile certificate. Do not infer them from a finite grid.

## 5. Moana/fleet constraints

Moana dispatch remains disabled until canonical worker identity, authenticated Kūkülü admission, resource limits, and private VPC routing are verified. No cross-host artifact transfer or X24 compute was performed. No Python hot loop at 100% CPU was identified; no Zig rewrite is justified. No subagent-spawn endpoint was exposed in the current tool session.
