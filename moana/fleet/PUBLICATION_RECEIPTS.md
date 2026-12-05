# X48 publication receipt gate (v1)

Status: pure offline validator, not deployed. This module does not authenticate workers, authorize dispatch, change the pinned roster, open network connections or merge PRs.

X48 may use a small task-scoped publication receipt to reconcile a research contribution after an exact-head merge. It must not confuse an open or queued PR, a successful API call, a self-reported worker hash, or scientific tests with a verified merge on the intended main branch.

## Trusted-controller contract

- X48 pins the canonical repository and base branch, immutable task identifier, PR number, head ref, exact 40-hex Git head, and expected changed-file manifest.
- The trusted controller obtains an authenticated GitHub observation and checks the exact PR, repository, base, state MERGED, merge commit's two parents in order, and real ancestry of that merge commit from the freshly observed main SHA. A short history query that misses the merge is not proof of non-ancestry; use a complete ancestry check when needed.
- The controller reads all changed paths without truncation and all file modes and bytes at the exact PR head; no deletions, symlinks or submodules are accepted in this conservative v1. Hash each regular blob with SHA-256. The manifest must match the task-approved manifest exactly.
- Only after verification may the controller insert the canonical observation digest into its own immutable trusted set. Never derive that trust set solely from a worker's submitted JSON, a public hash or its claims. Reject duplicate keys during JSON decoding before calling this module.
- Timestamps are trusted integer Unix seconds; observation age is at most 300 seconds. A fresh observation may confirm an old merge. An expired observation needs a fresh readback, not another merge.
- The task ID in the observation must be bound to the X48 task registry, not supplied as an unchecked worker assertion. Task leases, epochs, signed identity and VPC admission are handled separately.

## Schema

Candidate schema: moana.publication.candidate.v1. Observation schema: moana.publication.observation.v1.

Both include task_id, repository (owner/name), base_ref, head_ref, pr_number, head_sha, and files (mapping from safe relative ASCII paths to an object with sha256 and mode, either 100644 or 100755). The observation additionally contains state, merge_sha, main_sha, merge_parents (base then exact head), reachable_from_main, merged_at, observed_at, changed_paths, deleted_paths. The schema is intentionally closed, with a maximum of 64 files. Only the ordinary two-parent merge path is supported.

Call validate_publication with pinned expected_repository, expected_base_ref, trusted_observation_digests (a controller-owned frozenset), now, and an optional stricter max_age. It returns publication_complete, receipt_digest, reasons, dispatch_authorized (always false), and scientific_verification (always not_assessed). A valid result records publication only; it does not establish mathematical correctness, prove current main still contains the same file bytes after later edits, or admit a worker. Replaying a task receipt is an idempotent reconciliation operation, not authority to launch a new task.

This is a supplementary Python reference module. Integrating it into a live scheduler requires separately verified signed observations, persistent task IDs, lease fencing, and operational approval. No automatic retry, role changes, worker launch, cross-VPC transfer, or Zig optimization is introduced.

## Validation

The exact code and tests were checked in the local analysis environment with 14 unittest methods and adversarial subcases. Run from an admitted environment: python3 -B -m unittest moana.tests.test_publication_receipt -v. No test suite was launched on a fleet node. Do not conflate these unit tests with operational admission or proof validation.
