# Master session: B.39–B.41 certificate bridge and Moana reservation guard
2026-12-05 UTC; research begun around 20:53. Checkpoint at 21:50:57 UTC.
Status: conditional mathematical results and executable reference verifiers; NOT a verified Navier–Stokes blow-up.

## Integrated changes
All eleven merges below were checked with git merge-base --is-ancestor against the remote main snapshot eb2f6ccaf0a9dea9f45a06879845bd3f053fcdf5, at 21:50:57 UTC.

| PR | Merge SHA | Distinct new tests | Result |
| --- | --- | ---: | --- |
| #572 | e1ff9744034a2d00000ee3effabebfa5c1ebd6fb | 8 | Selected-column exterior Gram |
| #581 | 8edd0983db3cc818bbb30a4016fbfb48dd2e7c4b | 7 | Signed interval LDL |
| #593 | bde226988b4512e8942e375c031a5dd380e0ae42 | 7 | Basis-free terminal metric |
| #607 | 211b1e06910412fcb5081abbe782993ba46193f5 | 15 | Moana epoch-bound reservation proposal gate |
| #620 | 83effeb58b9eaf15c5abdc89d13a7e5ec26e46e9 | 7 | Automatic quantitative terminal slack |
| #634 | c4a75883c1b354619828915245a653bd13a98a85 | 11 | Joint real interval tree |
| #642 | 72cebcffddfbdccbb4154431dc5bcbef7bd42034 | 9 | Retained positive gains and full metric |
| #656 | 72047b807f7d265ba3e268fd249e9df2bacf89a8 | 9 | Complex node and exact dyadic realification |
| #661 | 4c83771d88b9e7a5fcf89e4441ff8183ab8e2e6d | 8 | Hybrid tree with injective projection IDs |
| #671 | f06de6c8ed95b66e7d36509a7de0d8af3cc9aed7 | 7 | Source-shaped leaf recipe |
| #682 | ac2d60d55cc6d3647ad5814ba5466ffa1af0812c | 8 | Exact local Gram compression and candidate literal count |

## Reproduction
Extract the following modules and their local imports from research/ at 5e27bed726de3e1cdbf9c9610e72e48d53d37770 into a fresh directory. That research head contains all eleven improvements (not all unrelated concurrent main changes). Run:

    nice -n 19 python3 -B -m unittest check_b41_selected_column_gram check_b41_selected_column_signed_ldl check_b41_basis_free_terminal_metric check_b41_automatic_terminal_slack test_b39_b40_b41_interval_tree test_b41_full_metric test_b39_b40_complex_node test_b39_b40_hybrid_tree test_b39_source_leaf_inventory test_b41_local_gram_compression test_moana_reservation_gate

Include check_b41_exterior_moment.py and the check_*.py modules imported by the test_*.py modules. The combined fresh committed-blob replay passed 96 tests in 0.770 s with one low-priority Python process. All 18 extracted files passed SHA-256 readback checks. Synthetic fixtures and independently calculated exact rational comparisons, not the upstream numerical certificate. No claim of full CI, independent code review, or Lean replay. PRs were merged with an exact-head check and explicit isolated-index commits; other worktrees/dirty files were not incorporated. No hot CPU path demonstrated; Zig or custom assembly is not justified by this benchmark.

## Proof dependency and next research
- The selected-column residual and signed LDL routes produce a quantitative positive subspace under verified matrix hypotheses. The terminal metric uses the affine graph and gauge assumptions. The joint tree, complex node, hybrid projection inventory and source leaf recipe connect more of these hypotheses to source-shaped input.
- The source-shaped format is not evidence of authentic upstream field values, leaf equality, global projection equality, or the PDE assumptions. Obtain the original numerical certificate and interval-computation sources/logs with provenance and hashes; map every source field, leaf, and node to its formal declaration; independently replay the enclosures.
- Existing formal literal column count and stronger spectral positivity are distinct. The exact local Gram compression gives a candidate reparameterized tree for which the literal count may hold while preserving the real-node quadratic penalties and the required complex projections. Construct and verify the corresponding Lean object and proof transport, or separately prove a generalized positive-index theorem. Relevant files include lean/CellLayerChallenge.lean and lean/Breakdown/CertCell/AssemblyTreeState.lean, CertPivotCount.lean, CertTerminalTest.lean, CertificateStatements.lean. Other CellSystemCondition obligations remain.
- Do not label this as a blow-up proof. Require authentic source mapping, all interval conditions, formal theorem dependencies, and the actual unforced PDE conclusion before changing proof status.

## Moana Kernel / fleet handoff
- Physical X48: i8g.48xlarge (192 logical CPUs). The scratch integration host used for these commits is actually i4g.16xlarge (64 CPUs), not physical X48; correction to earlier host labels. Two visible physical m8gd.24xlarge ARM64 workers (96 CPUs each) were identified. Another visible r8gd.16xlarge (64 CPUs) is not a third X24. Four authenticated physical X24 identities have not been established.
- The Moana gate validates a candidate reservation against externally authenticated, short-lived epoch/revision/manifest evidence, counts reserved/running/draining work, and proposes CAS preconditions only. It never authorizes dispatch. Actual atomic coordinator CAS, signed fenced leases, resource checks, full roster, and existing admission approvals are still required.
- Passive storage evidence on physical X48 showed approximately 25 GiB free on a 30 GiB root filesystem and 712 GiB available on /srv/x48. Visible X24 roots had only approximately 2.7 and 5.3 GiB free. Respect applicable pinned thresholds and do not substitute development devices for approved workers.
- The private-address route evidence alone does not establish an approved VPC path or zero cost. Cross-VPC peering/TGW, same-AZ placement, absence of NAT/public fallback, actual route and application attestations, and cost approval require verification. No cross-instance artifact transfer, worker job dispatch, fleet policy relaxation, or deployment was performed.
- No callable subagent-spawning endpoint was exposed in the session. Work was carried out directly with low-priority single-process validation on the integration scratch host.
- Keep research branches distinct. Next mathematical lane: authentic certificate provenance plus Lean proof transport for the exact local Gram candidate. Next engineering lane: authenticated physical roster and atomic reservation coordinator on physical X48, only after existing admission conditions are met. Prototype Python first; move measured bottlenecks to bounded, versioned Zig/Python ABI kernels only after differential exactness and resource validation.


Physical X48 read-only follow-up at 21:52:08 UTC: /srv/x48 reported 718 GiB available; root remained at 25 GiB free. The known staging root exists, but a canonical Git checkout was not found at the limited candidate locations inspected. No files were written to physical X48 and no physical-hub checkout synchronization is claimed.
