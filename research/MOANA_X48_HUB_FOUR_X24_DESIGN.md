# Moana topology patch: X48 control plane with four X24 workers

**Date:** 2026-12-05  
**Status:** compatibility patch implemented and policy-tested in an isolated development copy; not deployed.  
**Scope:** fleet orchestration only. This does not change the Navier-Stokes equations or establish blowup.

## 1. Required topology

The requested layout is:

- X48 is the sole Moana coordinator/control-plane host.
- Four X24 instances are compute workers.
- X48 must never appear in the worker map or receive a compute job.
- Worker-to-coordinator traffic must use the private VPC path.
- Compile and simulation admission gates remain fail-closed.

The installed Moana release could not express this topology: its policy validator required coordinator_id == "x24", and its five-machine packing policy listed x48 as a compute worker. Merely changing the JSON coordinator_id would therefore fail validation and would not make X48 coordinator-only.

## 2. Compatibility patch

The isolated development copy adds the logical worker roster:

```python
X48_HUB_FOUR_X24_WORKER_IDS = frozenset({
    "x24-01", "x24-02", "x24-03", "x24-04"
})
```

The policy validator now accepts coordinator_id x24 or x48. For x48 it additionally requires schema v2 and exactly the four X24 worker IDs above. This prevents x48 from being included in the compute roster.

The legacy x24-coordinator policies remain accepted. The existing control-plane-only rule for x24-original remains unchanged. The coordinator's existing submission path also rejects target workers absent from the configured worker map, so an x48 compute target is not eligible under the new policy.

## 3. Conservative policy template

`moana_x48_hub_four_x24_policy.template.json` uses:

- coordinator_id: x48;
- exactly four X24 worker entries;
- placeholder machine IDs, which must be replaced during authenticated enrollment;
- every worker disabled by default;
- 2 CPU slots, 8 GiB memory and one I/O slot per job;
- the existing 32 GiB scratch and 16 GiB available-memory admission floors;
- the existing CPU-load, CPU-PSI and I/O-PSI limits.

The template is not a live configuration. It must not be activated with placeholder identities or absent scratch mounts.

## 4. Tests and result

The patch was exercised in an isolated copy of the hash-pinned release under /voltmp on the scratch-equipped X24. The installed release itself was not modified.

The focused suite ran 11 tests successfully:

- new X48-hub policy validation;
- exact four-worker roster enforcement;
- rejection of X48 in the compute roster;
- rejection of incomplete rosters and legacy schema for X48;
- all workers disabled by default;
- unique, well-formed placeholder machine IDs;
- admission thresholds not weakened;
- existing four-host and five-machine X24-coordinator policies still validate;
- existing three-X24 worker-matrix regression tests.

No full coordinator service, worker service, network transfer or simulation was started.

## 5. Deployment blockers

Live inspection found no active Moana worker service or worker configuration on the four reachable X24 candidates. Only one currently has a dedicated scratch volume; the other three have root-only storage below the 32 GiB admission floor. Their current machine identities also differ from the old policy registrations.

The X48 host has substantial pre-existing activity; remote configuration inspection did not complete, so its coordinator service/configuration is not confirmed.

Before activation:

1. obtain the X48 coordinator's enrolled identity and coordinator configuration;
2. enroll each X24 worker with its actual machine ID and authenticated credentials;
3. provision and verify dedicated scratch of at least 32 GiB on every worker;
4. verify private-VPC reachability and TLS between X48 and all four workers;
5. run the worker readiness matrix and coordinator/worker integration tests;
6. enable workers one at a time, preserving the admission gates.

No worker was enabled and no admission gate was bypassed. This patch is a tested compatibility change, not a claim that the four-worker fleet is operational.
