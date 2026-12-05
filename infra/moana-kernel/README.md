# Moana Kernal: four-x24 worker admission and runtime design

This directory contains a conservative admission-gate prototype for coordinating four 24-vCPU x24 workers from an x48 coordinator. It is deliberately separate from the installed Moana/Kukulu release until its live worker schema and enrollment process are confirmed.

## Current operational finding

The x48-side Moana/Kukulu fleet health check previously failed because the expected worker configuration was missing. The four x24 candidates therefore must not be treated as registered or schedulable. The template below contains placeholders only; it does not invent worker IDs, private addresses, VPC IDs, credentials, or heartbeat data.

Run the preflight with:

    python3 preflight.py --manifest workers.template.json

The template is expected to report BLOCKED. That is the safe result until all four workers have authenticated identities, private network paths, fresh heartbeats, and resource samples. This tool never submits or dispatches jobs.

## Admission policy

The initial policy mirrors the observed four-host candidate policy:

- Require all four x24 workers to be registered and ready before enabling the fleet.
- Allow at most two active workers concurrently, not four, until resource telemetry justifies raising the limit.
- Limit each worker task to two CPU slots, one I/O slot, and 8 GiB RAM.
- Keep x48 coordinator work to one job and one CPU slot; use it for scheduling, provenance, tests, and Git integration rather than heavy numerical work.
- Refuse public-network egress. Accept either same-VPC private addressing or an explicitly verified private VPC-peering / transit-gateway route.
- Require unique worker IDs, private IPs, fresh heartbeats, and secret references. Never put tokens or private keys in the manifest or repository.
- Gate dispatch on CPU and I/O PSI plus available memory on both coordinator and workers.

The PSI thresholds in workers.template.json are conservative starting values and must be reconciled with the installed Moana policy before live dispatch. The preflight is an additional guard, not a replacement for the fleet scheduler.

## Proposed role split

These are suggested research roles, not active assignments:

1. x24-1: profile PDE, spherical harmonics, and pressure operators.
2. x24-2: interval arithmetic and certificate reproduction.
3. x24-3: log-periodic tail and numerical exploration.
4. x24-4: independent proof audit and regularity-obstruction search.

Moana should schedule at most two roles concurrently, with small, content-addressed artifacts exchanged over the private VPC path. The x48 host remains the control plane and integration point.

## Moana Kernal architecture

Treat the Moana Kernal as a research orchestration kernel, not a custom Linux kernel module. Its core services should be:

- **Task registry:** typed task manifests with domain, objective, dependencies, input hashes, runtime, resource request, and proof-status label.
- **Admission controller:** worker identity, VPC path, CPU/I/O PSI, memory, heartbeat, and concurrency checks before a lease is issued.
- **Worker lease manager:** short-lived signed leases, cancellation, bounded runtime, and heartbeat expiry.
- **Artifact store:** content-addressed inputs/outputs, SHA-256 hashes, immutable run manifests, and private-network transfer.
- **Plugin registry:** versioned solver modules for Navier–Stokes, mathematics, physics, and future domains.
- **Provenance ledger:** source commit, toolchain, parameters, random seeds, numerical precision, certificate hashes, and reviewer status.
- **Review gate:** separate computational evidence from mathematical proof; only independently checked claims can be promoted.

## Python, Zig, and Graviton policy

1. Explore and validate algorithms in Python first.
2. Profile the actual workload. Port only a demonstrated CPU-hot loop to Zig; do not rewrite exploratory mathematics prematurely.
3. Use Zig's C ABI for Python interop, with pinned Zig/Python versions and differential tests comparing outputs.
4. Cross-compile for the actual ARM64 Graviton target and run the same regression corpus on an x24 before deployment.
5. Add custom assembly only after a benchmark demonstrates a material bottleneck and a reference implementation remains available.
6. Swap versioned plugins at task boundaries. Do not hot-patch kernel memory or replace a running process's code.

This allows the same orchestration kernel to host later math/physics domains without coupling those domains to the operating-system kernel.

## Deployment sequence

1. Obtain the exact installed Moana/Kukulu worker schema and supported enrollment command.
2. Register all four x24 identities and populate a local-only manifest with private addresses and secret references.
3. Verify same-VPC or private-peering routes in both directions; verify public egress is disabled for worker traffic.
4. Run this preflight and the installed fleet health check.
5. Start with two low-cost smoke-test jobs, one CPU slot each; verify heartbeat, artifact hashes, cancellation, and no public egress.
6. Raise to the configured two-CPU-slot task only after telemetry is clean.
7. Only then assign the certificate, pressure, log-periodic-tail, and independent-review research slices.

Until steps 1–4 pass, no x24 compute is dispatched. This avoids bypassing Moana's scheduler or guessing at worker credentials and network topology.


## Fail-closed telemetry validation

The preflight rejects non-finite JSON numeric values (`NaN`, positive or negative infinity), integers too large to convert to finite telemetry values, and negative CPU/I/O pressure samples. This matters because Python's JSON decoder accepts non-standard `NaN`/`Infinity` tokens and ordinary threshold comparisons with `NaN` are always false. The network-path allowlist must also contain exactly the three supported private path kinds; unknown or public path kinds are rejected. Regression coverage lives in `test_preflight.py`.
