# Navier–Stokes research session handoff — 2026-12-05 16:00 UTC

## Objective
Continue the master research program for finite-time blow-up in unforced 3D incompressible Navier–Stokes. Preserve the distinction between a conditional DSS-profile result and a constructed admissible solution.

## Current mathematical work
Two new conditional results were added and published on GitHub.

1. Commit `8f80c06`, branch `research/dss-physical-mixed-norm-criticality-20261205-gpt62`:
   - Extends exact periodic critical-observable accumulation to an observable differing from a nonzero periodic reference by an L1 similarity-time defect.
   - Main estimate: |integral_{s0}^{s0+NP} f - NM| <= ||r||_1.
   - Regression: `research/check_dss_asymptotic_periodic_critical_accumulation.py`.
   - GitHub branch pushed; PR creation URL was returned by GitHub.

2. Commit `13c43f1`, branch `research/dss-exponential-profile-defect-20261205`:
   - Shows uniform boundedness plus exponential convergence in the relevant profile norm implies an integrable defect for the powered norm observable.
   - Error bound: a K^(a-1) C exp(-delta s0)/delta.
   - Regression: `research/check_dss_exponential_profile_defect.py`.
   - GitHub branch pushed; PR creation URL was returned by GitHub.

Both new checkers passed. Existing `check_dss_physical_mixed_norm_criticality.py` also passed (771 exact-rational critical-line cases across dimensions 2..8 and derivative orders 0..3). `git diff --check` passed before commits.

These are measure/scaling lemmas. They do not establish that Navier–Stokes supplies the required exponential profile convergence, construct a DSS profile, or prove blow-up.

## Fleet state and safety boundary
- X48 coordinator `gary-i8g48` is online, but its process inventory is very large and remote inspection calls were slow. Prior Moana audit on X48 reported high load, I/O pressure, 56 D-state processes, scratch at 93% use, and missing Kūkülü worker identity. Keep X48 coordination-only; no heavy jobs.
- Four x24 logical roles remain x24-01, x24-02, x24-i8g, lanai2. Physical IP aliases are not sufficient to assign these roles.
- Reachable candidates ip-10-74-16-24, ip-10-74-16-123, ip-10-74-16-152, ip-10-75-48-125 are not verified enrolled workers. Existing admission notes report missing signed worker.json, identity/heartbeat, verified private path/transfer cost, and persistent scratch on most candidates. ip-10-74-16-152 and ip-10-75-48-125 have previously failed resource/scratch gates. lanai2 is x86_64 and was observed with an unrelated migration transfer active.
- No Kūkülü worker was enrolled. No task was dispatched. No inter-host artifact transfer was performed. No subagent-spawn endpoint is exposed in the connected tool surface. Do not claim delegation.
- X24 host ip-10-74-16-24 is a usable local low-footprint research checkout for this session: 96 ARM64 CPUs, load around 5.5 on 96 CPUs, CPU PSI 0.00%, I/O PSI around 0.01%, /srv/x24-3 337 GiB free. It is not authenticated for Moana dispatch.

## Repository state
- Active local checkout: /home/ubuntu/navier-stokes-active.
- Git remote: https://github.com/MatthewUtzig/navier-stokes.git.
- Two research branches above were pushed. They were not merged into default branch; review boundary retained.
- Pre-existing untracked artifacts `0`, `G_inf=0`, and `research/SESSION_CONTINUATION_20261205T1114Z_GPT62.md` were not staged or modified. Do not delete or clean them without owner review.
- The checkout contains many peer worktrees. Do not reset, clean, or modify peer worktrees.

## Moana Kernel
Existing documentation describes a fail-closed, user-space, versioned scientific runtime, not a Linux kernel or live self-modifying code. Python remains the reference backend; Zig/ARM64 optimization is only justified after profiling a CPU-bound hot loop and parity testing. No such 100%-CPU research bottleneck was observed on the active local host, so no Zig conversion or custom assembly was warranted.
- Dispatch stays disabled until signed enrollment, exact four-worker roster, private route and transfer-cost verification, resource telemetry, persistent scratch, ABI/digest verification, and operator approval all pass.
- Do not use direct SSH or generic legacy wrappers as a substitute for authenticated Moana/Kūkülü dispatch.

## Next research steps
1. Prove or disprove that the actual candidate DSS stability construction yields exponential convergence in the exact derivative norm needed for a critical physical mixed norm.
2. Compare the new sufficient exponential-decay condition against the stability hypotheses in the profile-to-physical-gradient transfer notes.
3. Independently audit the unforced Alpöge–Buckmaster certificate gap and weak-profile-to-smooth-profile route. The paper README records that the numerical certificate and 128-bit Arb/FLINT verifier are absent from this checkout; do not represent the proof as independently verified.
4. Reconcile the two research PR branches with the active integration branch after independent mathematical review.
5. Revisit fleet admission only from fresh authenticated control-plane evidence.

## Time accounting
This session has made progress, but the requested one-hour work interval has not been verified as complete. Do not claim that one hour elapsed.
