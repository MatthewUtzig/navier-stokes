# Static soundness audit: supplementary Navier–Stokes certificate verifier

**Date:** 2026-12-05
**Scope:** Public third-party repository `JCMax1A1/ns-cert-verifier`, not the Buckmaster–Alpöge paper, their private certificate, or their Lean development.

Sources:
- Verifier: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py
- Schema: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/schema.json
- Paper: https://github.com/tristanbuckmaster/navier-stokes
- Arb semantics: https://python-flint.readthedocs.io/en/stable/arb.html

## Executive result

The public verifier is an exploratory scaffold, not a complete independent checker for Appendix B. Static inspection finds arithmetic predicates that can accept false interval claims, plus several certificate obligations that are only checked by field presence or trusted Boolean values.

**Do not infer that the authors' construction is false.** The authors' numerical certificate is not present in the public repository, and this audit concerns a separate third-party verifier. The result is that this verifier cannot presently be treated as independent certification of the missing certificate.

## 1. Arithmetic soundness findings

### 1.1 Float-based equality is not exact

The verifier's `Iv.__eq__` converts both Arb endpoints to Python `float`. This discards arbitrary precision and the Arb radius. Distinct values can therefore compare equal after binary64 rounding.

Exact rational counterexample:
`1` and `10000000000000001/10000000000000000` are distinct, but both convert to the same binary64 value, `1.0`.

The equality check used for a certificate identity such as `w == w_star` must not be implemented by float conversion. Require canonical exact rational equality, or a proof that both Arb values are exact singleton values and equal.

### 1.2 `__ne__ = not __eq__` is invalid for interval values

For an interval, failure to prove equality is not proof of inequality. The current `Iv.__ne__` negates the float-based equality result.

Adversarial ball: `0.1 +/- 0.2`, which contains zero. Its midpoint is nonzero, so midpoint-based equality against zero is false and the wrapper's `!= 0` becomes true. This can incorrectly satisfy a required nonzero condition such as `d_j != 0`.

A sound nonzero predicate must prove the entire ball excludes zero (for example, its certified lower bound is positive or its certified upper bound is negative).### 1.3 Python `min`/`max` do not compute a hull of overlapping Arb balls

The verifier's `Iv.__mul__` forms four Arb products and calls Python `min(c)` and `max(c)`. Arb comparisons are certainty comparisons: overlapping balls need not be ordered. Python's built-in extrema therefore do not construct a rigorous hull when the candidates overlap.

Exact rational reference counterexample:
- lower-endpoint ball: ([0.9,1.1]);
- upper-endpoint ball: ([0.95,1.15]);
- use the same interval for both factors.

All four product balls overlap. The partial-order `min` and `max` can both retain the first product ball, whose upper endpoint is (1.21). The true product range reaches
[
1.15^2=1.3225.
]
Consequently the flawed wrapper can certify `product <= 1.25`, although the exact upper bound exceeds (1.25).

Python-FLINT exposes Arb `.min()` and `.max()` operations that return balls enclosing the pointwise minimum and maximum, including overlapping inputs. Alternatively, extract outward-rounded lower/upper bounds and form a hull. Never use Python's partial-order `min`/`max` on Arb balls.

## 2. Appendix B coverage audit

| Paper obligation | Public verifier implementation | Gap |
|---|---|---|
| B.1 exact symmetry group/action | Checks generator type labels and `kappa` | Does not verify matrices, group relations, or field transformation |
| B.1 field representation | Checks required field names | Does not check harmonic expansions, piecewise-polynomial coefficients, divergence-free identity, or join regularity |
| B.2 multiplier inequality | Checks positivity of supplied `M` / `multiplier_min` | Does not recompute the multiplier or prove the stated operator inequality |
| B.3 cell bounds | Checks local `lo <= value <= hi` | Does not establish that cells cover the required domain or that the partition data are valid |
| B.3 tree/matrix condition | Checks that `N_matrix` exists | Does not validate matrix entries, tree structure, or the required matrix inequality |
| B.4 norm/adjoint bounds | Checks selected supplied inequalities | Depends on the arithmetic wrapper and supplied norm data |
| B.4 (V) invertibility | Trusts `V_invertible: true` | Does not inspect (V), compute a determinant, or verify an inverse witness |
| B.4 nonzero/sign conditions | Uses `Iv.__ne__` and supplied values | Nonzero test is not sound for interval uncertainty |

The structural path checks required top-level keys; the source does not perform full JSON-Schema validation. A JSON schema file existing beside the verifier does not mean it is being applied.

## 3. A checkable replacement for the (V)-invertibility Boolean

Replace a trusted `V_invertible` flag with an approximate-inverse witness.

For a square matrix (V), provide a rational matrix (R), form
[
E=I-RV,
]
and verify exactly that
[
|E|_infty<1.
]
Then (RV=I-E) is invertible by the Neumann series. Since (V) is square, (V) is invertible, and
[
|V^{-1}|_infty
leq rac{|R|_infty}{1-|E|_infty}.
]

A reference implementation with exact rational arithmetic and tests is in `verify_matrix_inverse_witness.py`. For interval-valued (V), compute (E) with Arb and use outward upper bounds for each row sum; accept only if the resulting upper bound is strictly below one.

## 4. Required remediation before independent certification

1. Replace float-based equality with exact rational identity checks or exact-singleton Arb checks.
2. Implement nonzero as a certified exclusion-from-zero predicate, not logical negation of equality.
3. Replace Python extrema over Arb balls with Arb `.min()`/`.max()` or outward endpoint hulls.
4. Reject unknown norm tags and malformed nested fields.
5. Apply the JSON schema and then validate all mathematical invariants not expressible in the schema.
6. Verify the exact symmetry matrices and their action on the profile coefficients.
7. Check polynomial join derivatives at every plane interface at the orders required by Appendix B.
8. Recompute the multiplier inequality, cell coverage, tree matrix inequalities, and (V)-invertibility from certificate data.
9. Require the actual certificate, its expected hash, a reproducible interval run, and a formal theorem matching the paper.

## 5. Verification status and limitations

- Static source inspection: completed for the public verifier's `Iv` arithmetic and B.1–B.4 check functions.
- Exact rational wrapper model: four adversarial tests pass in `check_ns_cert_verifier_wrapper_counterexamples.py`.
- Exact rational inverse-witness prototype: tests in `verify_matrix_inverse_witness.py`.
- Actual Python-FLINT execution: **not run**; python-flint is not installed on the inspected x24-24 host.
- Actual certificate: unavailable in the public repository.
- Author's Lean package and original proof: not invalidated by this third-party audit.

## Next obligation

Obtain the released certificate and test the corrected arithmetic against the actual input schema. Until then, classify this as a **static verifier soundness audit with exact rational counterexamples**, not as a verdict on the unforced blowup claim.
