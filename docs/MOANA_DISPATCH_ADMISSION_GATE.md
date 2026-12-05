# Moana fleet dispatch and admission gate

## Purpose

This package defines a fail-closed boundary between research planning and compute dispatch. It is designed for an X48 coordinator and a pinned four-X24 roster. It does not provision workers, invent identities, establish network trust, or dispatch work by itself.

The central rule is: **no compute or build dispatch unless the complete pinned roster is freshly identity-verified and the selected worker has fresh resource and authorization evidence.**

## Pinned roles

The roster is intentionally role-based:

| Pinned slot | Role | Permitted use |
|---|---|---|
| x24-01 | conditional compute | bounded numerical or proof-support jobs after all gates pass |
| x24-02 | observer only | read-only repository and evidence inspection |
| x24-i8g | repository read | read-only repository and artifact observation |
| x24-original | control-plane witness | coordinator-side evidence; never a bulk compute target |

The X48 hub and auxiliary hosts are not X24 roster slots. A hostname, IP address, AWS instance type, or available CPU count cannot substitute for a pinned instance identity.

The runtime roster validator checks all four expected slots before every dispatch. An offline slot, missing identity, duplicate instance ID, extra slot, or any identity mismatch blocks dispatch. This is deliberately stricter than a best-effort scheduler.

## Identity evidence

The IMDSv2 probe obtains a short-lived token and reads:
- the EC2 instance identity document;
- the primary network interface (device number 0);
- its VPC ID, subnet ID and local IPv4 addresses.

The client disables proxy use, has bounded timeouts, requires exactly one primary interface, and verifies that the document's private IP appears on that interface. It fails closed on missing or malformed data.

This is observation, not authorization. The returned identity must be compared field-by-field against a separately pinned manifest held by the coordinator. Never enroll a worker merely because it returned a plausible private IP.

For every non-OBSERVE capability, the dispatch adapter also requires a separately pinned X48 coordinator identity and a fresh coordinator identity-provider result. It compares all six identity fields and requires the selected worker's authenticated VPC ID to equal the authenticated coordinator VPC ID. The existing private-route evidence remains an additional, independent requirement: same-VPC identity does not by itself prove that the intended route is usable.

## Resource evidence and fixed policy

The Linux resource probe reads telemetry without changing process state or dispatching work. It reports aggregate CPU utilization, MemAvailable, free scratch space, I/O PSI some/full averages, and D-state process count.

Default hard admission limits are:

| Measurement | Requirement |
|---|---:|
| CPU utilization | at most 70% |
| CPU sample age | at most 10 seconds |
| available memory | at least 16 GiB |
| free scratch space | at least 10 GiB |
| I/O PSI some avg10 | at most 10% |
| I/O PSI full avg10 | at most 5% |
| D-state process count | at most 2 |
| resource sample age | at most 10 seconds |

Evidence may tighten these limits but cannot relax them. Missing, stale, non-finite, out-of-range or ill-typed measurements reject compute/build admission. D-state counts reject booleans and non-integers.

The resource probe intentionally does not assert:
- Kūkülü worker admission;
- a verified private route to the coordinator;
- readiness of the shared serial MauiMake build coordinator.

Those three booleans must come from separately authenticated providers. The resource snapshot adapter leaves them false unless the caller explicitly supplies evidence.

## Capabilities

- OBSERVE: read-only inspection. It still requires exact runtime identity.
- REPOSITORY_READ: requires the role, pinned X48 coordinator identity, exact worker/coordinator VPC equality, and verified private route.
- COMPUTE: requires the compute role, pinned X48 coordinator identity, exact VPC equality, Kūkülü admission, private-route verification, fresh CPU and full resource telemetry.
- BUILD: requires all compute checks plus an explicitly ready shared serial MauiMake coordinator.

The coordinator identity provider is called for each non-OBSERVE authorization and must fetch a fresh IMDSv2 snapshot. Missing, unavailable, incomplete, mismatched, or worker-colliding coordinator identity blocks the request before the dispatch callback can run; the adapter does not independently timestamp or attest provider freshness.

A string such as "build" cannot bypass the enum/capability checks. Dispatch callbacks run only after all roster, identity, role, route, authorization and resource checks succeed.

## Running local probes

From the repository root:

\`\`\`bash
PYTHONPATH=moana python3 -m moana.imds_v2
PYTHONPATH=moana python3 -m moana.resource_probe --scratch-path /srv/x24-1
PYTHONPATH=moana python3 -m unittest discover -s moana/tests -v
\`\`\`

The scratch path is explicit because X24 workers may mount different scratch volumes. Probe output is a local observation and must be timestamped, checked for freshness, and bound to the same instance identity before the coordinator uses it.

## Current operational limitations

The following pieces are not yet wired to a live production scheduler:
1. pinned identity manifests containing the exact current EC2 instance IDs, types, VPCs, subnets, AZs and private IPs for the X48 coordinator and all four roster slots;
2. authenticated, fresh X48 coordinator identity retrieval and exact worker/coordinator VPC equality;
3. authenticated Kūkülü worker-admission evidence;
4. a private-VPC route proof to the X48 coordinator, with no public fallback;
5. an authenticated serial MauiMake coordinator status;
6. a coordinator-side evidence provider that binds all measurements to the same host and sample time;
7. a content-addressed, SHA-256-verified, VPC-only artifact sync transport;
8. a task dispatcher that applies per-task CPU, memory, scratch, I/O and wall-clock budgets.

Until these are present and verified, the framework must remain in observe-only/preflight mode. Do not create fake credentials, infer worker roles from IP aliases, or bypass the gate with direct SSH dispatch.

## Moana Kernel direction

The Moana Kernel is a **user-space research runtime**, not an operating-system kernel and not a self-modifying kernel. It should provide:
- versioned task manifests and plugin interfaces;
- deterministic Python orchestration for research exploration;
- Zig modules behind a stable C ABI for profiled hot loops;
- optional Python/Zig interop for exploratory workflows;
- content-addressed artifacts and reproducible input/output manifests;
- capability-limited plugins with pinned hashes and explicit resource budgets;
- isolated task branches, checkpoints and evidence ledgers for delegated agents.

Custom assembly or runtime code replacement is permitted only as an isolated, benchmarked plugin after a correctness oracle exists. Never patch the live runtime's executable memory. The Navier–Stokes blow-up queue remains the primary workload; other mathematics and physics become separate task families after their manifests and resource budgets are defined.
