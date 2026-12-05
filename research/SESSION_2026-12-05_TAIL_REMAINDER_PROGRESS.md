# Research session log — 2026-12-05

## Mathematical progress

Two focused tail-asymptotic improvements were added to the research/subleading-critical-tail-asymptotics-20261205 branch:

1. RENORMALIZED_REMAINDER_L1_CRITERION.md gives a direct sufficient condition: the angularly integrated remainder density
   G(r)=r^2 integral_S2 (|W|^2-r^-2|A|^2-2r^-3 A·B) dtheta
   must belong to L1 on the far field. This implies convergence of the renormalized cutoff contribution, rather than assuming boundedness from a bare little-o expansion.
2. DIVERGENCE_FREE_LOGLOG_TAIL_OBSTRUCTION.md constructs a smooth globally divergence-free kinematic field using the tangential rotational field A(theta)=e cross theta. A remainder r^-2/log(r) A is little-o of r^-2 but produces a positive log(log R) renormalized energy term. This is not a Navier–Stokes profile and makes no blow-up claim.

## Commits pushed

- 75d83d4 — exact L1 criterion for renormalized tail energy.
- d043481 — divergence-free realization of the log-log tail obstruction.

Both commits were pushed to origin on the research branch. The branch subsequently advanced with additional work by concurrent research sessions; latest observed remote-tracking HEAD was 68fa901. No unrelated pre-existing changes were included in these commits.

## Validation

- python3 research/check_borderline_loglog_remainder.py — passed; residual grows as 2 log(log(R)/log(r0)).
- python3 -m unittest -v research/test_cutoff_profile_energy_identity.py — 4 tests passed.
- python3 research/check_critical_tail_energy_cancellation.py — exact rational quintic-cutoff cancellation passed.
- git diff --check — passed before both commits.

## Distributed execution and resource guard

The X48 Moana readiness snapshot found zero authenticated/eligible X24 workers. The connected IP-addressed ARM64 hosts could not be mapped to signed logical worker identities; worker configuration and active Moana/Kūkülü runtime paths were absent from the inspected hosts. The x48 host also showed sustained I/O PSI above 50%, active Git pack/fetch operations, and a separate research Python process using about one CPU core.

Accordingly, no Moana job was dispatched, no worker identity was inferred, no build was launched outside the scheduler, and no peer process was terminated. This is an admission hold, not a completed distributed run. The active shared Moana release, signed roster, authenticated health/worker readback, and fresh fenced claim are prerequisites before multi-host compute.

## Remaining proof obligations

- Derive the L1 remainder condition from the candidate profile equation and its exact hypotheses.
- Check pressure flux, convection, and diffusion contributions under the same profile assumptions.
- Determine whether the candidate's actual far-field bounds exclude the divergence-free log-log obstruction.
- Obtain authenticated Moana worker enrollment and a fresh nonempty eligible-worker set before distributing compute.