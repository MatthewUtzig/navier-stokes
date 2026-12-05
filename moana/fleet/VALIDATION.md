# Moana fleet admission validation

**Target topology:** X48 coordinator plus four logical X24 slots. The slots are placeholders until authenticated device identity and route evidence are present.

## Checks

```sh
python3 -m json.tool moana/fleet/fleet.example.json
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v moana.tests.test_admission
PYTHONDONTWRITEBYTECODE=1 python3 -B -O -m unittest -v moana.tests.test_admission
PYTHONDONTWRITEBYTECODE=1 python3 -B -OO -m unittest -v moana.tests.test_admission
```

## Results

- The example JSON parses.
- 45/45 admission tests pass under normal Python.
- 45/45 admission tests pass under `-O`.
- 45/45 admission tests pass under `-OO`.
- The unconfigured example remains fail-closed: zero eligible workers, zero admitted workers, and dispatch disabled.
- Hub and worker admission now also require CPU PSI some-avg10 <= 5%, I/O PSI some/full-avg10 <= 5%, zero D-state processes, root-disk use <= 85%, and at least 32 GiB of verified scratch. Missing telemetry denies the candidate.
- The route preflight rejects mismatched VPC/region/AZ, non-bidirectional or non-private paths, cross-VPC/cross-AZ/cross-region routes, NAT/internet-gateway/public-IP fallback, missing or malformed receipt hashes, and nonzero/unknown egress-cost estimates.

## Important limitations

This is a pure preflight validator. It shape-checks the route receipt hash but does not authenticate a signature, inspect live AWS route tables/security groups, verify AZ placement, or prove billing treatment. A trusted X48 control plane must verify those facts and acquire a fenced lease before any dispatch.

The live inventory does not currently provide an authenticated four-X24 roster. The confirmed m8gd.24xlarge candidate is in a different VPC from X48, so it is blocked by the same-VPC policy. No worker was dispatched and no subagent job was started.

The Zig kernel source was not changed. Zig is not installed on the available local candidate, and the current kernel remains a user-space module lifecycle/state-machine scaffold rather than a deployed dynamic loader. The Python preflight tests completed quickly; no Python hot path approached 100% CPU, so a Zig rewrite was not justified.
