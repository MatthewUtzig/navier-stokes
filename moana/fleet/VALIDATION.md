# Moana fleet admission validation

**Target topology:** X48 coordinator plus four logical X24 slots. The slots are placeholders until authenticated device identity and route evidence are present.

## Checks

```sh
python3 -m json.tool moana/fleet/fleet.example.json
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v moana.tests.test_storage_preflight
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v moana.tests.test_admission
PYTHONDONTWRITEBYTECODE=1 python3 -B -O -m unittest -v moana.tests.test_admission
PYTHONDONTWRITEBYTECODE=1 python3 -B -OO -m unittest -v moana.tests.test_admission
```

## Results

- The example JSON parses.
- 93/93 Moana fleet tests pass under normal Python.
- 13/13 storage preflight tests pass under normal Python, `-O`, and `-OO`; they cover root, home and scratch floors, shared root/home devices, distinct scratch devices, invalid telemetry, and non-authorizing output.
- 48/48 admission tests pass under normal Python.
- 48/48 admission tests pass under `-O`.
- 48/48 admission tests pass under `-OO`.
- The unconfigured example remains fail-closed: zero eligible workers, zero admitted workers, and dispatch disabled.
- Same-VPC private routes remain the default. Cross-VPC VPC-peering/Transit-Gateway routes can pass schema preflight only with explicit policy enablement and a receipt binding both VPC IDs, connection ID, route/security-group digests, same-region/same-AZ placement, bidirectional direct-private-IP reachability, zero estimated egress cost, and no NAT/internet-gateway/public fallback. Cross-AZ and cross-region routes remain rejected.

## Important limitations

This is a pure preflight validator. It shape-checks the route receipt hash but does not authenticate a signature, inspect live AWS route tables/security groups, verify AZ placement, or prove billing treatment. A trusted X48 control plane must verify those facts and acquire a fenced lease before any dispatch.

The live inventory does not currently provide an authenticated four-X24 roster. The confirmed m8gd.24xlarge candidate is in a different VPC from X48; the required private peering/TGW route receipt and bidirectional reachability are not verified, so it remains blocked even though the schema can now represent an attested same-AZ private cross-VPC path. No worker was dispatched and no subagent job was started.

The Zig kernel source was not changed. Zig is not installed on the available local candidate, and the current kernel remains a user-space module lifecycle/state-machine scaffold rather than a deployed dynamic loader. The Python preflight tests completed quickly; no Python hot path approached 100% CPU, so a Zig rewrite was not justified.
