# NS-03 — Lean release-manifest and theorem-target audit

**Date:** 2026-12-06 UTC
**Canonical repository:** `MatthewUtzig/navier-stokes`
**Base commit:** `22e44b1e466b6fba99272362ccde552797d01bff`
**Task:** NS-03 — audit Lean theorem correspondence, axioms, and reproducibility

## Scope

This is a static source/manifest audit of the Lean package. It is not a Lean build, a Comparator execution, an axiom-kernel result, or an independent proof of the Navier–Stokes claim.

The audit was deliberately kept read-only against the existing research checkout. It used an isolated, no-checkout worktree based on the exact GitHub `main` SHA resolved at the start of the task.

## Findings

The new checker, `research/check_lean_release_manifest.py`, verified the following against the base commit:

- Six comparator JSON manifests are present and parse without duplicate JSON keys.
- The six manifests cover 19 fully qualified theorem targets.
- All 19 comparator theorem targets are included in `lean/scripts/PrintAxioms.lean`.
- The challenge-side theorem declarations are found in the transitive import closure of each comparator's declared challenge module. This matters because, for example, `ExtendedCoerciveChallenge` imports `ExtendedCertificateChallenge`, which imports `CoerciveChallenge`, which imports `CertificateChallenge`; several comparator targets are declared in those imported modules rather than the top-level comparator module itself.
- Each comparator theorem target has a corresponding theorem/lemma declaration in the proof source set (`lean/Solution.lean` or `lean/Breakdown/`).
- All six comparator manifests use exactly the permitted axiom names `propext`, `Quot.sound`, and `Classical.choice`, and set `enable_nanoda` to `false`.
- `lean/scripts/PrintAxioms.lean` contains 27 unique targets. Eight are not paired with comparator manifests: five helper/normalization declarations and three certificate-to-breakdown corollaries. `lean/NOTICE` describes these as auxiliary facts and consequences; their presence in the print script is useful, but this static audit does not establish their actual compiled axiom sets.
- `lean/lean-toolchain` pins Lean `v4.33.1`; `lean/lakefile.toml` pins Mathlib to commit `0df444a360eaa60ab8c11dca51a86af692955474`; the README version agrees with the toolchain.
- A source scan of `lean/Solution.lean` and `lean/Breakdown/` found no `sorry`, `admit`, `axiom`, or `native_decide` tokens. The scan intentionally excludes the challenge statement files, which contain open proof placeholders by design.

## Reproduction

From the root of a checkout of the canonical repository:

```bash
python3 -B research/check_lean_release_manifest.py --repo . --revision HEAD
python3 -B -m unittest -v research.test_lean_release_manifest
```

The checker reads the specified Git revision from the object database, so its result is tied to the commit SHA rather than uncommitted working-tree edits.

## Important limitations

1. The checker validates source/manifest consistency only. It does not compile Lean, run the comparator, execute `#print axioms`, or establish that the actual compiled theorem axiom sets equal the JSON whitelist.
2. No clean `lake build` was run in this task. X48 already had concurrent Git and Lean jobs and elevated I/O pressure; adding a full build would risk overloading the integration hub.
3. The certificate-to-profile implication remains uninstantiated by concrete Appendix B data. The formal cell-system theorem is conditional on `CellSystemCondition`; no such data are supplied by this package.
4. The upstream repository's public Releases page still reports no releases: https://github.com/tristanbuckmaster/navier-stokes/releases . The certificate bytes and complete interval-verifier run therefore remain unavailable from that release channel at this audit.
5. This audit does not validate the mathematical hypotheses of the paper's profile construction, the smoothness/decay upgrade, or the reconstruction to smooth finite-energy initial data.

## Next decisive steps

1. Obtain the exact certificate bytes and complete manifest; verify the paper-reported SHA-256 independently.
2. Reproduce the interval verifier from pinned dependencies and replay every Appendix B predicate, including negative mutations.
3. On a resource-admitted build host, run a clean Lean dependency resolution/build at the pinned toolchain, execute every comparator, and record the actual output of `PrintAxioms.lean`.
4. Reconcile the paper, Lean, and certificate statements field by field before treating the formal conditional theorem as instantiated.

**Evidence classification:** static reproducibility preflight only; no R4 or R5 claim. This contribution does not establish Navier–Stokes blow-up.
