# Navier–Stokes research session handoff — 2026-12-05

## Mathematical progress

- Added a derivative-order trace to `INTERFACE_JUMP_AUDIT_STATUS.md`.
- Confirmed `PieceWeights.wtGrad` is exactly `‖fderiv ℝ f y‖` (`lean/CoerciveChallenge.lean:771`).
- `IsWeightValues` assigns `IsJoinedScalar 0` to epsilon/mu weights and `IsJoinedScalar 2` to strain/vorticity weights (`lean/CellLayerChallenge.lean`, `IsWeightValues`).
- The inspected cell-layer bounds use epsilon/mu weight derivatives through `wtGrad`, i.e. first derivatives. The second-derivative fields `convD`/`convZ` have separate global `ContDiff ℝ 2` assumptions in `ExtendedCoerciveChallenge.lean`.
- This narrows the interface-jump objection for auxiliary weights; it is not a proof of the blow-up theorem and does not replace the paper/certificate audit.

## Git state

- Commit `ed25aa9` adds the derivative-order analysis.
- Merged remote commit `6e91830` (independent verifier coverage audit) and pushed merge commit `af2c95b` to `origin/main` of `MatthewUtzig/navier-stokes`.
- The repository was clean and tracking `origin/main` after the push.

## Verification limitations

- `git diff --check` passed for the documentation change.
- `ns-cert-verifier` tests could not run: `pytest` and `python-flint` are absent from the x48 system Python. `unittest discover` failed at import because tests depend on pytest. No actual certificate bytes are present in the Navier–Stokes repository.
- Do not report the external certificate as verified. The verifier audit in `INDEPENDENT_VERIFIER_AUDIT.md` remains a static audit only.

## Fleet / Moana status

- x48 candidate `ip-10-75-48-125` is online and contains `/home/ubuntu/navier-stokes`, `/home/ubuntu/navier-stokes-upstream`, and `/home/ubuntu/ns-cert-verifier`.
- Online x24 candidates `ip-10-74-16-123` (64 vCPU), `ip-10-74-16-24` (96 vCPU), and `ip-10-74-16-152` (96 vCPU) were reachable.
- `ip-10-74-16-152` has the pinned Kūkülü wrapper, but `kukulu-fleet health` and `workers` fail because `/home/ubuntu/.config/kukulu-fleet/worker.json` is absent. The documented `~/.config/moana-fleet/worker.json` is also absent. The other two x24 candidates showed no Kūkülü/Moana worker config or wrapper.
- The Kūkülü pilot is hash-pinned and should not be bypassed with arbitrary compiler commands or guessed configuration. Restore/confirm the authorized worker configuration and coordinator role before submitting fleet jobs.
- One x24 host and the x48 hub showed unrelated high-CPU/background Git/Python processes during inspection. Do not kill or repurpose them without identifying their owners and task manifests.
- `gary-i8g48` identity/config inspection timed out; `mainpc` is intake-only and does not provide shell execution.

## Next work

1. Restore the correct Moana worker/coordinator configuration on the pinned x24 roster; confirm host identities before dispatch.
2. Obtain the real certificate, exact hash/serialization manifest, and verifier release artifacts.
3. Continue tracing each Appendix B hypothesis to the exact Lean predicate and certificate field.
4. Improve the independent verifier only with Arb-supported outward-rounded operations and tests; avoid unverified interval endpoint comparisons.
5. Run the Lean comparator/build on a properly admitted x24 worker, respecting Moana CPU admission and VPC-only artifact transfer.
6. Keep forced and unforced blow-up claims separate; no result in this handoff establishes an unforced singularity.


## Continuation update — 2026-12-05 07:55 UTC

### Mathematical and repository progress

- Merged PR #1 (`9b258493`): added an exact-rational compact-support interface-jump witness and regression script. The script verifies m=4,6,8 with Fraction arithmetic.
- Merged PR #2 (`ccf9ed7`): extended self-similar derivative/Lp scaling and critical-exponent bookkeeping.
- Merged PR #4 (`727a153`): proved that a nonzero periodic profile with positive critical-norm mass over one similarity period forces divergence of the terminal critical Serrin integral, without requiring a pointwise-in-s lower bound. The p=6, q=4 case is tied to the weak-profile conditions in `lean/Challenge.lean`.
- The shared research fork also now contains the periodic-profile enstrophy balance (merge `d33d76c`) and higher-derivative mixed-norm scaling/regression (merge `2191881`). These are conditional identities and diagnostics, not a completed blow-up proof.
- The canonical fork `main` was fast-forwarded to `2191881` during this continuation. The checkout `/home/ubuntu/navier-stokes-upstream` is the working repository; no upstream `tristanbuckmaster/navier-stokes` source files were changed.

### Validation actually run

On x48, each Python regression was run at low priority pinned to one CPU, followed by byte-compilation and `git diff --check`:

- `research/verify_interface_jump_witness.py` — passed for m=4,6,8.
- `research/check_critical_mixed_norm_scaling.py` — passed.
- `research/check_derivative_mixed_norm_scaling.py` — passed.
- `research/check_periodic_profile_enstrophy_balance.py` — passed for d=2,3,4.
- `research/verify_similarity_chain_rule.py` — passed three manufactured-profile cases.
- `python3 -m py_compile research/*.py` and `git diff --check` — passed.

No full Lean build or external Arb/FLINT certificate replay was run. The certificate is not present in the checkout.

### Fleet / Moana / Kernal

- The live topology audit is recorded in `research/FLEET_EXECUTION_STATUS_20261205.md`.
- x48 has no installed `moana-fleet`/`kukulu-fleet` command, wrapper, or user worker config. x24-01 and x24-02 lack worker config/wrappers. x24-original has pinned release files/wrappers but lacks the required worker configuration; no credentials were synthesized or copied.
- The prior Moana audit records a policy/enrollment mismatch and zero eligible workers. No Moana jobs, compiles, cross-host transfers, or worker process changes were attempted in this continuation. No AI subagent-spawn endpoint was exposed.
- Keep the Moana Kernal as a design roadmap. Exact-rational scripts have not shown a CPU bottleneck; no Zig port or custom assembly is justified. Preserve Python as the reference oracle and require a measured hot loop, deterministic parity tests, signed/hashed artifacts and rollback before any kernel promotion.

### Remaining blockers and next smallest task

1. Restore/confirm the exact authorized worker identity/config and align the enrolled worker policy with the coordinator policy; obtain a fresh authenticated admission snapshot before dispatch.
2. Continue the end-to-end certificate -> Appendix B -> Lean predicates -> profile -> solution audit when the actual certificate, manifest and verifier artifacts are available.
3. Extend the period-averaged profile identities only where the hypotheses and boundary terms are explicitly justified; keep numerical candidates separate from proofs.

This continuation did not run for a full hour. No claim of one-hour execution is made; the fleet admission blocker prevents the requested distributed session, and no background compute was left running.
