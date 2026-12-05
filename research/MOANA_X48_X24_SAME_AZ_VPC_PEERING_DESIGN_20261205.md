# Moana X48/X24 same-AZ VPC-peering path: zero-data-transfer design

**Date:** 2026-12-05  
**Status:** topology finding and proposed admission extension; no AWS networking changes, no route verification, and no worker dispatch performed.

## 1. Observed instance identities

IMDSv2 supplied the following instance metadata:

| Role | Region | AZ ID | VPC relationship |
|---|---|---|---|
| X48 | `us-east-2` | `use2-az2` | Coordinator VPC |
| X24-01 | `us-east-2` | `use2-az2` | Worker VPC |
| X24-02 | `us-east-2` | `use2-az2` | Same worker VPC as X24-01 |
| X24-03 | `us-east-2` | `use2-az2` | Same worker VPC as X24-01 |

The metadata confirms that the three currently reachable X24 workers share one VPC and AZ ID. X48 is in a different VPC but the same AZ ID. A fourth X24 slot is not currently represented by an online Desktop Commander device. Exact instance IDs, private addresses and VPC identifiers are intentionally omitted from this public research note.
## 2. Pricing consequence

AWS's official VPC peering documentation states that data transfer over a VPC peering connection that stays within one Availability Zone is free, including between different accounts. Cross-AZ and inter-Region peering traffic is chargeable. See:

- https://docs.aws.amazon.com/vpc/latest/peering/
- https://aws.amazon.com/vpc/pricing/

The correct identity for same-AZ comparison is the AZ ID (here, `use2-az2`), not merely the AZ name. AZ names can map differently between accounts.

Therefore, a **direct, active, same-AZ VPC peering path** between the observed X48 and X24 VPCs is a plausible way to keep bulk worker↔hub transfer on private addresses without AWS VPC-peering data-transfer charges. This is a billing design option, not evidence that such a peering connection already exists.

## 3. Evidence still missing

The inspected hosts had no AWS CLI, and the X48 boto3 read-only query could not locate AWS credentials. Consequently this session did not establish:

- an active peering connection ID and requester/accepter state;
- non-overlapping VPC CIDRs;
- both route-table entries pointing directly to the peering connection;
- security-group and network-ACL reachability;
- absence of a more-specific route through Transit Gateway, NAT, an internet gateway, VPN, or another appliance;
- actual billing-account and AZ-ID alignment for all future workers.

No route or peering changes were made.

## 4. Proposed Moana admission extension

The current Moana preflight is deliberately fail-closed and requires same-VPC workers. Do not weaken it by accepting a worker's self-reported `same_az=true` flag.

A future version may admit either:

1. `same-vpc-private`: both nodes share a VPC and communicate directly on RFC1918 addresses; or
2. `same-az-vpc-peering-private`: distinct VPC IDs, same authenticated AZ ID, and a verified active peering connection.

For the second path, require an independently authenticated route receipt containing:

- both exact VPC IDs and the active peering connection ID;
- hub and worker AZ IDs, equal byte-for-byte;
- both source and destination route-table IDs and direct peer-target route entries;
- non-overlapping VPC CIDRs and destination-address containment checks;
- bidirectional private IPv4 reachability;
- explicit denial of NAT, internet gateway, Transit Gateway, public-IP fallback, VPN, cross-AZ and cross-Region paths;
- security-group/NACL evidence for the exact transfer ports;
- a content digest and signature bound to the instance identities and observation time.

The X48 trusted control plane must independently authenticate the receipt against AWS APIs, recheck current route tables and peering state, verify AZ IDs, and then acquire the normal fenced worker lease. A manifest hash or worker assertion alone is not proof. Keep `dispatch_permitted=false` in the untrusted preflight module.

## 5. Resource and execution policy

- Keep X48 as the only normal GitHub publisher.
- Keep each X24 on a dedicated worktree and one leased job maximum.
- Transfer small task manifests and checksums first; bulk artifacts only after the route is independently verified.
- Maintain conservative CPU/memory admission. Current X48 and X24-24 loads are too high for new heavy numerical searches.
- Python remains appropriate for orchestration and exact-arithmetic checks. Do not convert to Zig unless profiling demonstrates a CPU-bound hot loop. The existing Zig runtime is a user-space lifecycle scaffold, not a deployed OS kernel or dynamic loader.

## 6. Disposition

The observed same-AZ-ID layout makes VPC peering a credible zero-data-transfer design for X48↔X24 traffic. It does **not** establish that peering is configured or that the route is active. Until AWS route evidence is available, all X24 slots remain unadmitted for X48 coordination. No worker was dispatched by this change.
