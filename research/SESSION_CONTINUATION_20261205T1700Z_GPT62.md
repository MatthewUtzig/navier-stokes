# Navier–Stokes research continuation — 2026-12-05 17:00 UTC

## Scope
Continued from the master research prompt using RDC, with the unforced 3D incompressible problem as the primary target. No Work-mode handoff.

## Fleet and control-plane
- Reachable: X48-labelled host ip-10-75-48-125 and three X24 candidates ip-10-74-16-24, .123, .152. The fourth X24 spare is not confirmed online.
- X24 .24 is the selected bounded local verification host: load ~9 on 96 CPUs and /home 73% used (267 GiB free) at 17:00 UTC.
- X48 /home is 100% full (0 bytes free), load ~82 on 64 CPUs; Moana and Kukulu services inactive. Do not schedule builds, large fetches or Git maintenance there.
- X24 .152 /home reports 100% used with only 8.2 GiB free; no work dispatched there.
- The authenticated X24 coordinator board, signed Moana roster/leases, worker enrollment and Kukulu adapter were not verified. No official task claim, board update, worker dispatch, subagent execution, inter-host transfer or Kukulu build was made.
- The previous live readiness audit identifies the current Kukulu/Moana worker setup as not admitted. No direct SSH/rsync or bypass of admission was used.
- No CPU-bound research process was measured at 100%; no Python-to-Zig conversion is justified. Moana Kernel remains a proposed user-space task runtime, not an OS-kernel replacement or executable-memory swapping mechanism.

## Mathematical improvement
Added `research/DSS_RATE_FREE_CESARO_PROFILE_OBSERVABLE.md` and exact-rational checker `research/check_dss_rate_free_cesaro_profile_observable.py`.

The new lemma corrects/strengthens the prior exponential-defect result:
- For bounded profiles W and W_per with ||W-W_per||_X -> 0, a >= 1, and a P-periodic reference observable g=||W_per||_X^a with positive period mass M, the perturbed observable satisfies
  `integral_[s0,s0+NP] ||W||_X^a ds = N M + o(N)`.
- Therefore a positive critical-observable mean persists and the accumulated critical norm diverges, without requiring an integrable convergence rate.
- An L1 observable defect remains necessary for the stronger `NM+O(1)` remainder, not for positive linear-average divergence.
- For Navier–Stokes this is conditional on the candidate profile convergence in the critical spatial norm and a uniform norm bound. It does not establish those PDE hypotheses or construct a blow-up profile.

## Verification
- Exact-rational power-observable Lipschitz grid: PASS.
- Positive periodic mass plus non-summable vanishing defect examples: PASS.
- `git diff --check`: PASS.
- This is a theorem-level transfer refinement with scalar regression examples; it is not numerical evidence for a Navier–Stokes singularity.

## Git
- Created isolated worktree /home/ubuntu/worktrees/ns-dss-cesaro-profile-defect-20261205 from base 3a66bcb.
- Branch: research/dss-cesaro-profile-defect-20261205.
- Only the new note and checker are present as untracked files at this checkpoint. No shared checkout or peer worktree was changed.
- No commit/push/PR was made because the canonical X24 coordinator board and authenticated claim receipt remain unverified. Do not describe this branch as officially claimed or merged.

## Next decisive work
1. Independently audit whether the candidate DSS profile route can prove convergence in the exact critical spatial norm (not merely weak convergence or local convergence).
2. Identify the weakest topology that preserves the positive periodic observable mass; test whether uniform L^m boundedness can be weakened using uniform integrability.
3. Reconcile this transfer lemma with the current profile-to-physical stability and pressure estimates, preserving all conditional hypotheses.
4. Restore authenticated Moana/Kukulu worker admission and recover X48 disk/I/O headroom before any distributed computation.

## Time accounting
This is a partial continuation, not a completed one-hour work interval. No one-hour duration is claimed.


## GitHub publication update
- Pushed branch `research/dss-cesaro-profile-defect-20261205` to origin successfully.
- Created draft PR #432: https://github.com/MatthewUtzig/navier-stokes/pull/432.
- PR is OPEN and DRAFT. GitHub reports mergeable=CONFLICTING against main because this branch descends from a research branch that is 147 commits behind origin/main (7 commits ahead).
- No status checks or review decision are reported. Attempt to retarget to the direct parent research branch was blocked by GitHub API rate limiting (HTTP 403); the PR base remains main.
- Do not merge or rebase automatically. Reconcile the intended base with the X24 coordinator and the parent branch owner, then recheck conflicts and required reviews.
