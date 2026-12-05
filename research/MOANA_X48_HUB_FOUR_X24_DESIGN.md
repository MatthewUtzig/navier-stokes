# Moana X48 hub / four X24 workers — design and admission plan

Date: 2026-12-05

Status: policy template and independent validators staged; no worker dispatch or runtime activation authorized yet.

## 1. Target topology

The requested topology is:

- X48: central Moana coordinator, repository integration point, and scheduler.
- X24-01 through X24-04: four compute-worker slots.
- Research artifacts and job receipts return to X48 through the private VPC.
- No X24-to-X48 public AWS egress is permitted for worker traffic.
- GitHub publication is a separate, explicitly authorized repository operation.

Five Desktop Commander endpoints (one X48 and four X24 machines) were online during this research session. This is transport-level availability only. It does not prove the mapping from each connected endpoint to a logical worker ID, provider instance ID, machine identity, availability zone, or authenticated Moana lease. The four worker slots therefore remain disabled in the checked-in policy template.

Do not infer worker identity from hostname, private IP, CPU count, or a stale registry. Each logical worker must present a fresh enrollment receipt binding its worker ID to machine ID, provider instance ID, private address, availability zone, boot ID, TLS identity, and coordinator-issued fenced lease.

## 2. Policy limits

The checked-in template is X48-coordinator-only and contains exactly four X24 worker slots. All workers have enabled=false and use placeholder identities. It is a template, not a live roster.

Required limits:

- One CPU slot per job.
- 4 GiB memory per job.
- One I/O slot and zero GPU slots per job.
- 30-minute wall-clock limit and zero automatic retries.
- Two active jobs globally.
- One active job per worker.
- Low priority and no general internet access from jobs.
- X48 coordinator and workers must use private VPC addresses.
- mTLS, signed worker receipts, fenced leases, fresh telemetry, PSI metrics, clean D-state, and no recent OOM/swap-pressure conditions are mandatory.
- Same-availability-zone admission is required by this template.
- Workers remain disabled until identity and lease admission is complete.

The old five-machine policy in the development overlay is not suitable for this topology: it places the coordinator on an X24, includes X48 as a worker, and allows much larger per-job resources. Do not use that policy for this programme.

## 3. Fail-closed enrollment

Before a worker can receive a job, the coordinator must verify:

1. Exact worker ID and four-worker roster.
2. Unique machine ID and provider instance ID.
3. Current boot ID and non-replayed enrollment nonce.
4. Private VPC address and expected availability zone.
5. mTLS peer identity.
6. Signed enrollment receipt and coordinator signature.
7. Fenced lease epoch and lease expiry.
8. Fresh CPU, memory, disk, I/O PSI, OOM, swap, and D-state telemetry.
9. Available resource budgets after accounting for existing processes and leases.

A Desktop Commander connection or a reachable SSH endpoint is not an admission receipt. The checked-in policy validator verifies the disabled template's structure and resource ceilings; the enrollment-receipt validator verifies the signed identity object. Neither alone activates a worker.

## 4. Development-overlay integrity finding

The staged development overlay's RELEASE_MANIFEST.json was checked with the new read-only release verifier.

Observed result:

- 263 files listed.
- 239 file hashes matched.
- 24 file hashes mismatched.
- No listed files were missing.
- No invalid manifest paths were found.
- No unlisted files were found in non-strict inventory mode.

The file federation_coordinator.py is one of the 24 mismatched entries. The verifier's local JSON report retains the exact expected and observed digests for reproducibility; this design note records the mismatch and fail-closed consequence without copying internal release hashes.

The overlay therefore fails its own release-integrity check. Do not patch, activate, or dispatch through this overlay. Rebuild it from its pinned source, regenerate and sign a complete manifest, then rerun the verifier before considering admission.

## 5. Runtime patch status

The earlier strict-admission patch does not apply cleanly to the staged overlay. The source already contains one of the proposed worker-ID constants, while its current policy validator still requires the legacy seven-key X24 policy shape and rejects the expanded X48 policy template. The patch is therefore not a valid drop-in update for this overlay.

The current repository change adds an independent fail-closed policy validator and a release-manifest verifier. Runtime integration is deferred until a clean, hash-consistent Moana source release is available. No source in the staged overlay was modified.

## 6. Moana Kernel architecture

Moana Kernel is a user-space scientific task runtime, not a privileged operating-system kernel.

Intended architecture:

- Zig shared-library/plugin core for deterministic, CPU-intensive numerical kernels.
- Python orchestration and research discovery.
- Stable versioned C ABI between Python and Zig.
- Content-addressed, signed plugin artifacts.
- Per-task CPU, memory, I/O, wall-clock, and network budgets.
- Plugin replacement only between tasks, after state checkpoint and ABI compatibility checks.
- Atomic activation, health check, rollback, and provenance receipt.
- No self-modifying code, live executable-memory patching, or privileged kernel modules.

A Zig compiler and a verified plugin runtime are not currently admitted on the fleet. Do not install toolchains or activate plugins as part of this policy-only change.

## 7. Current execution decision

No worker jobs or subagents were dispatched in this session. The X24B load snapshot was approximately 57.21 on 64 CPUs, and the X48 coordinator's health/admission service could not be verified. The other X24 snapshots do not substitute for signed scheduler admission.

Continue only with bounded, low-priority analysis and repository work until the X48 coordinator, four worker identities, private VPC/mTLS path, release manifest, and fenced leases are verified.

## 8. Reproduction

From the repository root:

- Validate the checked-in template with tools/moana_x24_fleet/validate_x48_hub_four_x24_policy.py.
- Run tests/test_moana_x48_hub_four_x24_policy_validator.py.
- Verify a release directory with tools/moana_x24_fleet/verify_release_manifest.py RELEASE_ROOT --json.
- Run tests/test_moana_release_manifest.py.
- Run the v93 enrollment receipt tests before admitting any worker.

A passing template test is not a live fleet admission. A passing manifest check is a prerequisite for runtime activation, not proof that coordinator health or worker connectivity is correct.
