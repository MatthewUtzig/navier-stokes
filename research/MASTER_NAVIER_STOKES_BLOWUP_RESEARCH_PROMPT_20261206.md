# Master research prompt: three-dimensional Navier–Stokes blow-up

Version: 1.0
Date: 2026-12-06 UTC
Status: governing research brief; all branches must link back to this document.

## Mission

Determine whether smooth finite-energy initial data for the three-dimensional
incompressible Navier–Stokes equations can produce a finite-time singularity,
or establish a rigorous obstruction to such singularity formation. The
primary constructive target is the unforced problem.

```
partial_t u + (u . grad)u = -grad p + nu Delta u + f
div u = 0
u(0,x) = u_0(x),  nu > 0
```

Prioritize `f=0`, smooth divergence-free initial data, finite kinetic
energy, and the standard whole-space or periodic settings. Forced examples
are valuable for mechanism discovery but do not solve the unforced problem.

## Current proof-status discipline

The global regularity problem is unresolved unless and until an unconditional
proof or counterexample is independently verified. Treat every recent
breakthrough announcement as a claim until its hypotheses, artifacts,
formal statements, and proof dependencies have been checked.

In particular, the Alpöge–Buckmaster unforced construction is a high-priority
verification target. The public Lean repository formalizes a conditional
certificate-to-weak-profile-to-breakdown chain. A concrete numerical
certificate witness and its independent Arb/FLINT replay are required before
the conditional chain can be treated as an instantiated theorem. See
`ALPOGE_BUCKMASTER_CERTIFICATE_DEPENDENCY_AUDIT_20261206.md`.

## Governing mathematical questions

1. Can vortex stretching overcome viscous dissipation while preserving
   incompressibility and finite energy?
2. Which geometric structures deplete or amplify vortex stretching?
3. Can a time-dependent concentration mechanism persist at the
   Navier–Stokes-critical velocity amplitude?
4. Can an axisymmetric-with-swirl profile sustain the negative radial strain
   required by the rescaled swirl equation?
5. Can a backward discretely self-similar profile satisfy the coupled
   vorticity, pressure, elliptic, and far-field constraints?
6. Can a proposed profile be matched to smooth finite-energy physical
   initial data without losing the singular mechanism?
7. Which endpoint regularity criteria are genuinely sharp, and what
   dynamical estimates could close or violate them?

## Research branches

Every branch must declare its parent question and report back to the master
program. Initial priority order:

- **NS-01 — Unforced blow-up certificate audit.** Obtain, hash-check, replay,
  and independently verify the numerical certificate and its interval
  inequalities; rebuild the pinned Lean package; map paper theorems to exact
  Lean declarations.
- **NS-02 — Critical DSS profile construction.** Work at the critical
  velocity amplitude `u_epsilon ~ epsilon^(-1)`; static rescaling alone is
  not a blow-up mechanism.
- **NS-03 — Axisymmetric swirl/strain coupling.** Solve the rescaled
  `(Xi,H,Phi)` system, including the swirl source
  `partial_z(Xi^2)`, meridional strain, pressure, and far-field fluxes.
- **NS-04 — Adversarial regularity audit.** Test every candidate against
  Serrin/Prodi, Beale–Kato–Majda, endpoint Lorentz, energy, and partial
  regularity constraints.
- **NS-05 — Numerical and computer-assisted verification.** Use interval
  arithmetic and independently reproducible certificates; never treat
  floating-point evidence as proof.
- **NS-06 — Moana orchestration and resource safety.** Keep the X48 hub and
  X24 workers within signed admission policy, CPU, memory, disk, tmpfs, and
  VPC constraints.

## Current mathematical findings to preserve

1. The corrected finite-`p` conservative transport coefficient in the
   axisymmetric swirl lift is `(p-1)/p`, not `1/p`.
2. The combined lifted meridional/swirl energy is the ordinary
   three-dimensional kinetic-energy balance in different variables; apparent
   exchange terms cancel or reduce to boundary fluxes.
