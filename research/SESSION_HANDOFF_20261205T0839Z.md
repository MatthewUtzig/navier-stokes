# Navier–Stokes research session handoff — 2026-12-05 08:39 UTC

## Mathematical work

1. **Periodic profile gradient nonvanishing audit**
   - Commit: `8bdcbe4` (clean-base replay: `8f1594d`).
   - PR: https://github.com/MatthewUtzig/navier-stokes/pull/96
   - Corrects the abstract logical inference that periodicity plus nontriviality implies a positive minimum.
   - Distinguishes full-rate blow-up (requires a proved positive infimum) from limsup blow-up along recurrent phases (positive period-average suffices).
   - Exact-rational checker passed.

2. **Zero-slice rigidity for recurrent profiles**
   - Commit: `1b4ab33`.
   - PR: https://github.com/MatthewUtzig/navier-stokes/pull/89
   - For the unforced similarity-profile equation, the L2 energy identity gives E'(s) <= E(s)/2. A zero L2 slice therefore forces the profile to remain zero forward by Gronwall.
   - Discrete self-similarity, including orthogonal isometries, then propagates zero to all similarity phases.
   - With spatial decay and continuity in L2, any nonzero recurrent profile has a strictly positive minimum gradient norm.
   - Exact-rational coefficient/recurrence checker passed.
   - Analytic hypotheses remain explicit: smoothness, pressure pairing, and drift boundary-term justification. This does not construct a profile or validate its numerical certificate.

## GitHub state
- PR #96 contains only the periodic-nonvanishing audit and its checker.
- PR #89 contains only the zero-slice rigidity lemma and its checker.
- Both are open; GitHub reported no status checks or reviews at last readback. Do not merge until mergeability is known and review requirements are satisfied.
- An earlier PR #83 was closed after concurrent commits appeared on its shared head branch; PR #96 is the isolated single-commit replacement.
- No changes were pushed to the upstream Buckmaster repository; pushes were to the user's fork.

## Fleet and Moana/Kukulu state
- X48 hub: ip-10-75-48-125, ARM64, 64 CPUs, checkout /home/ubuntu/navier-stokes.
- Three X24 ARM64 workers are reachable: ip-10-74-16-152, ip-10-74-16-123, ip-10-74-16-24.
- The fourth designated X24 spare was not online/positively identified.
- Inspected X24 worker configuration: only a coordinator CA certificate was present on ip-10-74-16-152; worker config absent on the other inspected workers.
- Moana worker services read inactive. No authenticated worker roster, signed admission, fenced lease, or VPC-only transfer evidence was established.
- No jobs were dispatched, no cross-host copy was attempted, and no credentials were fabricated.
- No subagent-spawn action is exposed in the available tool catalogue. Do not emulate subagents with unleased background processes.
- Kukulu is present on the hub but the discovered README describes a decompilation/tracking toolchain, not a verified compiler coordinator for these NS jobs. No compilation was required for the exact-rational Python checks, so no Kukulu compile was dispatched.
- Zig/assembly optimization was not warranted: the exact-rational checks were small and no measured research kernel was CPU-saturated.

## Continuation
1. Recheck PR #96 and #89 after GitHub calculates mergeability and any checks.
2. Obtain canonical signed X24 identities and restore authenticated Moana worker configuration/service health before dispatch.
3. Verify private VPC route and queue lease before synchronizing artifacts or running distributed jobs.
4. Continue with the candidate profile's pressure/decay hypotheses and validate that the energy integration-by-parts assumptions used in zero-slice rigidity actually hold.
5. Keep the primary target the original unforced 3D incompressible Navier–Stokes equation.

## Time accounting
This interaction has not completed the requested one-hour continuous work interval. No hour-completion claim is made.
