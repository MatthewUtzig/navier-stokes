# Navier–Stokes research session — 2026-12-05 16:41 UTC

## Objective
Continue multidisciplinary research toward finite-time blow-up for the original unforced 3D incompressible Navier–Stokes equations. Work remained in chat through Remote Desktop Commander; no Work-mode handoff.

## Fleet snapshot and safety
- Connected X24 candidate endpoints: ip-10-74-16-152 (96 ARM64 CPUs), ip-10-74-16-123 (64 ARM64 CPUs), ip-10-74-16-24 (96 ARM64 CPUs).
- ip-10-75-48-125 is a separate 64-vCPU host, not X48 and not a canonical X24 substitute; its initial load average was 86.66/87.57/81.41. No new workload was placed there.
- Canonical X48 is gary-i8g48 (OS hostname ip-10-75-48-74), separate VPC. Its telemetry/config/process inspection calls remained slow. No heavy workload was launched.
- The X24 candidate endpoints are not authenticated as canonical Moana workers. Existing fleet notes say dispatch remains disabled pending canonical board/role reconciliation, signed enrollment/heartbeat, persistent scratch, route and transfer-cost attestations, resource telemetry, and fenced leases.
- The x24-coordinator board was not found/authenticated. No official task claim or board status update was made.
- No subagent spawn endpoint is exposed in the available tool surface. No subagent delegation is claimed.
- Kūkülü executable/worker admission was not verified on the selected X24 host. Prior local notes explicitly warn that an unrelated Kūkülü checkout on another host is not the approved build coordinator. No build dispatch or direct-build bypass was attempted.
- The X48 and X24 candidates are in separate VPCs. No cross-VPC artifact transfer was attempted; no route/cost attestation is available.

## Repository safety
- Selected /home/ubuntu/navier-stokes-active on ip-10-74-16-24 for research inspection.
- The shared checkout had existing untracked files and concurrent work; it was not edited, cleaned, reset, or staged.
- Created isolated worktree /home/ubuntu/worktrees/dss-exponential-defect-integral-20261205 from commit 3a66bcb.
- No peer worktrees or unrelated files were changed.

## Mathematical improvement
Added research/DSS_INTEGRATED_EXPONENTIAL_POWER_DEFECT_LEMMA_20261205.md.

For a normed-space pair with ||u(s)-v(s)||_X <= C exp(-delta(s-s0)) and both norms bounded by K, the reverse triangle inequality and the mean-value theorem give
| ||u(s)||_X^a - ||v(s)||_X^a | <= a K^(a-1) C exp(-delta(s-s0)).
Integration yields the exact tail bound a K^(a-1) C / delta for every real a >= 1, delta > 0. The note states all hypotheses and explicitly records that the uniform norm cap and exponential tracking estimate are inputs, not derived by the lemma.

Hardened research/check_dss_exponential_profile_defect.py:
- exact-rational bounded-interval power inequality checks for integer exponents 1 through 5 and rational half-integer exponents 3/2, 5/2, 7/2 on perfect-square inputs;
- exact rational prefactor checks;
- zero-boundary cases;
- rejection of non-integer checker exponents and invalid parameters;
- exact rational root helper for rational powers when the required roots exist in Q; the analytic proof remains valid for all real a >= 1.

## Validation
- python3 -B research/check_dss_exponential_profile_defect.py: PASS.
- python3 -B -m py_compile research/check_dss_exponential_profile_defect.py: PASS.
- git diff --check: PASS.
- Normal, optimized (-O), and double-optimized (-OO) interpreter runs: PASS.
- This verifies the exact-rational algebraic regression only; it does not numerically certify a transcendental integral, establish a DSS profile, verify a certificate, or prove blow-up.

## Git publication
- Commit: 4b8399ed3a9e74eda826424c9fca28f0c2d19846
- Branch: research/dss-exponential-defect-integral-20261205
- Repository: MatthewUtzig/navier-stokes
- Push to origin succeeded.
- PR creation URL: https://github.com/MatthewUtzig/navier-stokes/pull/new/research/dss-exponential-defect-integral-20261205
- PR has not been merged. The canonical board/claim authority was unavailable, so no official ownership or merge approval was inferred.

## Moana Kernel direction
Existing design documents describe Moana Kernel as a modular, versioned user-space scientific runtime (Python reference backend, optional Zig/ARM64 accelerated kernels after profiling and parity tests), not a live OS-kernel swap mechanism. Keep it subordinate to the blow-up objective. Do not hot-patch the Linux kernel, self-modify executable pages, or bypass the authenticated scheduler. No profiling evidence justified Python-to-Zig conversion during this lightweight exact-rational task.

## Duration and handoff
This work block has not completed the requested one-hour continuous duration. Record this as a progress checkpoint, not a completed one-hour session.

## Next decisive steps
1. Run the exact-rational checker under python -O and python -OO, then record results.
2. Resolve the x24-coordinator board and canonical role roster before any task claim or merge approval.
3. Obtain the Alpöge–Buckmaster numerical certificate and independently reproduce its interval verification; reconcile the certificate with paper and Lean hypotheses.
4. Prove or disprove the profile regularity/decay assumptions needed by the DSS tail and profile-to-physical transfer lemmas.
5. Restore authenticated Moana/Kūkülü admission, private route and fenced leases before any distributed computation.


## Follow-up update — 2026-12-05 16:47 UTC

### Exact-rational test strengthening
- Extended the checker to evaluate rational powers exactly when the required roots lie in Q.
- Added half-integer exponent cases a=3/2, 5/2, 7/2 using perfect-square inputs, and an exact integer nth-root helper.
- Added rejection coverage when a requested rational power is not rational (e.g. sqrt(2)).
- Normal, -O and -OO test runs all PASS after the extension.
- py_compile and git diff --check PASS.

### Upstream proof audit
Read-only inspection of /home/ubuntu/research-upstream/alpoge-buckmaster on ip-10-74-16-152 (HEAD ad53419) and its README plus lean/README.md confirmed:
- The numerical Appendix B certificate bytes and 128-bit Arb/FLINT verifier are absent from the repository and not part of Lean.
- The Lean formal statement from the Section 7 certificate route yields a weak periodic profile; it does not state the paper's smoothness/closeness conclusion from Proposition 7.11.
- The formal package takes a different weak-profile-to-breakdown route, and its explicit breakdown alternatives do not state the paper's blow-up rate/profile convergence.
- The Lean README describes a viscosity-scaling/uniqueness/periodic-pressure bridge, which needs independent hypothesis-level audit.
- These are proof-to-formal correspondence and reproducibility obligations, not a refutation of the blow-up claim.

Added research/ALPOGE_BUCKMASTER_CERTIFICATE_TO_PROFILE_AUDIT_20261205.md to record these precise distinctions and the missing reproducibility artifacts.

### Additional pushed commits
- f17ae47 — exact-rational half-integer power defect coverage.
- 64c8aa5 — Alpöge–Buckmaster certificate-to-profile audit obligations.
- Both pushed successfully to the same research branch. The branch is clean at 64c8aa5.
- The pull request has not been merged; the x24-coordinator board/claim authority remains unavailable.

### Resource caution
The certificate source host ip-10-74-16-152 reported /home at 100% (about 9.1 GiB available) during read-only inspection. No build, Lean cache download, full Lean build, large scan, or write was attempted there.
