# Moana Kernel: fail-closed four-X24 admission and research runtime design

This directory contains an admission-only prototype. It is separate from the installed Moana/Kukulu runtime and cannot register workers, claim leases, transfer artifacts, or dispatch jobs.

## Current fleet finding (December 6, 2026)

The latest read-only inventory does **not** establish four eligible X24 workers:

- Two observed candidates expose 96 logical CPUs; exact EC2 instance types are not authenticated.
- Two other connected machines expose 64 logical CPUs and are auxiliary, not X24 workers.
- The X48 coordinator and the two 96-CPU candidates were observed in different private network ranges; VPC IDs and route tables are not verified.
- No AWS route-table evidence establishes a same-VPC local route between the coordinator and those candidates.
- Coordinator and worker identities are not authenticated to the current Moana fleet; dispatch and worker-claim authorization are disabled.

No private IPs, VPC IDs, instance IDs, credentials, or secret values belong in this public template. The template is intentionally unconfigured and must report BLOCKED. Do not relabel a 16xlarge auxiliary instance as an X24 worker merely because it has more than 24 logical CPUs.

### Sanitized endpoint refresh (December 6, 2026)

A fresh endpoint probe found two 96-logical-CPU candidates and two 64-logical-CPU auxiliaries. The 96-CPU candidates showed materially different home-filesystem headroom (one at 100% use, one at 89% use); one 64-CPU auxiliary was also at 100% use. These are host-level observations only: logical CPU count does not authenticate the EC2 instance type, and home-filesystem capacity is not a substitute for the policy's dedicated scratch-mount measurement.

The X48 candidate was online, but its local host metrics were not recoverable in this probe. The prior topology audit still does not establish a coordinator-to-worker same-VPC local route. The sanitized snapshot is in `evidence/live-fleet-20261206.json`; it deliberately contains no private addresses, VPC IDs, instance IDs, or credentials.

**Admission remains BLOCKED.** No workers were claimed, no jobs dispatched, and no artifacts bulk-synchronized. Do not infer network locality from similar private-address prefixes or host labels.

## Admission policy v2

The prototype now matches the strictest currently observed policy:

- Require exactly four authenticated `m8gd.24xlarge` workers, each exposing exactly 96 logical CPUs.
- Require the X48 coordinator identity and the Moana policy receipt to be authenticated and explicitly authorized for worker claims and dispatch.
- Require all four workers and the coordinator to share the same VPC and AZ ID.
- Allow only a verified VPC-local route (`same_vpc`, route target `local`). VPC peering and transit gateways are not accepted by this zero-cross-VPC-transfer profile.
- Require three fresh signed telemetry samples, fresh signed heartbeats, empty queues, and no active jobs before admission.
- Require at most one worker at a time, one CPU slot, one I/O slot, and 8 GiB per job.
- Require CPU/I/O PSI, load per CPU, D-state process count, memory reserve, and scratch mount/free-space checks.
- Require at least 32 GiB free scratch space on each worker and coordinator.
- Reject malformed, negative, non-finite, or boolean-as-number telemetry.

Run the local coordinator check with:

    python3 preflight.py --manifest workers.template.json

Or supply an authenticated coordinator metrics snapshot:

    python3 preflight.py --manifest workers.template.json --metrics-json /path/to/private-metrics.json

The metrics file and populated worker manifest are operationally sensitive and must remain outside Git. The public template contains placeholders only.

The preflight checks shape and values supplied by the trusted Moana scheduler; it does not cryptographically verify the scheduler's signature itself. The `policy_signature_verified`, worker identity, heartbeat, and telemetry flags must come from the authenticated scheduler/verifier, not from hand-edited user input. The tool is an additional guard, not a replacement for the scheduler's lease/admission logic.

## Suggested task roles (not active assignments)

1. x24-1: profile PDE, spherical harmonics, and pressure operators.
2. x24-2: interval arithmetic and certificate reproduction.
3. x24-3: log-periodic tail and numerical exploration.
4. x24-4: independent proof audit and regularity-obstruction search.

The scheduler may admit only one role at a time under the current policy. A future signed policy may raise concurrency after resource telemetry and network admission are verified.

## Moana Kernel architecture

The following is a target design, not an implemented runtime: this directory does not yet contain a C ABI plugin loader, Zig backend, worker lease service, or live module-swap implementation. Treat the Moana Kernel as a **user-space research orchestration kernel**, not a custom Linux kernel module. Its core services should be:

- **Task registry:** typed manifests with domain, objective, dependencies, input hashes, runtime, resource request, and proof-status label.
- **Admission controller:** worker identity, same-VPC/AZ route, CPU/I/O PSI, memory, scratch, heartbeat, and queue checks.
- **Worker lease manager:** short-lived signed leases, cancellation, bounded runtime, and heartbeat expiry.
- **Artifact store:** content-addressed inputs/outputs, SHA-256 hashes, immutable run manifests, and verified private-network transfer.
- **Plugin registry:** versioned solver modules for Navier–Stokes, mathematics, physics, and future domains.
- **Provenance ledger:** source commit, toolchain, parameters, random seeds, numerical precision, certificate hashes, and reviewer status.
- **Review gate:** distinguish numerical evidence from mathematical proof; only independently checked claims can be promoted.

Moana compute workers are not LLM subagents. No LLM-subagent spawn interface is implemented by this prototype; any separate agent orchestration must be explicitly authorized and separately budgeted.

## Python, Zig, and Graviton policy

1. Explore and validate algorithms in Python first.
2. Profile actual workloads. Port only a demonstrated CPU-hot loop to Zig; do not rewrite exploratory mathematics prematurely.
3. Use Zig's C ABI for Python interop, with pinned Zig/Python versions and differential tests against the reference implementation.
4. Cross-compile for the actual ARM64 Graviton target and run the same regression corpus on an admitted X24 before deployment.
5. Add custom assembly only after benchmarks demonstrate a material bottleneck and a reference implementation remains available.
6. Swap signed, versioned plugins only at task boundaries or quiescent checkpoints. Never hot-patch a running process's code or kernel memory.

This permits later mathematics and physics modules without coupling domain solvers to the operating-system kernel.

## Deployment sequence

1. Obtain the exact installed Moana/Kukulu schema and supported enrollment command.
2. Provision four actual `m8gd.24xlarge` instances or formally revise the resource policy.
3. Establish the coordinator and workers in one VPC and AZ, with verified VPC-local route-table targets and no public worker egress.
4. Register and authenticate identities; obtain signed policy, heartbeat, and three-sample telemetry receipts.
5. Run this preflight and the installed scheduler's health check.
6. Start with one one-CPU-slot smoke test; verify hashes, cancellation, queue cleanup, and no cross-VPC transfer.
7. Increase concurrency only after an explicit signed policy revision and clean telemetry.

Until all admission conditions pass, no X24 compute is dispatched. This avoids guessing worker credentials, misclassifying auxiliary instances, or bypassing the installed scheduler.

### Latest sanitized endpoint refresh (December 6, 2026, 09:53 UTC)

The updated read-only observation is recorded in `FLEET_RECHECK_20261206T0953Z.md`. The X48 coordinator remains heavily loaded; the only healthy 96-logical-CPU research candidate now has limited root and home filesystem headroom and no verified dedicated scratch mount. The second 96-CPU candidate remains storage-constrained, two 64-CPU endpoints remain auxiliaries, and the fourth X24 is absent. The admission decision remains **BLOCKED**; no dispatch or cross-host transfer is authorized.
