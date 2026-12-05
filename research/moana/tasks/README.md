# Moana research task queue

The queue is a versioned control-plane proposal. A valid manifest is not proof
that Moana agents are running, and it does not authorize dispatch by itself.

## Dispatch model

- x48 is the global integration hub and research coordinator.
- x24-123 is the proposed VPC-A subcoordinator and worker.
- x24-152 and x24-24 are proposed VPC-A workers.
- x24-75 is a VPC-B placeholder from the task plan; its live endpoint has not
  been positively identified in the current device inventory.
- Hostnames, IP aliases, CPU counts, and scratch mounts are observations, not
  canonical worker identity.
- Only task IDs, status, short summaries, and hashes may cross VPC boundaries
  through GitHub. Full numerical artifacts, caches, and logs stay in their
  originating VPC.

## Admission gates

Every worker must independently pass all gates in `topology.json`:

1. Canonical host identity bound to the signed worker roster.
2. Signed coordinator/worker roster verified.
3. Valid `worker.json` present.
4. Enrollment token valid and scoped to the worker.
5. Worker service active and healthy.
6. Persistent scratch mount verified.
7. End-to-end private-VPC path verified (a route-table lookup alone is not
   sufficient).
8. CPU, memory, disk, and I/O budget verified.

The hub coordinator must also have its authenticated Moana configuration and
service health verified. A worker is eligible only when every gate is true and
its host binding is verified. Missing, stale, or malformed evidence fails
closed.

## Task lifecycle

1. Validate the queue and topology with `python3 -B research/moana/validate_queue.py`.
2. A separate authenticated Moana coordinator assigns a queued task only to an
   admitted worker.
3. The worker records start time, code revision, environment, CPU/memory peak,
   and input hashes.
4. The worker writes a concise result summary plus SHA256 hashes; bulky
   artifacts remain local.
5. The local coordinator marks the task complete or blocked and syncs only the
   small manifest update through GitHub.
6. x48 reviews results and merges only independently checked mathematical
   improvements into the master research branch.

This repository validator does not start services, mint credentials, create
leases, or dispatch jobs.

## Resource policy

One active job per worker, two CPU slots per job, 4 GiB memory budget,
10-minute CPU budget, and 30-minute wall-clock limit. Run at low priority.
Pause dispatch at 90% CPU and resume below 75%. A failed or over-budget task is
marked blocked; do not automatically retry in a tight loop.

## Current observed state — 2026-12-05

Three ARM64 candidates were reachable: x24-123 (10.74.16.123),
x24-152 (10.74.16.152), and x24-24 (10.74.16.24). Scratch mounts were
observed on all three. None had a valid worker configuration or active Moana
worker service. x24-152 had a Moana release and coordinator CA certificate,
but no worker configuration. The fourth x24-75 endpoint was not positively
identified. The x48 checkout host was reachable, but its Moana worker config
and coordinator service were absent.

Accordingly, `topology.json` records all candidates as ineligible and
`dispatch_enabled` is false. The four tasks in `queue.json` are proposals
only. No worker job should be dispatched until a fresh, signed admission
snapshot satisfies every gate.

## Validation

Run:

```sh
python3 -B research/moana/validate_queue.py
python3 -B -m unittest discover -s research/moana -p 'test_*.py' -v
```

The regression suite checks missing/malformed topology, unknown workers,
unadmitted workers, and attempts to mark work running while dispatch is
disabled.
