# Moana fleet live recheck — 2026-12-05 20:15 UTC

## Purpose
Reconcile the currently reachable Desktop Commander endpoints against the Moana/Kukulu worker-admission requirements before any Navier–Stokes research dispatch.

## Live device observations
- X48 coordinator registration `gary-i8g48` is online, but this session could not read its filesystem/identity through the available remote shell (commands completed without stdout; /home/ubuntu path resolution returned EACCES). No X48 reservation, tracker, roster, or build-queue state was changed.
- `ip-10-74-16-24` is ARM64, 96 logical CPUs, and has the active research mirror `/home/ubuntu/navier-stokes-active`. Its `~/.config/kukulu-fleet` directory is absent. Treat as an online research host, not an admitted Moana worker.
- `ip-10-74-16-152` is ARM64. Its `~/.config/kukulu-fleet` contains only `coordinator-ca.crt`; `~/.local/state/kukulu` is absent. This is not evidence of worker enrollment or a worker identity.
- `ip-10-74-16-123` is ARM64. Both `~/.config/kukulu-fleet` and `~/.local/state/kukulu` are absent.
- `lanai2` is x86_64. Both `~/.config/kukulu-fleet` and `~/.local/state/kukulu` are absent.
- Canonical registrations `sparking-dev-spare-secondary-x24-02` and `sparking-x24-spares-i8g` were offline in the current device inventory. `sparking-x24-spares` is the separate control-plane registration, not a compute worker.

## Admission conclusion
No endpoint was authenticated against the canonical four-worker roster, no signed worker configuration/heartbeat or fenced lease was verified, and no shared tracker/outbox was established. The presence of a coordinator CA certificate on one endpoint does not establish worker admission. Do not infer worker roles from private IPs, CPU architecture, or Desktop Commander aliases.

**Dispatch remains disabled.** No remote job dispatch, cross-host file transfer, build submission, or worker-role reassignment was performed. This preserves the zero-egress and fail-closed policy until X48 can attest the canonical roster, VPC route and transfer-cost path, fresh telemetry, persistent scratch mount, ABI/kernel digest, and fenced worker leases.

## Moana Kernel status
The checked-in M1 runtime is intentionally a user-space lifecycle/reference implementation. It does not dispatch workers, launch subprocesses, load native modules, or enable runtime execution. The pure admission planner is also not a scheduler. Keep those boundaries intact; do not bypass Kukulu/Moana with direct Cargo/rustc or arbitrary remote shell jobs.

## Research host and publication
- The active x24 research mirror is `/home/ubuntu/navier-stokes-active`, branch `research/divfree-homogeneous-tail-cutoff-audit-20261205`.
- A narrowly scoped mathematical commit was created: `80a9b0f` — `research: sharpen DSS tail cutoff spectral energy bound`.
- Existing unrelated staged/unstaged/untracked work was left untouched.
- Prior session evidence records the GitHub push credential failure and branch divergence. No push or merge to canonical main was attempted.
- Moana kernel regression suite: 41 tests passed.
- The exact DSS cutoff, explicit angular correction, and spectral-envelope checkers passed.
- These checks establish algebraic/localization lemmas only; they do not verify the Alpöge–Buckmaster profile certificate or prove Navier–Stokes blow-up.

## Next gate
1. Restore X48 filesystem/control-plane access and read the canonical reservation and signed roster.
2. Reconcile the four worker IDs against the official board; do not substitute `ip-10-74-16-152` or `ip-10-74-16-123` without attestation.
3. Complete worker enrollment, private-VPC route/handshake, persistent scratch, telemetry, ABI and fenced-lease checks.
4. Reconcile the local research branch with canonical GitHub history and restore authorized write credentials before merge/push.
5. Obtain actual profile coefficients/certificate data; apply the exact angular spectral cutoff formula to those verified data.
