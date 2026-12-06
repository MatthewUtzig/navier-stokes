# Navier–Stokes research session checkpoint — 2026-12-06 10:22 UTC

## Governing objective

Continue toward finite-time blow-up for the **unforced classical 3D Navier–Stokes equations from smooth finite-energy initial data**. Keep forced constructions, weak-solution nonuniqueness, modified equations, and numerical evidence separately labeled.

## Merged research improvements

| PR | Result | Merge commit |
|---|---|---|
| [#990](https://github.com/MatthewUtzig/navier-stokes/pull/990) | Critical DSS \(r^{-1}\) tail obstruction with only shellwise-small \(L^3\) remainder | a98354fca5b0cc969c21a74f4753d9f00c6c9f0f |
| [#991](https://github.com/MatthewUtzig/navier-stokes/pull/991) | Complete no-log Riesz pressure-gradient tail estimate, including local term and both truncation boundaries | 80c786bfe8feba594ebd0bace97017d9c6c3ce38 |
| [#993](https://github.com/MatthewUtzig/navier-stokes/pull/993) | Corrected Alpöge–Buckmaster paper/Lean correspondence: weak profile still reaches qualitative breakdown through a separate theorem | 960f1fd1a7e256056262ab566b718a1878225eb3 |
| [#995](https://github.com/MatthewUtzig/navier-stokes/pull/995) | Generalized shellwise \(L^3\) obstruction to log-radial leading tails with orthogonal cocycle | a3debb6d4de5fa3b03887e0c6b7d18c5ac23a5ca |

All four are conditional analytical or proof-audit results, not independent certificate verification or a new blow-up proof.

## Active research candidate

- [#997](https://github.com/MatthewUtzig/navier-stokes/pull/997) merged as 19ae8ebd77146de9d52d0c5a1ed3b0c7ff041ed8: the backward DSS profile PDE yields a nonzero log-radial r^-1 leading coefficient with O(r^-3) remainder, and the shellwise obstruction gives a uniform positive L3 mass per distant shell.
- The characteristic calculation is explicit: for Z(s,rho,omega)=e^rho W(s,e^rho omega), the profile PDE gives (partial_s + (1/2)partial_rho)Z=e^rho G. If G=O(e^-3rho), integration along characteristics yields W=r^-1 A(log r-s/2,omega)+O(r^-3).
- The nonvanishing argument uses the finite-energy suitable zero extension in the A=0 case and ESS endpoint regularity, contradicting the profile's uniform gradient lower bound. The result remains conditional on the profile hypotheses and canonical pressure bound; it does not instantiate the numerical certificate.

## Alpöge–Buckmaster certificate verification

Pinned upstream clone:
- Repository: tristanbuckmaster/navier-stokes
- Commit: ad53419de079eb8f95f60313473374624a348546
- Lean toolchain: leanprover/lean4:v4.33.1 (ARM64)
- The formal proof library (Breakdown/ and Solution.lean) has no source matches for sorry, admit, axiom, or native_decide. The root Challenge*.lean files intentionally contain theorem-statement sorry placeholders.
- The Lean certificate theorem remains conditional on an abstract certificate hypothesis. The actual numerical data and the 128-bit Arb/FLINT verifier are external to the formalization.
- The published digest 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5 was not found among files in the inspected public clone, nor in repository-wide GitHub code search.
- The current Clopen registry entry says the certificate will be released soon and records no verification run for this version.

A pinned lake build is running on ip-10-74-16-152 with output at /home/ubuntu/tmp-lean-bootstrap/lean-build.log. At this checkpoint it had built 9,043 of 10,987 targets; this is **in progress**, not a successful completed build. The Lean build is capped to two CPUs because the host was heavily loaded. Root filesystem is full; build and toolchain artifacts are under /home, which had 238 GiB free at the checkpoint.

## Moana fleet and resource controls

- Moana Kernel in infra/moana-kernel remains an admission-only prototype, not the installed runtime.
- Its complete local test suite passed: **36/36**.
- moana, moana-framework, and kukulu-cluster services were inactive in the observed environment.
- The latest inventory does not authenticate four eligible X24 workers, same-VPC/AZ local routing, dedicated scratch mounts, signed telemetry, worker claims, or dispatch authorization.
- No workers were claimed, no jobs dispatched, and no bulk synchronization performed.
- X48 and storage-constrained hosts are not being used for heavy builds. No LLM subagent-spawn interface is implemented by the prototype.

## Next actions

1. Finish the pinned Lean build; capture the exact exit code and all warnings/errors.
2. Run the repository's theorem comparator(s) and scripts/PrintAxioms.lean; record every axiom and any non-kernel dependency.
3. Independently check the weak-profile-to-breakdown theorem chain and its hypotheses.
4. Continue pursuing the missing certificate and exact external interval verifier; verify the published SHA-256 before running it.
5. Review draft #997 with a proof specialist, especially suitability/extension at the blow-up time and the canonical pressure gauge.
6. Keep Moana admission blocked until four authenticated same-VPC X24 workers, scratch mounts, signed telemetry, and scheduler authorization are actually verified.

## Claim discipline

No current checkpoint establishes that the certificate has been instantiated, that the external interval computation has been independently replayed, or that the Clay problem has been officially resolved.