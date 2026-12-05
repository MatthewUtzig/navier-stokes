# Moana four-X24 fleet admission

## Topology

- **X48:** coordinator, canonical Git integration point, job scheduler, validation aggregator and only normal GitHub publisher.
- **X24-01 .. X24-04:** isolated research workers. Each worker receives one leased task on a dedicated branch/worktree and returns a commit/result to X48 over the private VPC.
- **No public-IP fallback:** worker-to-hub traffic must use verified RFC1918 addresses in the same VPC, region, and Availability Zone. Require a direct private-IP path with no NAT gateway, internet gateway, cross-AZ hop, or cross-region hop. Do not send bulk artifacts through public Git remotes from workers.
- Each worker must carry a route/transfer-cost receipt hash and declare an estimated egress cost of exactly zero per GB. The receipt must attest bidirectional direct private-IP reachability, same VPC/region/AZ, and no cross-VPC, NAT, internet-gateway, cross-AZ, cross-region, or public-IP path. This is only a schema preflight assertion: the trusted X48 control plane must authenticate the receipt and independently verify the route, AZ, NAT/IGW path, and current billing assumptions before acquiring a lease.
- The four slot names are roles, not guessed device identities. Populate the manifest only after the actual Desktop Commander device, private IP, VPC ID and health are verified.

## Admission policy

Default conservative limits:

| Control | Limit |
|---|---:|
| Worker slots | 4 |
| Concurrent jobs per worker | 1 |
| Worker CPU busy admission | at most 70% |
| X48 CPU busy admission | at most 75% |
| CPU PSI some avg10 | at most 5% |
| I/O PSI some/full avg10 | at most 5% |
| D-state processes | exactly 0 |
| Root filesystem used | at most 85% |
| Verified persistent scratch | at least 32 GiB |
| Worker/hub free memory | at least 20% |
| Heartbeat age | at most 60 seconds |
| Worker CPU quota | 60% |
| Worker memory limit | 70% |
| Public-IP fallback | forbidden |
| Workspace state | clean |
| Git base | pinned to X48 main SHA |

These are admission limits, not a promise that four machines are currently online. Unknown telemetry is a denial, not a zero. CPU/I/O PSI, D-state count, root-disk headroom and a verified scratch mount are checked on both the coordinator and each worker; a large separate home volume does not substitute for the root-disk or scratch attestations. Missing region/AZ identity, a missing or malformed route receipt, a non-bidirectional route, any cross-VPC/NAT/IGW/public-IP/cross-AZ/cross-region path, or a nonzero/unknown estimated egress cost denies that worker.

## Route receipt contract

Each worker's route_attestation object must contain:
- receipt_sha256: exactly 64 hexadecimal characters;
- exact true flags: same_vpc, same_region, same_az, direct_private_ip, bidirectional;
- exact false flags: cross_vpc, cross_az, cross_region, nat_gateway, internet_gateway, public_ip_fallback;
- estimated_egress_usd_per_gb: a finite numeric value equal to zero.

All flags are exact Booleans; missing, string-valued, numeric, or unknown flags fail closed. The digest is only a content pin. It does not prove who signed the receipt or whether the receipt matches live AWS configuration.

## Preflight

From the repository root:

```sh
python3 -B -m unittest moana.tests.test_admission -v
python3 -B -m moana.fleet.admission --manifest moana/fleet/fleet.example.json --require-all
```

The checked-in example intentionally has unverified/null device IDs and addresses. It must produce zero preflight-eligible workers, zero admitted workers, dispatch_permitted=false, and a nonzero preflight exit. A valid-looking manifest may pass preflight but still cannot authorize dispatch. The route receipt digest is shape-checked only; no signature, AWS route table, security group, AZ placement, or billing record is authenticated by admission.py.

`admission.py` is schema/telemetry preflight only. Its `preflight_eligible_workers` are self-reported candidates, not admitted workers. The compatibility field `dispatch_permitted` is always false and `admitted_workers` is always empty. The module does not authenticate workers, perform network probes, launch jobs, or authorize dispatch. A trusted X48 control plane must separately verify signed registration and heartbeat evidence, bidirectional private-VPC reachability and transfer-cost path, acquire a fenced worker lease, enforce cgroup CPU/memory quotas, consume explicit operator approval, and only then call a distinct scheduler. A preflight success is never a dispatch token.

## Work distribution

Use independent, bounded tasks with:
- job ID and lease expiry;
- immutable input commit SHA;
- assigned worker slot and capability;
- output branch and expected artifact list;
- CPU, memory and wall-clock budget;
- test command and reproducibility receipt.

Keep tasks small enough to retry independently. Workers never merge into main. X48 reviews the mathematical claim, checks the branch, merges validated improvements and pushes to GitHub.

Suggested division:
1. Profile/certificate reconstruction.
2. Spectral and angular coefficient analysis.
3. Pressure, asymptotic and resonance analysis.
4. Independent proof audit and test reproduction.

Do not assign the same proof obligation twice unless the second worker is explicitly an independent verifier.

## CPU and architecture policy

- Reserve capacity for the operating system and X48 coordinator.
- Stop admission when CPU busy exceeds the thresholds; never aim for 100% sustained CPU.
- Keep Python for orchestration, symbolic exploration and quick experiments.
- Move only profiled hot loops into Zig through a stable C ABI.
- On Graviton/ARM64, prefer portable Zig vector operations and measured SIMD. Handwritten assembly is a last resort after profiling and scalar-equivalence tests.
- Do not rewrite code merely because it is Python; conversion must be justified by measured CPU saturation and a reproducible benchmark.

## Current configuration status

The example manifest is deliberately unconfigured. No private IP, VPC ID, device ID or worker health is fabricated. Four-worker admission remains blocked until all required fields and private-route probes are supplied.


## Strict policy schema

The admission validator rejects booleans, strings, complex values, non-finite values, and fractional values where JSON integers are required. Resource percentages must be finite numeric values within the conservative configured caps; the worker concurrency limit remains exactly one, heartbeat TTL and task runtime are bounded, and private-VPC, same-VPC, clean-workspace, and pinned-Git-base requirements cannot be disabled by manifest flags. Public-IP fallback must be explicitly false. Missing or malformed policy fields raise a validation error before any worker can be admitted.


## Validation

See [VALIDATION.md](VALIDATION.md) for the normal, `-O`, and `-OO` test results and the limits of the preflight checks.
