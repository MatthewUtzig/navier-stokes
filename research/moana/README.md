# Moana research task queue

The queue is a small, versioned control-plane manifest. It is not a claim that the Moana agents are already running.

## Dispatch model

- x48 remains the global hub.
- x24-75 belongs to the VPC-B pool coordinated by x48.
- x24-123 is the VPC-A subcoordinator and one of its workers; x24-152 and x24-24 are VPC-A workers.
- The VPC-A and VPC-B coordinators execute locally. Only task IDs, status, short summaries and hashes cross the VPC boundary through GitHub.
- Full numerical artifacts, caches and logs remain in their originating VPC.

## Task lifecycle

1. A queued task is assigned to one worker by the local Moana coordinator.
2. The worker records start time, code revision, environment, CPU/memory peak, and input hashes.
3. The worker writes a concise result summary plus SHA256 hashes; bulky artifacts remain local.
4. The local coordinator marks the task complete or blocked and syncs the small manifest update through GitHub.
5. x48 reviews results and merges only independently checked mathematical improvements into the master research branch.

## Safety

One active job per worker, two CPU slots per job, low process priority, 4 GiB memory budget, 10-minute CPU budget and 30-minute wall-clock limit. Pause dispatch at 90% CPU and resume below 75%. A failed or over-budget task is marked blocked; do not automatically retry in a tight loop.

## Current state

All four tasks are queued as proposed work. Deployment remains blocked on validating the installed Moana CLI/config schema and worker credentials on each host. No coordinator or worker was started by creating this manifest.