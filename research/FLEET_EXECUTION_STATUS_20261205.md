# Fleet execution status — 2026-12-05 07:50 UTC

## Topology observed

- Hub candidate `ip-10-75-48-125` (x48 role by private address): online, Linux ARM64, 64 CPUs visible to the container. `/home/ubuntu/navier-stokes` is the active Git clone. No `moana-fleet` or `kukulu-fleet` command/wrapper or corresponding `~/.config/*-fleet` worker configuration was found on this host.
- Worker `ip-10-74-16-123`: online, Linux ARM64, 64 CPUs. No Moana/Kukulu command or worker configuration found.
- Worker `ip-10-74-16-24`: online, Linux ARM64, 96 CPUs. No Moana/Kukulu command or worker configuration found. A Python process was observed near 100% CPU during the read-only inspection; it was not interrupted.
- Worker `ip-10-74-16-152`: online, Linux ARM64, 96 CPUs. Pinned Kukulu and Moana release files exist under `~/.local/lib`, with wrappers under `~/.local/bin`. However `~/.config/kukulu-fleet/worker.json` is absent; only `coordinator-ca.crt` is present. `~/.config/moana-fleet/worker.json` is absent. The documented worker client cannot be safely authenticated/admitted without the missing config.

## Resource and safety observations

- x48 load average was 22.09 at 07:50 UTC with numerous Git processes consuming CPU concurrently. No extra high-cost computation was launched.
- x24-152 load average was 12.97; multiple Git processes were active. x24-01 was lightly loaded at the sample; x24-02 had an active Python workload. Existing processes were left untouched.
- `zig` was not found on the x48 PATH. The new scaling verifier is small and exact-rational; it is not CPU-bound, so a Zig port would add complexity without benefit.
- No Moana job was submitted, no compilation was started, and no cross-host artifact transfer was attempted. Dispatch must wait for authenticated worker configs and a fresh coordinator admission/CPU offer. This preserves the VPC-only transfer requirement and avoids bypassing Kukulu.

## Next safe steps

1. Restore/confirm the authorized Moana worker config and Kukulu worker identity for each x24 host; do not synthesize credentials or copy coordinator identities between machines.
2. Query fresh authenticated fleet health and eligible CPU offers before staging any job.
3. Stage immutable, content-addressed research manifests on the worker scratch filesystem and use the documented Moana/Kukulu admission/receipt path for VPC-local transfer.
4. Keep the x48 hub as control/aggregation only; distribute bounded jobs to x24 workers once admitted.
5. Recheck current CPU/I/O pressure and active process ownership before adding load.

**Status:** Fleet connectivity verified, execution admission blocked by missing worker credentials/config on the required roster. No process was killed or repurposed.
