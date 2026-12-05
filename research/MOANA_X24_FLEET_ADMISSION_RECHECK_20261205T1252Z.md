# Moana X24 fleet recheck — 2026-12-05 12:52 UTC

**Decision: fail closed; no Moana/Kūkülü dispatch.** Read-only endpoint observations, not worker enrollment receipts.

## Coordinator
- gary-i8g48 exposes the X48 coordinator filesystem at /srv/x48/home/x48-agent. Observed load was approximately 138–143 on 192 logical CPUs, with existing research, Git and renderer activity. Defer additional large builds.
- ip-10-75-48-125 is a separate connected endpoint with its own /home/ubuntu environment; do not infer its role from its IP alone. Its load was approximately 50–54 with active Git operations.

## Candidate observations
| Endpoint | Architecture | Evidence | Admission |
|---|---|---|---|
| ip-10-74-16-152 | ARM64 | ~/.config/kukulu-fleet contains only coordinator-ca.crt; no worker config/token; /home local NVMe; load ~5. | Not admitted |
| ip-10-74-16-24 | ARM64 | No ~/.config/kukulu-fleet; /home local NVMe; active research/Git processes; load ~7–10. | Not admitted |
| ip-10-74-16-123 | ARM64 | No ~/.config/kukulu-fleet; active Git fetch/pack/prune/maintenance; load ~27–30. | Not admitted |
| lanai2 | x86_64 | No ~/.config/kukulu-fleet; active PostgreSQL/application/database/migration workloads; load ~1. | Not admitted |

These IP endpoints are not authenticated canonical identities for x24-01, x24-02, or x24-i8g. lanai2 remains an unresolved fourth endpoint and differs architecturally from the ARM64 pool. No endpoint has a verified worker token/configuration. The observed /home mounts are local NVMe, not the required persistent scratch evidence.

## Network and scheduler
- Same-VPC membership, route tables, security groups, network ACLs, private DNS, and end-to-end X48↔X24 private handshake were not verified.
- Private addressing is not assumed to mean zero AWS transfer cost.
- No supported live Moana/Kūkülü dispatch or subagent-spawn action was available through this session's tool surface.
- No direct SSH, direct compiler launch, or public-endpoint bulk artifact transfer was substituted for the scheduler.

## Decision and next gates
1. Keep X48 as coordinator/review hub; defer heavy compilation while load remains elevated.
2. Keep all candidates observation-only until canonical identity, signed enrollment, fresh health, persistent scratch, resource admission, and private route checks pass.
3. Never synthesize credentials or copy coordinator certificates as worker identities.
4. After all gates pass, begin with one low-resource smoke task and immutable result receipt; expand only after independent replay.
5. GitHub is for small source changes/review; bulk arrays/checkpoints/logs require a verified private path.
6. Moana Kernel remains a user-space modular runtime with versioned Python/Zig backends, not a self-modifying OS kernel. Promote Zig only after profiling and parity checks.

No worker was dispatched, no enrollment/configuration changed, and no long-running compute was started in this recheck.
