# Full-mode structural-gate omission in the independent certificate verifier

**Audit date:** 2026-12-05  
**Verifier repository:** `JCMax1A1/ns-cert-verifier`  
**Inspected verifier branch:** `fix/iv-ne-python-semantics-ci-20261205`  
**Inspected revision:** `63d175e`  
**Status:** reproduced control-flow defect in the verifier's test-mode execution; no actual Appendix B certificate was available or evaluated.

## Finding

The verifier defines eleven `REQUIRED_KEYS` and a `structural(cert)` routine. The `--structural` path invokes that routine. The `--full` path, however, runs only the eight entries in `CHECKS` and never calls `structural(cert)`.

The required structural keys are:
`residual_norm`, `residual_threshold`, `decay_at_infinity`, `gradient_decay`, `cells`, `layer_decomposition`, `multiplier_density`, `contraction_ratio`, `fixed_point_ball`, `weak_topology_closure`, and `symmetries`.

Several of these are not consumed by any of the eight numerical check functions. Therefore, a full-mode success does not imply that the verifier's own declared structural prerequisites are present.

## Reproduction

Using the verifier's own dummy certificate, remove ten structural keys that are not needed by the eight numerical groups, then call `run(path, "full", True)`. To isolate interval-wrapper control flow without python-flint, import the verifier through its standard-library fake Arb backend (`test_iv_semantics_stdlib.py`).

The observed result was:

```text
PASS: B1 symmetry
PASS: B1 field form
PASS: B2 multiplier
PASS: B3 cell bounds
PASS: B3 tree condition
PASS: B4 norm bounds
PASS: B4 adjoint bounds
PASS: B4 signs weights
FULL_MODE_RESULT_WITH_10_REQUIRED_STRUCTURAL_FIELDS_MISSING= True
```

The omitted keys in this reproduction were:
`residual_norm`, `residual_threshold`, `decay_at_infinity`, `gradient_decay`, `layer_decomposition`, `multiplier_density`, `contraction_ratio`, `fixed_point_ball`, `weak_topology_closure`, and `symmetries`.

This is a deterministic test-mode reproduction with the hash check explicitly skipped and a fake exact-rational interval backend. It is not a run against the published certificate, does not validate python-flint integration, and does not establish that the Alpöge–Buckmaster theorem is false.

## Required correction

1. Run structural validation as a mandatory first gate in both `--structural` and `--full` modes.
2. Make full mode fail closed if any required structural field is absent or has the wrong JSON type.
3. Enforce the declared JSON schema (including nested `cells` and `symmetries` requirements) rather than checking top-level key presence only.
4. Add a regression test that deletes each required field in turn and asserts that full mode rejects the certificate.
5. Keep the structural result separate from the eight mathematical check-group results in the evidence report.

## Scientific significance

This is a verifier coverage defect, not a PDE proof defect. A certificate verifier must not report full success when fields declared structurally mandatory are absent. Correcting this gate is necessary but far from sufficient: matrix/tree conditions, symmetry actions, the asserted `V_invertible` flag, exact certificate provenance, interval-arithmetic soundness, and the complete certificate-to-profile-to-breakdown chain remain separate obligations.

**No unforced blow-up theorem is claimed by this audit.**
