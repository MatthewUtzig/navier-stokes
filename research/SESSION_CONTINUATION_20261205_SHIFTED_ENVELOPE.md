# Session continuation — shifted strain–vorticity envelope

**Date:** 2026-12-05  
**Worktree:** research/shifted-strain-vorticity-envelope-20261205 (based on the joint-strain-vorticity closure branch at bd3d021)  
**Base commit at start:** bd3d021  
**Status:** NS-U03 merged via PR #167 and the NS-U04 local Lp tracking proof bridge merged via PR #168. The quantitative enstrophy-to-local-L2 nondegeneracy extension is now being developed on a separate branch.

## 1. Mathematical improvements

### NS-U03a — exact shifted joint envelope

For a trace-free velocity gradient \(G=S+K\), the exact fixed-\(|G|_F=g\) maximum of
\[
(\lambda_{\max}(S)-\alpha)_+^m|\omega|^2
\]
is the closed-form envelope \(\mathcal E_{m,\alpha}(g)\) documented in JOINT_SHIFTED_STRAIN_VORTICITY_ENVELOPE.md. It retains the positive similarity-drift shift \(\alpha=1/4\), rather than discarding it before applying the unshifted sharp constant.

The derivation reduces to a one-variable maximization in \(z=|S|_F/g\). The optimizer is
\[
z_*=\frac{\alpha+\sqrt{\alpha^2+\tfrac23m(m+2)g^2}}
{(m+2)\sqrt{2/3}\,g}.
\]
The envelope is sharp over all trace-free matrices at fixed Frobenius norm. It is not a claim that a global profile attains equality.

### NS-U03b — general-moment certified-cap closure

The ratio of the shifted envelope to \(C_mg^{m+2}\) is nondecreasing in \(g\). A certified full-space, full-period cap \(g\le G_*\) therefore supplies a strict multiplicative improvement \(R_{m,1/4}(G_*)<1\) in the existing Sobolev closure for every \(2\le m\le4\). This generalizes the existing quadratic gradient-cap closure and includes the quartic endpoint. The first-moment identity also forces any global cap to satisfy G_* >= sqrt(3/2)(1/4 + nu A/B) > sqrt(6)/8.

Both results remain conditional profile constraints. No profile, numerical certificate, or unforced blow-up solution has been constructed or independently verified.
## 2. Files changed

- JOINT_SHIFTED_STRAIN_VORTICITY_ENVELOPE.md — exact formula, proof, shifted corollary, profile inequality, and general-moment cap consequence.
- check_joint_shifted_strain_vorticity_envelope.py — 80-digit Decimal regression for the optimizer, threshold, zero-shift limit, quadratic closed form, and cap-ratio monotonicity.
- MOANA_KERNEL_NS_PLUGIN.md — Moana Kernel task/artifact/admission/private-sync contract for NS-U03.
- research/README.md and repository README.md — indexes updated.
- MASTER_PROMPT.md — NS-U03 and Moana admission requirements added.

## 3. Validation performed

The following passed on the X48 coordinator, pinned to one CPU and run at low priority:

- check_joint_shifted_strain_vorticity_envelope.py
- check_joint_strain_vorticity_sobolev_closure.py
- check_tracefree_strain_sobolev_sharpening.py
- check_periodic_profile_enstrophy_balance.py
- check_vorticity_profile_balance.py
- check_strain_time_supremum_product.py
- git diff --check

The new checker tests moment orders \(m=1,\ldots,6\), 101 values of the matrix split parameter, the \(\alpha=0\) limit, the \(m=2\) explicit formula, and the monotone certified-cap ratio. These are regressions for algebraic statements, not validation of the PDE profile hypotheses.

## 4. Moana and fleet status

- Four remote hosts were reachable: one X48 coordinator and three X24 candidates. The canonical fourth X24 worker is not identified in the current connected roster.
- IMDSv2 confirms the hub and X24 candidates are in distinct VPCs. The kernel route to the hub uses the X24 default gateway; AWS route-table target evidence is unavailable because AWS CLI is not installed. Do not infer peering or Transit Gateway routing from the private destination address alone.
- The live Moana/Kūkülü audit reports no eligible authenticated workers. Canonical worker identities and worker configurations are not verified. Keep dispatch disabled.
- No subagent-spawn endpoint is exposed in this tool session. Do not launch ad-hoc remote jobs or bypass Moana/Kūkülü.
- The observed load was dominated by concurrent Git fetch/pack/prune activity, with elevated I/O pressure. No Python hot loop at 100% CPU was identified; no Zig rewrite is justified.
- No cross-host transfer, X24 compute dispatch, build, or credential change was performed.

## 5. Follow-on NS-U04 proof bridge

A separate branch now develops LP_TRACKING_TO_SMOOTH_BREAKDOWN.md and check_lp_tracking_blowup_scaling.py. The local (L^p) criterion reduces the tracking requirement to a profile-gradient lower bound and a smaller local tracking error; the (p=2) case gives the (	au^{-1/4}) lower bound. It remains to verify the actual Alpöge–Buckmaster perturbation theorem supplies this local gradient (L^2) bound.

## 6. Next smallest falsifiable tasks

1. Commit and push the reviewed NS-U03 note, checker, plugin contract, and indexes on the research branch; reconcile against the current fork main before any merge.
2. Obtain an authenticated read-only AWS route-table view and verify the private path before enabling artifact sync.
3. Restore the signed Moana/Kūkülü worker configs and identify the canonical fourth X24 identity before dispatch.
4. Apply the exact envelope to the missing profile certificate once its data and outward-rounded tail/quadrature bounds are available.
5. Independently review the profile-tracking estimates required to convert the candidate recurrent profile into smooth-data blow-up.

The requested one-hour session has not been completed. No unattended research process was left running.
