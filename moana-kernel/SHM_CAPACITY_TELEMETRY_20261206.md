# Moana raw probe: exact /dev/shm capacity telemetry

Date: 2026-12-06 UTC

The untrusted local worker probe now emits:
- `shm_path_observed`
- `shm_free_bytes_observed`
- `shm_mount_observation`

Available bytes are measured with `statvfs(path).f_bavail * f_frsize`, i.e.
space available to an unprivileged caller, using integer arithmetic. The
default path is `/dev/shm` and can be overridden for fixture testing.

The mount observation is collected from the same mountinfo snapshot as the
scratch observation. A missing path, inaccessible statvfs record, invalid
block count, or invalid fragment size yields `null`; it is never replaced by
host `MemAvailable` or another filesystem's free-space value.

The fleet summary schema is bumped to `moana-x24-probe-v2` and requires
`shm_free_mib` for each of the five nodes (X48 plus four X24 workers).

## Trust boundary

These are local observations only. The probe does not attest worker identity,
mount identity, heartbeat, route, lease, signature, or admission. The control
plane must authenticate the host and verify that the reported mount is the
expected `/dev/shm` tmpfs before converting the observation into the
`shm_free_bytes` field consumed by Moana admission v7.

## Validation

- 7 worker-probe unit tests pass, including missing and invalid statvfs data.
- Fleet schema and example JSON parse successfully.
- A shape check confirms all five example nodes satisfy the v2 required fields.
- Python bytecode compilation and `git diff --check` pass.
