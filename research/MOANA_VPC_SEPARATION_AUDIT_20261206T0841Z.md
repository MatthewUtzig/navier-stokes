# Moana VPC separation and X24 placement audit

**Timestamp:** 2026-12-06 08:41 UTC  
**Method:** IMDSv2 metadata observation plus guest-kernel ip route get; read-only.  
**Related code:** PR #959, research/moana_x24_readonly_mount_cgroup_preflight_v2.py.

## 1. Observed VPC identities

| Node | Private subnet | VPC | Subnet CIDR |
|---|---|---|---|
| X24-24 | subnet-059654462e844468c | vpc-0cab561576fe835b1 | 10.74.16.0/24 |
| X24-123 | subnet-059654462e844468c | vpc-0cab561576fe835b1 | 10.74.16.0/24 |
| X24-152 | subnet-059654462e844468c | vpc-0cab561576fe835b1 | 10.74.16.0/24 |
| X48 | subnet-06edde6670e679177 | vpc-0b7cc71d868be429b | 10.75.48.64/26 |

All three connected X24 machines are in the same VPC and same subnet. X48 is in a different VPC and subnet.

## 2. Guest route observations

- From X24-24, X24-123 and X24-152, routes to peers in 10.74.16.0/24 resolve directly on the local interface.
- From X24-152, ip route get 10.75.48.125 reports via 10.74.16.1, device ens69, source 10.74.16.152.
- This is a cross-VPC destination reached through the X24 subnet gateway, not a same-subnet route.
- The corresponding X48 guest route to an X24 address was not used for any transfer in this audit.

**Important interpretation:** the guest route through the VPC gateway does not identify the AWS route-table target. It cannot distinguish a VPC peering route, Transit Gateway, NAT, or another routed path. No AWS route-table API/console evidence was available from the inspected hosts, and no signed route attestation was present. Therefore this audit does not claim that the path is NAT or public egress; it records that the cross-VPC path is unverified.

## 3. Transfer policy

- X24-to-X24 work can remain inside the observed shared subnet; use only the direct same-subnet route and verify peer identity before any payload transfer.
- Do not send research payloads, repositories, artifacts, checkpoints, or large logs between X24 and X48 until the actual route-table target and private-path properties are independently confirmed.
- Do not infer private routing from RFC1918 addresses alone.
- Require a signed route receipt bound to source/destination VPC, subnet, route-table ID, route target (peering/TGW), security groups/NACLs, and absence of NAT/IGW fallback.
- A route observation from ip route get is unsigned and is not an admission credential.

## 4. Resource blockers remain independent

- X24-152: root/tmp about 8.6 GiB free, but separate /home mount has 0 bytes free; cgroup CPU quota/cpuset unavailable to the observer.
- X24-24: /home has space, but I/O PSI full avg10 was about 57.9% at sample time; root had about 1.5 GiB free.
- X24-123: earlier sample showed root/home essentially full; no compute or write was attempted.
- X48: root about 95% used at initial inspection; local working tree dirty/divergent and left unchanged.

Network compatibility does not override resource admission. No worker dispatch is enabled.

## 5. Evidence boundary

IMDSv2 supplied local VPC/subnet identifiers; guest route lookup supplied the next-hop observation. Neither is a signed cross-account or route-table attestation. The AWS CLI was not installed on the inspected X24-152/X48 hosts, and this session did not query AWS route tables through an alternate credential path.

No X24-to-X48 payload was transferred. No NAT/IGW path was used intentionally. The Moana preflight continues to report dispatch inadmissible until signed worker identity, lease, reservation, resource, and private-route evidence are available.


## 6. X48 reverse-route and mount recheck (08:47 UTC)

The structured v2 preflight was also run on X48 with X24-152 as the peer:

- Local identity again reported VPC vpc-0b7cc71d868be429b, subnet subnet-06edde6670e679177, CIDR 10.75.48.64/26.
- X48 route to 10.74.16.152 resolved via gateway 10.75.48.65 on ens5, source 10.75.48.125; relation was cross_vpc.
- This remains an unsigned guest-route observation; AWS route-table target is unknown.
- X48 root had about 32.6 GB free, but separate /home had only 634,880 bytes free and /dev/shm had 0 free bytes.
- X48 load average was about 32 and I/O PSI full avg10 about 0.9%; cgroup CPU quota/cpuset telemetry remained unavailable.

This strengthens the resource hold: the X48 hub is not a safe build/staging location under its current /home and /dev/shm conditions, despite root free space. No files were written under /home or /dev/shm by this check.
