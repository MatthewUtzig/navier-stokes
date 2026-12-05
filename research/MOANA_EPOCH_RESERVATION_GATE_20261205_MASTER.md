# Moana epoch-bound reservation proposal gate (2026-12-05)

Status: pure reference validator and synthetic regression tests; not a
coordinator, cryptographic trust service, lease issuer or deployed runtime.
The existing admission planner and per-worker resource governor remain
necessary. This change does not alter any live policy or enable dispatch.

## Problem
Independent chats can plan simultaneously against a fresh telemetry
snapshot that reports zero running jobs. Reserved-but-not-started work
and draining jobs awaiting terminal acknowledgment still consume capacity.
A caller-provided running count is not a versioned, authenticated
reservation ledger and cannot by itself prevent a double reservation.

## Candidate contract
The trust layer supplies the verified canonical snapshot digest, expected
policy/roster digest, hub identity, four worker IDs, exact caps, trusted
clock and independently verified task manifests. The snapshot binds an
epoch, revision, 15-second maximum lifetime, all four worker admission
receipts, worker-observed active task IDs, and the ledger of reserved,
running or draining leases. Running observations must match ledger
running entries; draining entries may still be observed; reserved
entries may not be observed as running without a ledger transition.
All three lease states count against capacity until a trusted terminal
acknowledgment removes the lease. Duplicate task, lease or worker IDs,
stale epochs/revisions, unobserved running leases, unledgered activity,
unverified digests, wrong identities, malformed types or expired
snapshots fail closed.

The proposed assignments bind the exact snapshot digest, epoch, revision,
task-manifest digest, verified task class and CPU request. The reference
gate caps the fleet at two total jobs, one job per worker, two CPU slots
per worker and one serial build/validation job. It does not override a
stricter pinned cap; the externally supplied expected limits must match.
All four rostered workers must have authenticated admission receipts.

On success the result is ONLY a compare-and-swap precondition, with
dispatch_authorized=false: epoch, revision, snapshot digest, expiry,
next revision and proposal digest. The real X48 coordinator MUST
atomically compare the current epoch/revision/digest, recheck expiry,
record the reservations and publish the next authenticated revision in
one transaction. A second proposal against the same revision must fail
the compare-and-swap. The pure validator cannot perform or guarantee
that transaction. No worker launch until the separate signed fenced
lease, live admission and private path/resource checks succeed.

No instance credentials, private addresses or actual signed roster
records are included. Passive inventory today identified two physical
ARM64 .24xlarge candidates, a .16xlarge development host, and the actual
192-vCPU i8g.48xlarge hub. No complete four-X24 roster or private VPC
route/cost receipt was available. No fleet job, native build or transfer
was started. No policy thresholds were changed.

Reproduce: python3 -B research/test_moana_reservation_gate.py
The focused regression includes pending/draining accounting, serial
build/validation, replay/CAS race model, epoch/digest/expiry, manifest
kind/slots, roster, strict numeric validation and no dispatch flag.
