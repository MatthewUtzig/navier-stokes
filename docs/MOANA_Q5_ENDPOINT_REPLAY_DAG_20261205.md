# Moana Q5 endpoint replay DAG — 2026-12-05

Mode: plan and read-only coordination only. Dispatch status: HOLD; zero X24 workers verified eligible.

## Research state

The Q5 coefficient refinement is merged into AvenueCo/nat-navier-stokes-no-29, branch research/q5-circulation-enstrophy-action-20261205, source commit 219aed347065a3680e1d2ca5cae7eda6405838e6. The valid physical stock remains C_z = integral x*z^2*zeta. The invalid global transfer integral x*z^2*zeta^4 <= C_z/(3e) is rejected. The valid local radial estimate in the Q5 action proof is retained.

The directed source coefficient is 1,397,689,981. The 180-cell continuation and terminal Picone/action replay have not been rerun with this value. The previous action receipt has a negative terminal action at t=0.059670. No blow-up theorem is established.

## Bounded task DAG

- Q5-01 / x24-01: update the action replay coefficient and directed constants; rerun all 180 cells and matched terminal faces. Budget: 1 CPU, 1 I/O, 8 GiB RAM, 600 CPU-seconds, 900 wall-seconds, 64 MiB output. Blocked until full signed roster identity and fresh COMPUTE admission.
- Q5-02 / x24-02: read-only independent review of scalar ODE comparison, logarithm inequality, local radial bathtub estimate and terminal Picone sign.
- Q5-03 / x24-i8g: read-only source-pin, action-input and result/advance lineage audit.
- Q5-04 / x24-original: signed roster, enrollment, queue, route and policy evidence; no research compute.
- Q5-05 / X48: integrate exact matched-face receipts and prepare the next research PR; coordination only.

The four roles are pinned and are not inferred from IP or hostname: x24-01 conditional compute (at most one CPU), x24-02 observer only, x24-i8g repository observation only, x24-original control-plane witness only.

## Admission and sync

The live admission refresh found no X24 worker eligible. The three reachable private-IP candidates were not reconciled to the four logical identities; one host had a coordinator CA certificate but no worker enrollment. X48 is a coordination candidate, not an X24 worker. The Moana runtime and authenticated Kūkülü providers were not available on the X48 PATH.

The direct-VPC preflight found X48 and the X24 endpoints in different VPCs and no provider-authoritative route targets. Do not transfer artifacts between hosts until signed VPC, subnet, AZ, route-table and cost-policy evidence is verified in both directions. No public fallback or direct SSH fan-out. Until then, GitHub is the canonical shared record; do not copy large artifacts between instances.

Every future compute manifest must bind an immutable source commit and per-file SHA-256/byte-count manifest; exact logical worker ID; CPU/I/O/memory/scratch/wall/output budgets; fresh identity, Kūkülü admission, route proof and resource telemetry; atomic fenced claim; and content-addressed result receipt. Missing or stale identity/evidence means HOLD.

Current X24C root usage is above the 90% ceiling and a Git index-pack process was observed at 100% CPU. X24A also had heavy concurrent Gradle/Git work. Do not add jobs, kill another agent's process, or start a broad scan. X48 had high concurrent I/O pressure; keep it coordination-only.

## CPU and implementation policy

Do not convert Python to Zig or add custom assembly merely because a host has busy processes. First profile the admitted one-slot replay and identify a measured Python hot loop. If justified, create a separately tested Zig plugin behind the stable interface; do not replace the live runtime or patch executable memory. The Moana Kernel remains a user-space plugin architecture proposal, not an OS kernel.

The tool catalogue exposed no separate subagent-spawn endpoint. This DAG records distinct review/compute roles for the authenticated Moana dispatcher; it does not pretend that agents have been launched.

## Next mathematical acceptance criteria

1. Recompute the Q5 action receipt using D=1,397,689,981, preserving the original kinetic anchor, time cells, matched faces, pressure/cutoff premises and negative controls.
2. Compare exact terminal m-lower, Picone lower, required future weighted source and source-action lower at every prior face and at 0.059670.
3. If the terminal lower remains negative, quantify the residual future-source deficit and isolate the first inequality preventing closure. Do not extend the clock by extrapolating a numerical trend.
4. Require an independent observer to verify the source pin and exact stock used by every bound.
5. Only a strictly positive, source-pinned terminal inequality under the stated PDE hypotheses can advance the conditional blow-up argument; a numerical run or coefficient improvement alone cannot.

The parallel P=NP track remains separate. No proved complexity-theoretic implication to Navier–Stokes blow-up has been identified; do not use it as a premise.
