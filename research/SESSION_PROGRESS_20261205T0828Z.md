# Research progress — 2026-12-05 08:28 UTC

## Active checkout and branch
- Host: ip-10-74-16-152 (ARM64, 96 vCPUs reported).
- Repository: /home/ubuntu/work/navier-stokes
- Branch: research/subleading-critical-tail-asymptotics-20261205
- Remote: https://github.com/MatthewUtzig/navier-stokes.git
- Current pushed HEAD: 5f03cd62d3b72a5e27d935784018a10037c49896

## Mathematical improvements pushed in this session
1. b2fe4cc — research: prove symmetry cancellation criterion for angular cross moment
   - Added a finite-group character lemma: if A and B transform in representations differing by a nontrivial one-dimensional sign character, then the angular scalar cross moment integral_{S^2} A·B vanishes.
   - Clarified that ordinary equivariance with the same character does not imply cancellation; the actual profile coefficient transformation laws must be proved.
   - Added an exact-rational half-turn regression checker.

2. 5f03cd6 — research: isolate temporal character cancellation of averaged tail
   - Added the exact half-period anti-symmetry criterion a(s+T/2)=-a(s) => period average of a is zero.
   - Distinguished pointwise-in-time cancellation from period-averaged cancellation; the latter only removes the averaged logarithmic coefficient and leaves oscillatory terms and all other fluxes to control.
   - Added an exact-rational finite-sample regression checker.

## Validation
Passed:
- research/check_angular_cross_moment_symmetry.py
- research/check_temporal_character_cancellation.py
- research/check_subleading_critical_tail.py
- research/check_log_periodic_far_field.py
- git diff --check

Both commits were pushed to the fork branch and verified with git ls-remote. Working tree clean after second push.

## Scientific scope
These are conditional symmetry/cancellation lemmas for coefficients in a hypothesized far-field expansion. They do not derive the expansion from the Alpöge–Buckmaster profile equation, establish the relevant symmetry for the actual profile, verify the missing numerical certificate, construct a profile, or prove blow-up. Next decisive task is to derive the A and B transformation laws from the exact profile definitions and determine whether the scalar cross term is in a nontrivial representation.

## Fleet / Moana / Kukulu
- x48 checkout is on ip-10-75-48-125; it has unrelated modified research files. They were not changed.
- Three x24 hosts reachable: ip-10-74-16-152, ip-10-74-16-123, ip-10-74-16-24. The fourth spare is offline.
- x24-152 has only coordinator-ca.crt under ~/.config/kukulu-fleet; worker.json absent. Moana tracker path /mnt/voltmp/moana-tracker-20261117/moana/run.py absent.
- x24-123 and x24-24 lack ~/.config/kukulu-fleet. No authenticated Moana/Kukulu worker admission or private-VPC path evidence.
- x48 has active research changes and load average around 37 on 64 vCPUs at inspection; Moana protocol documents a two-job cap and four active leases in the latest advisory. Do not dispatch more work outside admission.
- No subagent-spawn action is exposed in the current tool catalogue. No delegated compute or compiler jobs were launched. No direct host-to-host copies or uncoordinated builds were attempted.
- No Python job approached 100% CPU, so no Zig port was justified.

## Time accounting
The requested one-hour continuous window has not been completed in this interaction. Do not report it as complete.

## Next steps
1. Obtain canonical Moana coordinator/worker configuration, signed health/roster and scheduler admission; then verify VPC-only transfer evidence before dispatch.
2. Derive actual profile symmetry laws for leading and first subleading angular coefficients, including any discrete time shift.
3. Audit pressure and far-field expansion hypotheses; test if the candidate's profile equations force a nonzero or vanishing angular cross moment.
4. Keep all conclusions conditional until the profile, certificate, and perturbative argument are independently checked.
