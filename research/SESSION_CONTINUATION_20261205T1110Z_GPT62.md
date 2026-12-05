# Navier–Stokes research continuation — 2026-12-05 11:10 UTC onward

## Checkout and GitHub state
- Working checkout: `/home/ubuntu/navier-stokes-active` on `ip-10-74-16-24`.
- Repository: `MatthewUtzig/navier-stokes`.
- Branch: `research/dss-l3-time-averaged-tracking-20261205`.
- Parent PR #281 was already merged upstream at commit `40e487c`; its later branch updates were not part of that merged PR.
- New follow-on PR: #313, https://github.com/MatthewUtzig/navier-stokes/pull/313.
- This branch was synchronized with current `origin/main`; a content conflict in the pressure-gradient note was resolved by preserving both the incompressibility reduction and the L6 alternative.
- Latest push succeeded. PR #313 remains OPEN pending GitHub mergeability/check evaluation. No force push was used.

## Mathematical work
1. Refined the Calderón–Zygmund pressure-gradient envelope using incompressibility before estimating the singular integral:
   `partial_j(W_i W_j)=W_j partial_j W_i`.
   This reduces the pressure derivative to three Riesz compositions and improves the sufficient prefactor from 6 to (3\sqrt3), under the same global (L^\infty\cap W^{1,3}) profile assumptions.
2. Integrated the concurrent local-plus-tail pressure estimate. It decomposes the singular integral into a local (L^3) Calderón–Zygmund term and a separated far-field kernel term. Under (W=O(r^{-1})), (
abla W=O(r^{-2})), the exterior contribution to (|
abla q|_{L^3(B_R)}) is (O(R^{-2})).
3. Preserved the separate global (L^6\times L^6) sufficient pressure hypothesis from the updated main branch. These are alternative certificate interfaces, not deductions from the weak-profile class.

All estimates are conditional. They do not construct a DSS profile, establish physical-solution tracking, or prove blow-up.

## Validation
- `research/check_dss_l3_pressure_local_tail.py`: PASS; exact-rational radial exponent checks, including critical (R^{-2}).
- `research/check_dss_l3_phase_window_lipschitz_bound.py`: PASS, five exact-rational cases.
- `research/check_dss_l3_transfer_sliding_window_measure.py`: PASS.
- `research/check_dss_l3_transfer_time_averaged_error.py`: PASS.
- `PYTHONPATH=research python3 -m unittest test_moana_admission test_moana_contracts test_dss_profile_bounds_pipeline`: PASS, 44 tests.
- `git diff --check`: PASS.
- No Lean or numerical build was required for these analytic documentation/checker changes; no build was run outside Kūkülü.

## Moana / fleet / compute constraints
- The canonical x24-coordinator board remains inaccessible in the connected tool surface. No official task claim or board status update was made.
- The current Moana preflight returned BLOCKED with zero of four workers ready. Missing/invalid coordinator VPC/private IP, canonical worker identity and role, signed heartbeat, private route/handshake, transfer-cost verification, fresh telemetry, persistent scratch and operator admission prevent safe dispatch.
- The connected endpoints do not resolve the conflicting roster snapshots. Do not infer identity from hostnames, IPs or architecture.
- `gary-i8g48` is the recorded X48 coordinator, but its expected workspace is not accessible through the current device registration. The separately reachable `ip-10-75-48-125` is not substituted for X48.
- No subagent/worker jobs were dispatched, no cross-host artifacts transferred, and no process was killed.
- No research process was observed saturating CPU after validation; no Python-to-Zig conversion was justified. No custom assembly or runtime kernel swapping was attempted.

## Remaining work
1. Obtain canonical x24-coordinator board access and resolve the contradictory worker roster.
2. Restore authenticated Kūkülü enrollment and Moana signed worker receipts; then re-run admission before dispatch.
3. Obtain the actual Alpöge–Buckmaster certificate and independent interval verifier; the present local repository work does not address that missing artifact.
4. Derive certified local profile norms and the pressure tail integral from the candidate profile, rather than assuming them.
5. Prove the moving-window physical-solution tracking hypothesis.
6. Resolve PR #313 review/merge state; do not force-push or bypass required checks.

## Duration
This note records the work actually performed in this continuation. A full one-hour work interval has **not** been established and is not claimed.