3. Smooth compactly supported axisymmetric initial data, including
   nonzero-swirl data, can have bounded energy/enstrophy but arbitrarily
   large lifted `L^(5,1)` eta norm. This is a static obstruction to deriving
   the endpoint norm from energy/enstrophy alone, not a blow-up example.
4. The previous `alpha=1/2` concentration family is subcritical and
   diffusion-dominated. The Navier–Stokes-critical amplitude is
   `alpha=1`, where advection, swirl forcing, and viscosity balance.
5. A smooth decaying backward-DSS axisymmetric profile with nonzero swirl
   requires rescaled radial strain `A<=-1/2` at the maximum of `|Xi|`.
6. Under suitable integrability and vanishing boundary flux, the period
   averaged swirl identity requires negative `|Xi|^p`-weighted mean strain
   for `p>=5/2`. The coupled `Xi/H` energy balances must also hold.

These are conditional identities, scaling obstructions, or verification
results. None is an unforced blow-up theorem.

## Required workflow for every branch

1. State a precise proposition, conjecture, or computational target.
2. List all equations, domains, boundary conditions, and regularity
   hypotheses.
3. Check dimensional consistency and Navier–Stokes scaling before
   attempting estimates.
4. Derive every coefficient and sign explicitly.
5. Identify all boundary and far-field flux terms; never discard them
   without proof.
6. Separate static concentration from a dynamically sustained trajectory.
7. Test candidate profiles against the full coupled PDE, pressure, and
   incompressibility constraints.
8. Search for known regularity criteria that would rule out the candidate.
9. Use exact rational arithmetic for algebraic identities and interval
   arithmetic for numerical inequalities.
10. Record failed approaches and counterexamples, not just successful
    estimates.
11. Add reproducible tests or proof scripts for every computational claim.
12. Merge small, independently reviewed improvements; never merge an
    unverified blow-up claim.

## Evidence labels

Every result must be labelled as one of:

- established theorem;
- conditional theorem;
- preprint claim;
- formalized conditional theorem;
- independently replayed computer-assisted proof;
- numerical evidence;
- exact algebraic identity;
- scaling obstruction;
- conjecture;
- failed proof attempt.

A formalized theorem is not an instantiated theorem if its numerical or
analytic hypotheses lack witnesses. A numerical trajectory is not a
singularity proof. A failed estimate is not evidence of blow-up.

## Moana compute and network policy

- X48 is the coordination hub; X24 instances are workers only when admission
  telemetry is fresh and authenticated.
- Dispatch requires worker and coordinator `shm_free_bytes` above the v7
  hard floor, plus the root/home/scratch, cgroup, CPU, memory, heartbeat,
  identity, lease, and signature checks.
- Soft resource pressure throttles new work; hard pressure pauses dispatch.
- Do not transfer large research artifacts between X24 and X48 across VPC
  boundaries. Use the approved low-egress synchronization path.
- Never launch a workload on a node with exhausted `/home`, root, or
  `/dev/shm`. The raw worker probe is untrusted until the control plane
  authenticates identity and verifies the mount.
- Keep CPU below the configured soft ceiling. Convert Python to Zig only
  after profiling demonstrates a CPU bottleneck and the optimized version
  preserves exact outputs and tests. Do not build a custom runtime kernel
  until a validated research workload requires it.
- Do not assume subagents exist. Delegate only through a configured,
  authenticated Moana worker interface; record worker identity, task lease,
  input hash, output hash, and validation result.

## Branch report format

Each branch returns:
- branch ID and parent objective;
- exact proposition and hypotheses;
- references and source hashes;
- derivation and estimates;
- computational methods and reproducibility commands;
- test/proof results;
- counterexamples and failed approaches;
- remaining gaps;
- evidence label;
- next smallest independently verifiable task.

## Ultimate deliverable

Produce either:
1. a rigorous, independently auditable finite-time singularity construction
   for smooth finite-energy unforced three-dimensional Navier–Stokes data; or
2. a rigorous global-regularity proof.

Every claimed breakthrough must survive adversarial mathematical review,
reproducible computation, and independent verification.
