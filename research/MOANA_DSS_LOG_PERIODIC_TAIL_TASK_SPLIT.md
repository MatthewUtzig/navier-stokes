# Moana task split: log-periodic DSS tail research

**Date:** 2026-12-05  
**Status:** advisory task packet; not dispatched  
**Hub:** X48  
**Primary objective:** unforced 3D Navier–Stokes smooth-data blowup research

## Admission gate

This packet is ready for Moana scheduling, but it is not permission to
dispatch. The four X24 worker identities, authenticated admission
records, private-VPC routes, and per-worker resource leases must all be
verified by the Moana control plane first. Do not substitute direct SSH,
manual worker tokens, public routing, or another reviewer's lease.
If fewer than four workers are admitted, leave missing slots queued.

## Work allocation

| Slot | Workstream | Required deliverable |
|---|---|---|
| X24-01 | Characteristic tail | Independent proof of the \(F_\infty(\log r-s/2,\theta)\) limit, its \(O(r^{-3})\) remainder, and relative-DSS shift law |
| X24-02 | Solenoidal cutoff | Independent derivation of the angular divergence constraint, radial mean-zero result, spherical Poisson correction, and compact-support transport identity |
| X24-03 | Pressure compatibility | Derive the pressure source in log-spherical variables; audit the \((\ell,n)=(1,0)\) dipole resonance and canonical whole-space matching |
| X24-04 | Spectral verification | Build a validated vector-spherical-harmonic truncation for the linked poloidal/toroidal coefficients; compare exact algebra with high-precision residuals |

The X48 hub owns the theorem statement, assumptions ledger, cross-worker
reconciliation, resource governor, and final integration. Worker outputs
must remain independent until their proofs and tests are reviewed.

## Resource and synchronization policy

- One admitted worker per X24 slot; enforce the Moana lease's CPU,
  memory, runtime, and scratch limits. Do not launch duplicate jobs.
- Keep the X48 hub as coordinator, not a fifth uncontrolled compute
  worker. Run local algebraic checks at low priority and one CPU.
- Use only Moana's authenticated private-VPC synchronization path.
  Verify that every worker-to-hub transfer uses private addresses and
  stays within the approved VPC; do not introduce public AWS egress.
- Stage transient artifacts in the approved RAM-only scratch area.
  Every result carries a manifest with task ID, source commit, assumptions,
  test command, exit status, and SHA-256 hashes.
- A worker result is advisory until the X48 hub independently reproduces
  its proof obligations and tests. Merge only reviewed changes.

## Moana Kernel design direction

Treat the Moana Kernel as a domain-neutral user-space research runtime,
not an operating-system kernel. Keep a small stable control plane and
load versioned domain modules for fluid dynamics, PDEs, harmonic analysis,
geometry, algebra, and physics.

A task envelope should carry: project/domain, theorem target, assumptions,
input artifact hashes, resource budget, checkpoint policy, tests, and
expected output schema. A module should expose a versioned stable ABI,
with Python retained for symbolic discovery and orchestration and Zig
used for profiled numerical kernels. Zig/Python interop should be
introduced only after a workload is measured to be CPU-bound.

For Graviton ARM, compile and benchmark an AArch64 Zig module before
considering custom assembly. Runtime replacement must occur at a task
boundary with version checks and checkpointed state; prefer process-level
module isolation over unsafe in-process code swapping. Preserve
reproducibility and provenance across every module change.

## Immediate sequence

1. Verify four X24 identities and private-VPC paths in Moana admission.
2. Dispatch the four independent workstreams only after admission passes.
3. Collect signed/hash-manifested outputs on X48.
4. Reconcile the pressure resonance and tail hypotheses.
5. Promote only independently verified results into the main
   Navier–Stokes research branch.
