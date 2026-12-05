# Moana X48 identity and VPC correction — 2026-12-05 11:24 UTC

**Correction to:** MOANA_LIVE_FLEET_RECHECK_20261205T1117Z.md.  
**Reason:** the earlier note mislabeled ip-10-75-48-125 as the X48 candidate. The authoritative X48 continuity notes and live Desktop Commander connection identify gary-i8g48 as the X48 hub.

## Correct host roles

| Host | Correct interpretation | Evidence |
|---|---|---|
| gary-i8g48, OS hostname ip-10-75-48-74 | X48 coordinator/hub | connected device identity; X48 continuity path /srv/x48/home/x48-agent |
| ip-10-75-48-125 | secondary i4g.16xlarge X64 host; not X48 and not an X24 substitute | IMDSv2 reconciliation in the X48 roster audit |
| ip-10-74-16-24 | 96-vCPU m8gd.24xlarge candidate | IMDSv2 roster audit |
| ip-10-74-16-123 | 64-vCPU r8gd.16xlarge candidate | IMDSv2 roster audit |
| ip-10-74-16-152 | 96-vCPU m8gd.24xlarge candidate | IMDSv2 roster audit |
| lanai2 | x86_64 endpoint; canonical X24 identity not established | connected-device and configuration checks |

The three 10.74.16.* endpoints share VPC vpc-0cab561576fe835b1. X48 gary-i8g48 and secondary ip-10-75-48-125 share VPC vpc-0b7cc71d868be429b. The two VPCs are distinct. Same availability zone does not establish private reachability, and no verified peering/Transit Gateway/private route, security-group/NACL authorization, DNS, or transfer-cost receipt is available.

The 10.75.48.125 secondary host must not be treated as an X24 compute worker or as the X48 coordinator merely because it is in the X48 VPC.

## Corrected X48 live observation

At 11:23 UTC, gary-i8g48 reported:
- load average 110.93 / 111.49 / 102.92 on 192 logical CPUs;
- 1.5 TiB RAM, approximately 1.0 TiB available;
- /srv/x48 data filesystem 4.2 TiB total, 2.1 TiB available (51% used);
- root filesystem 17% used.

The X48 v94 audit records I/O PSI above the 10% admission threshold, despite low CPU PSI. Therefore X48 remains coordination-only: no large simulations, builds, or heavy artifact scans. Its data filesystem is not full; the earlier 100%-full /home observation belonged to ip-10-75-48-125, not gary-i8g48.

## Dispatch disposition

Dispatch remains disabled for independent reasons:
1. The four canonical X24 registrations are offline.
2. The three 10.74.16.* candidates are not authenticated as those canonical workers.
3. The X24 candidate VPC is distinct from the X48 VPC.
4. No approved private inter-VPC route and transfer-cost attestation has been verified.
5. Signed worker manifests, Kūkülü worker configurations, persistent scratch receipts, fresh PSI telemetry, and fenced leases are missing.
6. No subagent-spawn endpoint is exposed.

No source checkout, Moana runtime, queue, lease, or network configuration on X48 was changed. This correction is based on read-only continuity documents and host telemetry.
