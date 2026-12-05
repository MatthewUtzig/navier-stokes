# Moana topology patch: X48 control plane with four X24 workers

**Date:** 2026-12-05
**Status:** strict-admission revision authored on a research branch; not deployed or runtime-tested.
**Scope:** fleet orchestration only. This does not change the Navier–Stokes equations or establish blow-up.

## 1. Required topology

- X48 is the sole Moana coordinator/control-plane host.
- Four X24 instances are the only compute-worker roles.
- X48 must never appear in the worker map or receive a compute job.
- Worker-to-coordinator traffic must use verified private-VPC routes and TLS.
- Every job is admitted against fresh CPU, memory, PSI, disk, scratch, and queue telemetry.
- The fleet remains fail-closed until identities, credentials, scratch mounts, and route evidence are verified.

The policy template uses logical worker IDs only. Placeholder machine IDs are not enrollment evidence.

## 2. Compatibility and validator hardening

The initial compatibility patch established an X48 coordinator ID and exact four-X24 roster. Review found that the template's original limits were not sufficiently conservative and that the published source patch did not contain the complete validator hunk.

This revision adds an X48-specific fail-closed policy to the source patch:

- exactly `x24-01` through `x24-04` as workers;
- one CPU slot and at most 4 GiB per job;
- at most two globally active jobs and one per worker;
- load per logical CPU at most 0.5;
- CPU PSI avg10 and I/O PSI avg10 at most 5%;
- root filesystem usage at most 85%;
- at least 32 GiB available memory and 128 GiB free scratch;
- telemetry age no greater than 15 seconds.

The restrictions are specific to the X48 topology. Existing X24-coordinator policies retain their prior validation path.

Artifacts:

- `MOANA_X48_HUB_FOUR_X24_STRICT_ADMISSION.patch`
- `moana_x48_hub_four_x24_policy.template.json`
- `test_moana_x48_hub_four_x24_policy.py`
- `moana_x48_hub_four_x24_validator_patch.md`

## 3. Validation status

The earlier 11-test result applies to the first compatibility version only. Its tests accepted load 0.875, CPU PSI 20%, I/O PSI 15%, two CPU slots, and four concurrent jobs. Those limits are now considered too permissive for this workload.

The new revision adds negative tests that mutate each of the strict limits and require the runtime validator to reject the weakened policy. The updated runtime patch and negative tests have not yet been executed against the matching pinned Moana source. JSON syntax and patch application still need validation before publication as a tested runtime change.

No installed, hash-pinned Moana release has been modified.

## 4. Current fleet observations

- The designated Navier–Stokes hub in the current handoff is `ip-10-75-48-125`.
- Three X24 candidates are online: `ip-10-74-16-152`, `ip-10-74-16-123`, and `ip-10-74-16-24`.
- The fourth X24 identity is unresolved; no fourth worker is invented or enabled.
- The X48 host has CPU PSI avg10 near zero but sustained I/O PSI avg10 around 47%, with many concurrent Git fetch/index-pack processes.
- No Moana coordinator configuration, worker configuration, or Moana CLI was found on the X48 host during this inspection.
- The X24 development copy is isolated and hash-pinned; it is not an active worker enrollment or a live coordinator.
- Private-VPC route/TLS health and current per-worker scratch headroom have not been verified in this session.

Because the coordinator is not configured and the worker roster is incomplete, no subagent or compute job has been dispatched. No direct x24-to-x48 bulk transfer has been initiated.

## 5. Activation blockers

Before activation:

1. Confirm X48's enrolled machine identity and install/configure the coordinator from a verified source release.
2. Enroll all four X24 workers with actual machine IDs and authenticated credentials.
3. Provision and verify at least 128 GiB free dedicated scratch on each worker.
4. Verify private-VPC reachability and TLS from X48 to each worker.
5. Capture fresh telemetry and pass the strict admission gates.
6. Verify a signed, fenced lease and known/empty target queues.
7. Run the worker readiness matrix and coordinator/worker integration tests.
8. Enable workers one at a time while keeping the global cap at two jobs.

The framework patch is not a claim that the four-worker fleet is operational. Its purpose is to make the intended topology expressible without weakening resource admission.
