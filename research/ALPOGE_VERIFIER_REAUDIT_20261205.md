# Alpöge–Buckmaster certificate-verifier re-audit — 2026-12-05

**Upstream certificate repository:** https://github.com/tristanbuckmaster/navier-stokes
**Verifier repository:** https://github.com/JCMax1A1/ns-cert-verifier
**Verifier revision inspected:** `6a7d031790627cfe888615526d04f6445b752c85`
**Certificate digest printed by the paper:** `3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5`
**Conclusion:** the verifier has improved, but still does not discharge every Appendix B condition and cannot be run on the actual certificate because the certificate remains unreleased.

## 1. Upstream status update

The upstream Navier–Stokes repository remains at `ad53419de079eb8f95f60313473374624a348546`. Its README explicitly states that:
- the certificate data are not in the repository;
- the 128-bit Arb/FLINT interval computation is not included;
- the patched Lean package was not rebuilt when the repository was assembled.

Upstream issues #7, #8, and #9 were still open at this audit. Issue #8 continues to request the hash algorithm, exact byte serialization, complete file list, and independent interval-verifier details. No certificate bytes or complete manifest were found in the current upstream tree.

## 2. What changed in verifier revision 6a7d031

The verifier author addressed the previously reported constructor defect:
- when an Arb-valued lower endpoint was passed with a distinct upper endpoint, the constructor previously discarded the upper endpoint;
- revision `6a7d031` moves the Arb fast path under `hi is None`, preserving a supplied upper endpoint;
- direct non-point tests were added for constructor behavior, addition, multiplication, and square root;
- a mutation-based coverage map now distinguishes checks that reject tested mutations from fields explicitly marked as not covered.

The verifier author reports `pytest -q` passing 30 tests at this revision. That is an upstream-reported result; it was not independently rerun here because python-flint/Arb is not installed in the research environment.

This is a real improvement and supersedes the earlier constructor-specific objection. It does not resolve the remaining findings below.

## 3. Remaining interval-arithmetic soundness questions

### 3.1 Equality still converts Arb values to binary64

In `verify_certificate.py`, `Iv.__eq__` still compares:

```python
float(self.lo) == float(o.lo) and float(self.hi) == float(o.hi)
```

This discards Arb precision. Distinct high-precision enclosures can map to the same binary64 value, so this is not a rigorous interval-equality proof. It is used by the `w == w_star` check in B4.

Required correction: use an explicitly justified exact-equality representation/witness, or a rigorous Arb predicate whose semantics prove the required equality. Mere overlap or equality after binary64 conversion is insufficient.

### 3.2 Multiplication still orders Arb endpoints with Python min/max

`Iv.__mul__` forms four endpoint products and applies Python `min` and `max`. The implementation needs to establish that all comparisons used to choose the hull are decidable and outward-rounded. If Arb comparisons are indeterminate for overlapping balls, the operation must not silently choose an endpoint.

Required correction: use a documented outward-rounded interval hull operation, or prove each comparison is decidable before selecting the endpoint; fail closed otherwise.

### 3.3 Endpoint semantics need to be explicit

The class stores each endpoint as an Arb object, which is itself a ball enclosure. The verifier documentation should state whether `lo` and `hi` are exact points or enclosures of endpoint values, and prove that addition, multiplication, square root, and order predicates preserve the intended outer interval. Tests should cover overlapping endpoint balls and indeterminate comparisons, not only rational point endpoints.

## 4. Remaining coverage limitations

The current verifier's own `test_check_coverage_map` explicitly records known-uncovered fields. Source inspection confirms:

| Check | Current behavior | Missing proof obligation |
|---|---|---|
| B1 symmetry | Checks `kappa >= 3` and presence of two generator labels | Does not verify the group action on all certificate fields |
| B1 field form | Checks seven required field names | Does not validate their mathematical form or relations |
| B2 multiplier | Checks `M > 0` and optional `multiplier_min > 0` | Does not discharge the complete multiplier-density conditions |
| B3 cells | Checks each supplied lower/value/upper interval | Must still prove the supplied cells are complete and correctly mapped |
| B3 tree | Checks that each node has an `N_matrix` key | Does not check matrix dimensions, entries, symmetry, PSD/order inequalities, or tree propagation |
| B4 adjoint | Checks supplied adjoint entries | Empty `adjoint_fields` currently makes the loop vacuous; required count/nonemptiness is not enforced |
| B4 signs/weights | Checks positivity, `w == w_star`, `d_j != 0`, supplied `V_invertible`, and S bounds | `V_invertible` is asserted by input, not derived from matrix data |
| Structural mode | Checks top-level key presence | Presence does not validate nested structure or mathematical conditions |

The verifier's mutation-coverage test documents known gaps; it does not turn those gaps into verified conditions. A test suite can establish that a checker rejects selected mutations while the checker still leaves other hypotheses unchecked.

## 5. Minimum next fixes

1. Remove binary64 conversion from proof-critical interval equality.
2. Specify endpoint semantics and use rigorously outward-rounded interval hull operations.
3. Add tests for overlapping/indeterminate endpoint comparisons, not only non-point rational endpoints.
4. Require nonempty and correctly sized adjoint collections where the theorem requires them.
5. Replace the `V_invertible` input flag with a verified interval determinant or lower singular-value condition.
6. Check tree matrix dimensions, symmetry, PSD/order bounds, and parent/child aggregation.
7. Verify symmetry actions and all B1 field identities, not just labels and names.
8. Map every formal `CellSystemCondition` field to a verifier routine and a certificate field.
9. Add field-specific negative tests for every Appendix B predicate.
10. Run the complete verifier only after the real certificate, manifest, serialization, and pinned Arb/FLINT environment are released.

## 6. Evidence boundary

This re-audit does not refute the Alpöge–Buckmaster construction. It records that one constructor bug was fixed, test coverage was made more transparent, and several interval-arithmetic and coverage obligations remain. No actual certificate was available, no Arb run on the certificate was possible, and no Lean build was performed here.

**Research classification:** upstream preprint claim under independent verification; formal conditional implications exist, but the decisive numerical certificate-to-profile implication remains unreproduced.
