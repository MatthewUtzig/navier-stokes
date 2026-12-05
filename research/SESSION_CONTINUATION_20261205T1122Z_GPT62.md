# Navier–Stokes continuation — 2026-12-05 11:22 UTC

## Scope
Continued master blow-up research directly through Remote Desktop Commander. No Work-mode handoff.

## Live fleet and resource findings
- X48 candidate ip-10-75-48-125 is reachable, ARM64, 64 CPUs. Current sampled load was ~100 on 64 CPUs, with many concurrent Git status/show/index/pack jobs. Do not add builds, Git maintenance, broad searches, or dispatch.
- ip-10-74-16-24 is reachable (96 CPUs), moderate load at sampling, with the existing `/home/ubuntu/navier-stokes-active` checkout. Used for bounded documentation-level work only.
- ip-10-74-16-123 is reachable but has no `~/.config/kukulu-fleet` worker configuration and no worker wrapper found. Not admitted.
- ip-10-74-16-152 is reachable and has a persistent `/voltmp` mount and Kūkülü fleet certificate material, but `/home` is full (prior handoff ~12 MiB free) and an existing Python verifier is using ~100% CPU. No dispatch or writes.
- The December 5 pinned Moana v92 roster note says x24-01 is conditional compute only after explicit enablement and fresh admission; x24-02 and x24-i8g are observer/repository-observation only; lanai2 is outside the four-X24 roster. No fresh signed worker lease, two-sample admission receipt, private route/transfer attestation, or trusted scheduler endpoint was verified. No worker dispatch or inter-host transfer.
- x24-02 and x24-01 named registrations are offline; the original x24 registration is offline. Do not infer logical roles from IP aliases.

## Mathematical improvement
Added `research/DSS_L3_TIME_INTEGRATED_PRESSURE_VARIATION.md`:
- Starting from canonical decaying whole-space pressure, CZ + product rule gives
  `||grad q(s)||_3 <= 2 C_p,3 ||W(s)||_infty ||grad W(s)||_3`.
- Hölder in similarity time yields the integrated pressure contribution
  `int_0^P ||grad q||_3 ds <= 2 C_p,3 ||W||_{L2_t L∞_x} ||grad W||_{L2_t L3_x}`.
- Combined with integrable local profile-equation terms, this gives a total-variation bound for the (L^3(B_R))-valued profile and a profile-dependent continuity modulus.
- Crucial limitation: no family-uniform positive phase window follows without uniform integrability / a quantitative modulus. No profile existence or blow-up theorem is claimed.
- Added an index entry to `research/README.md`.

## Git / publication
- Checkout: `/home/ubuntu/navier-stokes-active`.
- Branch: `research/canonical-pressure-elimination-20261205`, existing PR #321.
- Commit `d2c4f6b` pushed successfully to MatthewUtzig/navier-stokes.
- PR #321 remains OPEN, merge state UNKNOWN, no status checks and no reviews reported. Do not merge without mathematical review and required checks.
- The pre-existing untracked `research/SESSION_CONTINUATION_20261205T1114Z_GPT62.md` was left untouched.
- `git diff --check` passed before commit; no PDE computation was run for this document-only estimate.

## Moana Kernel
- The staged design remains a user-space, domain-neutral runtime with X48 control plane, signed identity/fencing, fail-closed admission, private-VPC transfer evidence, one serialized build slot, Python reference kernels, and Zig promotion only after profiling/equivalence tests.
- No trusted live Moana scheduler or MauiMake build queue was verified in this continuation. The old x48 load and storage contention make build activity inappropriate.
- No Python-to-Zig conversion is justified: no newly authored research kernel was measured at sustained 100% CPU. Do not implement self-modifying executable-memory swapping; keep runtime module loading typed, versioned, validated, and rollback-capable.

## Time accounting and next actions
- This continuation does not claim one hour of continuous work.
- Next: have an independent reviewer check the mixed-norm pressure argument and the exact profile equation; add a small analytic regression only if it verifies a nontrivial implication rather than restating Hölder.
- Obtain the exact external certificate and verifier inputs before further work on the unforced blow-up claim.
- Recheck signed Moana roster, resource samples, scratch identity, route attestation, and scheduler lease before any X24 dispatch.
