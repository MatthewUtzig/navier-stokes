# Moana live EC2 identity and capacity inventory

**Observed:** 2026-12-05, read-only Desktop Commander checks and IMDSv2 metadata queries.  
**Purpose:** prepare a canonical physical-worker map; this is inventory, not worker enrollment or dispatch authorization.

## 1. EC2 identities observed

| Remote hostname / private IP | EC2 instance ID | Instance type | AZ | VPC | Subnet |
|---|---|---|---|---|---|
| `ip-10-74-16-24` / `10.74.16.24` | `i-08b1e13be328a2340` | `m8gd.24xlarge` | `us-east-2b` | `vpc-0cab561576fe835b1` | `subnet-059654462e844468c` |
| `ip-10-74-16-123` / `10.74.16.123` | `i-07b89812d57ccb1eb` | `r8gd.16xlarge` | `us-east-2b` | `vpc-0cab561576fe835b1` | `subnet-059654462e844468c` |
| `ip-10-74-16-152` / `10.74.16.152` | `i-0ba63d5deb39c9742` | `m8gd.24xlarge` | `us-east-2b` | `vpc-0cab561576fe835b1` | `subnet-059654462e844468c` |
| `ip-10-75-48-125` / `10.75.48.125` | `i-04b7ca5a909f690de` | `i4g.16xlarge` | `us-east-2b` | `vpc-0b7cc71d868be429b` | `subnet-06edde6670e679177` |

The first three instances are in the same VPC and subnet. The fourth is in a different VPC and is an `i4g.16xlarge`, not an `m8gd.24xlarge` or `r8gd.24xlarge`. Do not silently assign it to a logical X24 worker.

The X48 coordinator hostname is `gary-i8g48` with private address `10.75.48.74`. Its IMDSv2 query did not complete in this pass, so its VPC identity is not newly attested here. Existing Moana notes associate the X48 side with the `10.75.48.0/24` network; verify the coordinator's current VPC ID before signing the final worker map.

## 2. Current resource snapshots

These are point-in-time observations, not admission leases.

| Host | Logical CPUs | RAM | Load average (1m) | Root free | `/srv/x24-3` free | CPU PSI some (10s) | I/O PSI some (10s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `10.74.16.24` | 96 | 370 GiB | 10.14 | 23 GiB | 684 GiB | 0.00% | 40.03% |
| `10.74.16.123` | 64 | 494 GiB | 31.23 | 22 GiB | 655 GiB | 0.00% | 7.63% |
| `10.74.16.152` | 96 | 370 GiB | 5.43 | 23 GiB | 175 GiB | 0.00% | 0.75% |
| `10.75.48.125` | 64 | 497 GiB | 59.30 | 22 GiB | 755 GiB | 2.84% | 0.09% |

All four observed `/srv/x24-3` mounts are XFS and have more than the 32 GiB minimum scratch threshold. The earlier alert that the `10.74.16.152` root filesystem was full is not supported by this fresh check: its root filesystem currently has about 23 GiB free. Its scratch mount is 83% used but still has about 175 GiB free.

### Scheduling implications

- `10.74.16.152` has the lowest observed load and low I/O pressure; it is the best provisional compute candidate, subject to identity and route admission.
- `10.74.16.24` has low CPU pressure but very high observed I/O pressure; avoid large checkpoint or dataset writes there until the cause is understood.
- `10.74.16.123` has moderate load and I/O pressure; use only a conservative resource budget after admission.
- `10.75.48.125` has high load relative to its 64 logical CPUs; do not schedule new heavy work there.

## 3. VPC and transfer-cost boundary

The three `10.74.16.*` candidates share `vpc-0cab561576fe835b1` and `subnet-059654462e844468c`. The `10.75.48.125` host is in `vpc-0b7cc71d868be429b`, a separate VPC.

No authenticated private application handshake, VPC peering/TGW route attestation, or no-NAT/no-IGW data-path proof was performed here. Therefore:

- Same-VPC placement of the three `10.74.16.*` hosts is established from IMDSv2 metadata.
- Cross-VPC reachability and its transfer-cost path to X48 remain unverified.
- Do not move large research artifacts between VPCs.
- Compact Git metadata or result summaries may be synchronized only after the approved Moana route is verified.

## 4. Logical roster conflict

The current policy example uses `x24-01` through `x24-04`. The canonical allowlist document describes a different logical roster, including `x24-i8g` and `lanai2`. The live EC2 inventory above does not establish which physical instance corresponds to each logical ID.

The Moana planner now requires `required_worker_instances` to map every pinned logical ID to an exact `instance_id`, `vpc_id`, and `availability_zone`. Leave this mapping empty until the operator confirms the logical-to-physical assignment. This intentionally blocks dispatch rather than guessing.

## 5. Collection limits

IMDSv2 was queried only for non-secret instance identity, instance type, private IPv4, AZ, VPC, subnet and network-interface metadata. No IAM role credentials, secrets, or user data were read. Resource figures are snapshots and must be refreshed immediately before any future admission decision.
