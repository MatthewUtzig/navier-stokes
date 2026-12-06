# Session checkpoint — 2026-12-06 Navier–Stokes research continuation

## Coordinator and repository
- Coordinator: gary-i8g48 (x48), online.
- Working tree: this x48 worktree, branch `research/critical-5d-duhamel-endpoint-20261206`.
- Published commit: `9b6022ff` — `research: certify 5D Duhamel endpoint obstruction`.
- Pushed successfully to `origin` branch `research/critical-5d-duhamel-endpoint-20261206`.
- No merge to main and no PR creation performed in this session.

## Mathematical result
Added:
- `research/CRITICAL_5D_DUHAME_ENDPOINT_BOUNDARY_20261206.md`
- `research/check_critical_5d_duhamel_endpoint.py`

The exact heat-semigroup derivative exponent in dimension five is
\[
\gamma=\frac12+\frac52\left(\frac1p-\frac1q\right).
\]
For source exponent p=5/2 and target q=5, gamma=1, so the free-heat absolute-value Duhamel kernel is (t-s)^(-1), not locally integrable. Neighboring targets q=4 and q=6 give 7/8 and 13/12 respectively. Exact-rational regression passed all three cases.

Interpretation: this blocks one naive endpoint proof route. It does not show the target estimate is false along Navier–Stokes trajectories and does not prove or disprove blow-up. A repair must use a proved cancellation, time regularity, frequency localization, or coupled transport-diffusion estimate.

## Fleet and Moana gate
- Live inventory: x48 and several candidate x24 endpoints online.
- The four canonical x24 worker identities are not all online/confirmed.
- lanai2 has no worker wrapper/config/token/mount in the checks performed.
- One candidate x24 showed only a coordinator CA certificate, not a worker enrollment.
- Other candidate endpoints have not passed live Kūkulu admission checks.
- No worker dispatch, build, cross-host data transfer, or Moana policy mutation was performed.
- Existing prior fleet audit reports Moana fail-closed admission due missing authenticated roster, signed policy/heartbeat/telemetry, VPC/AZ route attestations, and scheduler lease. Revalidate before any dispatch.
- No LLM sub-agent spawning interface is exposed by the available Remote Desktop Commander actions.

## Repository safety
- The separate x48 `ns-canonical-main-20261206` worktree reports 381,114 deleted tracked paths. It was not modified, reset, cleaned, or used for publication.
- Work was isolated in the clean `ns-master-audit-20261205` worktree.
- No unrelated files were staged.
- Tests: `python3 research/check_critical_5d_duhamel_endpoint.py` PASS; `git diff --check` PASS before commit.

## Next steps
1. Obtain and independently verify the Alpöge–Buckmaster numerical certificate and rebuild the pinned Lean project.
2. Derive a trajectory-valid cancellation or mixed-norm estimate that improves the critical Duhamel endpoint.
3. Reconcile all four x24 identities and Kūkulu worker admission before dispatch.
4. Update Moana only after reviewing its current admission contracts and obtaining an authorized coordination lease.
5. Continue in isolated x48 worktrees; do not touch the mass-deletion canonical worktree without diagnosing its sparse/index state.
