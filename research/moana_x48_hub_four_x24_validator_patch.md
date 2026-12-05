# Moana X48/four-X24 validator hardening

**Status:** patch authored; not deployed. The earlier compatibility patch only demonstrated that an X48 coordinator and four-X24 worker roster could be represented. Its admission values were too permissive for the requested low-pressure research fleet, and its source patch did not include the complete runtime validator change. This revision closes both gaps.

## Apply target

Apply `MOANA_X48_HUB_FOUR_X24_STRICT_ADMISSION.patch` to the matching, source-controlled Moana `federation_coordinator.py` from the pinned release source. Do not edit a hash-pinned installed release in place. Build a separate development overlay, record the source commit and resulting file hash, and validate it before any deployment.

## Runtime invariants added

For `coordinator_id == "x48"`, the validator now requires:

- schema `moana.federation.policy.v2`;
- exactly `x24-01`, `x24-02`, `x24-03`, and `x24-04` in the worker map;
- X48 absent from the compute-worker map;
- no more than one CPU slot and 4 GiB memory per job;
- explicit global active-job cap no greater than 2;
- explicit per-worker active-job cap no greater than 1;
- load per logical CPU no greater than 0.5;
- CPU and I/O PSI avg10 no greater than 5%;
- root filesystem usage no greater than 85%;
- at least 32 GiB available memory and 128 GiB free worker scratch;
- telemetry no older than the existing 15-second freshness bound.

These are X48-specific restrictions. Legacy X24-coordinator policies retain their existing validation path.

## Template and negative tests

The accompanying policy template uses the strict values above and keeps all four placeholder workers disabled. The placeholder machine IDs are not valid enrollment evidence and must never be activated.

The test suite now checks both the strict template values and that the runtime validator rejects attempts to weaken each important limit. It also retains the exact-roster, X48-not-a-worker, legacy-schema rejection, and legacy-X24 compatibility tests.

Run against the matching patched development overlay:

```sh
PYTHONPATH=/path/to/patched/moana-release python3 -m unittest -v \
  research/test_moana_x48_hub_four_x24_policy.py
```

The previous 11-test result applies only to the earlier compatibility version. It does not validate this stricter runtime patch. Separately, the staged v0.93 enrollment validator now requires total/available memory consistency, root usage, CPU PSI, and a signed telemetry capture timestamp, and checks freshness, finite numeric values, and the strict X48 profile. Its 30 enrollment tests, 2 schema tests, and 5 standalone policy-template tests pass; Python compilation and JSON parsing also pass. These tests validate the local receipt gate and policy template only. The runtime patch test that imports the pinned Moana `federation_coordinator` has not been run because the matching Moana source release is not present in this workspace.

## Activation remains blocked

Do not enable any worker until all of the following are independently verified:

1. X48 coordinator identity and signed coordinator configuration.
2. Four actual X24 machine identities and worker credentials.
3. Dedicated worker scratch with at least 128 GiB free on every worker.
4. Fresh CPU, memory, root-disk, scratch, and PSI telemetry.
5. Private-VPC route and TLS health from X48 to every worker.
6. A signed, fenced admission lease and an empty/known target queue.
7. The full worker readiness matrix and coordinator/worker integration tests.

Current discovery has three online X24 candidates, not four. The fourth identity is unresolved. The X48 host is also experiencing sustained I/O pressure, and no active Moana coordinator configuration was found there. Consequently, no subagent or compute job is dispatched by this revision.
