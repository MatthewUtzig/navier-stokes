# Master Navier–Stokes research prompt

## Primary objective

Establish a rigorous finite-time blow-up result for the unforced three-dimensional incompressible Navier–Stokes equations from smooth, divergence-free, finite-energy initial data. The final result must identify an actual solution and prove finite-time breakdown. The global regularity problem must be treated as unresolved until every proof obligation is closed and independently reproduced.

## Integration model

This chat is the master coordination point. All research branch chats contribute to the canonical repository:

https://github.com/MatthewUtzig/navier-stokes

X48 is the integration hub. X24 machines are workers only under signed identity, pinned roles, private-route attestation, fenced task leases, and fail-closed resource admission. No cross-node artifact transfer is permitted without an attested private VPC route.

## Main proof routes

### Route A — Alpöge–Buckmaster certificate and formalization

Priority P0. The paper's numerical certificate is a required artifact. The published SHA-256 recorded by the verifier audit is:

3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5

The certificate was not present in the inspected upstream repository or its GitHub releases at the last audit. Continue to verify release status. Audit every Appendix B predicate, interval-arithmetic soundness, endpoint ordering, join regularity, and correspondence with the formal theorem. Do not substitute a regression test for the missing certificate.

### Route B — DSS profile construction and stability

Priority P0. Separate the existence of a nonzero exact profile from formal coefficient recursions, pressure reconstruction, cutoff estimates, Floquet spectrum, stable-manifold construction, and finite-energy initial-data reconstruction. A conditional profile lemma is not an actual PDE blow-up solution.

### Route C — Q2/Q4/Q5 dynamic mechanisms

Priority P1, with potentially useful independent closure routes. Continue pressure duality, localized strain budgets, moment interpolation, moving-core mass, Riccati/Fisher estimates, and sign-persistence analysis. Every branch must identify which PDE evolution estimate closes the next implication. Geometric interpolation alone is not a blow-up proof.

### Infrastructure — Moana Kernel

Priority P0 for safe distributed research, but never a substitute for mathematical proof. Keep X48 as the integration hub, use pinned heterogeneous X24 roles, and fail closed on missing identity, route, lease, task-manifest, or resource evidence. The runtime should support Python prototyping and validated Zig kernels through a versioned ABI.

## Branch-chat contract

Each branch chat must:

1. Claim one unique task ID from research/TASK_LEDGER.json.
2. Refresh remote main and inspect open PRs before starting.
3. Use an isolated worktree and branch named research/NS-XX-short-topic-YYYYMMDD.
4. Produce a precise theorem, proof, dependency map, validation, evidence level, and limitations.
5. Commit and push its work to the canonical repository, then open a PR against main.
6. Never merge its own result solely because tests pass; the master integration process reviews the exact head and proof dependencies.
7. Report the commit SHA, PR URL, test output, unresolved gaps, and next obligation to this master chat.

## Completion standard

A final blow-up claim requires all of the following: admissible smooth finite-energy initial data; a rigorously constructed solution on its maximal interval; proof that the interval is finite; proof of breakdown of the required regularity criterion; and independent reproduction of the complete argument. No single conditional lemma or numerical certificate alone satisfies this standard.
