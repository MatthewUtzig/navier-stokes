# Navier–Stokes research session report — 2026-12-06

Session window: approximately 12:48–13:43 UTC
Research host: X24 worker `cd32ab68-cc3e-46e0-be05-44547a6bd80d`
GitHub target: `MatthewUtzig/navier-stokes:main`

## Outcome

Thirteen pull requests were merged into the GitHub fork's `main` branch.
This session did not establish a Navier–Stokes blow-up theorem. It produced
reproducible mathematical constraints, scaling obstructions, proof-audit
tools, and Moana resource-safety improvements.

All merges below target `MatthewUtzig/navier-stokes`; they are not claims of
merge into the separate `AvenueCo` upstream repository.

## Merged work

| PR | Result |
|---|---|
| [#1031](https://github.com/MatthewUtzig/navier-stokes/pull/1031) | Local Moana resource governor requires fresh shared-memory capacity; 8 GiB throttle and 2 GiB pause floors |
| [#1032](https://github.com/MatthewUtzig/navier-stokes/pull/1032) | Exact-rational finite-p swirl transport coefficient audit |
| [#1034](https://github.com/MatthewUtzig/navier-stokes/pull/1034) | Exact five-dimensional lifted energy and radial-flux identities |
| [#1036](https://github.com/MatthewUtzig/navier-stokes/pull/1036) | Smooth compact axisymmetric data realizing large eta L^(5,1) with bounded energy/enstrophy |
| [#1037](https://github.com/MatthewUtzig/navier-stokes/pull/1037) | Moana admission v7 requires exact shm_free_bytes for worker and coordinator |
| [#1040](https://github.com/MatthewUtzig/navier-stokes/pull/1040) | Worker probe records /dev/shm available bytes and mount observation; fleet schema v2 |
| [#1043](https://github.com/MatthewUtzig/navier-stokes/pull/1043) | Alpöge–Buckmaster conditional certificate dependency audit and SHA-256 gate |
| [#1048](https://github.com/MatthewUtzig/navier-stokes/pull/1048) | Extend eta concentration obstruction to smooth compact nonzero-swirl data |
| [#1050](https://github.com/MatthewUtzig/navier-stokes/pull/1050) | Classify subcritical alpha=1/2 versus critical alpha=1 concentration scaling |
| [#1051](https://github.com/MatthewUtzig/navier-stokes/pull/1051) | Necessary A<=-1/2 radial-compression threshold at a DSS swirl maximum |
| [#1053](https://github.com/MatthewUtzig/navier-stokes/pull/1053) | Period-averaged Lp strain identity for DSS swirl profiles |
| [#1054](https://github.com/MatthewUtzig/navier-stokes/pull/1054) | Coupled DSS swirl/vorticity period-averaged energy balances |
| [#1055](https://github.com/MatthewUtzig/navier-stokes/pull/1055) | Durable master research prompt and branch governance |

## Mathematical findings

1. The conservative transport coefficient in the lifted finite-p swirl
   identity is `(p-1)/p`; the prior `1/p` coefficient is incorrect.
2. The apparent five-dimensional meridional/swirl energy exchange reduces
   to exact cancellations and radial boundary fluxes; the combined balance
   is the ordinary three-dimensional kinetic-energy law.
3. Even smooth compactly supported axisymmetric data with nonzero swirl can
   have kinetic energy tending to zero, bounded enstrophy, and
   `||eta||_(L^(5,1))` diverging as `epsilon^(-3/2)`. Static energy and
   enstrophy cannot supply the endpoint Lorentz norm.
4. The `alpha=1/2` family is subcritical: its velocity `L^3) norm tends
   to zero and viscosity dominates advection/swirl forcing on the
   parabolic scale. The critical amplitude is `alpha=1`, where nonlinear
   and viscous terms balance. Static rescaling at `alpha=1` still does not
   construct blow-up.
5. A smooth decaying backward-DSS axisymmetric swirl profile requires
   rescaled radial strain `A<=-1/2` at a nonzero swirl maximum.
6. Under periodicity, integrability, and vanishing cutoff-flux assumptions,
   the swirl-weighted mean strain is negative for every `p>=5/2`.
7. The coupled rescaled swirl/vorticity energy balances give an additional
   necessary period identity. None of these conditional constraints proves
   existence of a DSS profile.

## Unforced certificate status

The public Alpöge–Buckmaster Lean repository formalizes a conditional
certificate-to-weak-profile-to-breakdown chain. The inspected public snapshot
does not contain the concrete numerical certificate or the Arb/FLINT replay
artifact. The published certificate SHA-256 is recorded in the merged audit
note. Until the artifact is obtained, hash-checked, independently replayed,
and the pinned Lean package rebuilt, the unforced construction remains an
uninstantiated certificate claim for this research program.

## Validation

- 17 local resource-governor tests passed.
- 68 Moana admission tests passed after the v7 shared-memory gate.
- 19 VPC handoff tests passed.
- 7 raw worker-probe tests passed, including missing/invalid statvfs cases.
- 3 certificate-hash verifier tests passed.
- Exact-rational swirl coefficient, lifted energy, concentration, and
  critical-scaling checkers passed.
- Python compilation, JSON parsing, and `git diff --check` passed for the
  corresponding changes.

## Compute and delegation constraints

Only the first X24 worker was used for code and tests. At the fleet audit:
- X48 had exhausted root/home/tmpfs capacity and a high load average.
- Two other X24 workers had exhausted root/home capacity; one also had
  exhausted `/dev/shm`.
- The working X24 had a full `/home` and active CPU load, but had a separate
  `/tmp` volume for small, bounded scratch work.
- The large temporary clone created for this session was removed after its
  PR was merged; only the small sparse-checkout workspace remains.
- No cross-VPC X24-to-X48 artifact transfer was performed.
- No authenticated subagent-dispatch tool was available in this session.
  Moana dispatch was not enabled because worker identity/telemetry trust and
  resource admission were not established.
- Zig, Lean, and Lake executables were not available on the working host.
  No Python-to-Zig conversion or Lean rebuild was attempted; no heavy compute
  was launched.

## Next priority

1. Obtain and replay the unforced numerical certificate.
2. Build a critical-amplitude axisymmetric DSS candidate satisfying the
   swirl compression threshold, the period-averaged Lp strain identity,
   and the coupled `Xi/H/Phi` equations.
3. Audit far-field fluxes and matching to smooth finite-energy initial data.
4. Revisit multi-node Moana dispatch only after the X48/X24 disk, tmpfs,
   CPU, and signed telemetry gates are healthy.
