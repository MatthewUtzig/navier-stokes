# Navier–Stokes continuation handoff — 2026-12-05 11:20 UTC

## Active research branch

- Checkout: `/home/ubuntu/navier-stokes-active` on `ip-10-74-16-24`.
- Remote: `MatthewUtzig/navier-stokes`.
- Branch: `research/dss-l3-time-averaged-tracking-20261205`.
- HEAD: `c12fc0e`.
- Pull request: #281, https://github.com/MatthewUtzig/navier-stokes/pull/281.
- PR is OPEN; GitHub currently reports mergeable UNKNOWN, no review decision, and no status checks. Do not claim it is merged into main. No force push was used.
- Working tree was clean after the latest push.

## Mathematical improvements in this continuation

1. `c20be3a` adds `DSS_L3_QUANTITATIVE_PHASE_WINDOW_LIPSCHITZ_BOUND.md` and `check_dss_l3_phase_window_lipschitz_bound.py`. A local L3 similarity-time Lipschitz bound makes the profile high-norm phase interval explicit:
   `delta = min(P/4, M/(4 L_R))`, with the zero-L case interpreted as P/4. It gives a concrete cubic tracking-error budget through Chebyshev.
2. `c12fc0e` adds `DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md`. It derives a sufficient local derivative envelope from the unforced similarity-profile PDE:
   `L_R <= nu A2 + Ainf A1 + (R/2) A1 + A0/2 + Aq`.
   The five local period-uniform norms and strong-solution assumptions are explicit.

Both are conditional transfer/regularity lemmas. Neither constructs the profile, proves physical-solution tracking, verifies the Alpöge–Buckmaster certificate, or establishes blow-up.

## Validation run

- `research/check_dss_l3_phase_window_lipschitz_bound.py`: PASS, five exact-rational cases.
- `research/check_dss_l3_transfer_sliding_window_measure.py`: PASS.
- `research/check_dss_l3_transfer_time_averaged_error.py`: PASS.
- `PYTHONPATH=research python3 -m unittest test_moana_admission test_moana_contracts`: PASS, 36 tests.
- `infra/moana-kernel/preflight.py --manifest infra/moana-kernel/workers.template.json`: BLOCKED as expected; no dispatch.
- `git diff --check`: PASS.
- One initial unittest invocation omitted `PYTHONPATH=research` and failed imports; rerunning with the repository's expected module path passed.

## Moana / fleet observations

Remote Desktop Commander shows three reachable ARM64 candidate endpoints:
- `ip-10-74-16-24`: no Kūkülü/Moana worker config or wrapper; CPU PSI some avg10 0%, I/O PSI some avg10 12.20% at sample; persistent scratch /srv/x24-3 has 661 GiB free, but I/O PSI exceeds the 10% gate.
- `ip-10-74-16-123`: no worker config or wrapper; CPU/I/O PSI low at sample, but no persistent scratch mount was found; /tmp has only 24 GiB free.
- `ip-10-74-16-152`: no worker config or wrapper; /voltmp has only 2.4 GiB free, below 32 GiB minimum.
- `lanai2` is x86_64, not a verified x24 ARM64 worker.
- `gary-i8g48` is the recorded X48 coordinator identity, but its expected Ubuntu checkout was not accessible through this device registration during this session. `ip-10-75-48-125` is a separate 64-vCPU endpoint and is not established as the canonical coordinator.

No candidate passed authenticated identity, worker configuration, heartbeat, VPC route/transfer-cost, scratch, and resource admission. No worker job was dispatched, no cross-host artifact transfer was performed, and no process was killed. Existing Moana admission code remains fail-closed. Do not bypass it or synthesize credentials.

## Next research steps

1. Derive usable estimates for the five profile envelopes (A_0,A_1,A_2,A_\infty,A_q) from a rigorously specified profile class and certificate data.
2. Obtain the actual numerical certificate, manifest, serialization/hash rules, and independent Arb/FLINT verifier; current public repository states the certificate is absent.
3. Prove or disprove the moving-window tracking hypothesis for an actual solution, with the M-dependent radius and phase-window budget.
4. Continue the proof-to-Lean correspondence audit and compare every formal predicate with the paper and certificate schema.
5. Resolve the PR review/CI state before merging to main.
6. Restore authorized canonical x24 identities and Moana/Kūkülü enrollment before any distributed computation.

## Execution duration

This handoff records the work actually performed in this continuation. It does **not** claim that a full one-hour work block has elapsed. No unattended heavy process was left running.
