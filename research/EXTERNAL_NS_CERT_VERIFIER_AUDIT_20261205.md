# Independent static audit: public Alpöge–Buckmaster certificate verifier

**Audit date:** 2026-12-05
**Target:** [JCMax1A1/ns-cert-verifier](https://github.com/JCMax1A1/ns-cert-verifier), default branch `main`
**Scope:** static review of the public verifier source, schema, conditions map, and tests. This is not an audit of the underlying Alpöge–Buckmaster paper or its unpublished numerical certificate.

## Executive finding

The public verifier is a useful prototype and contains several substantive interval inequalities, but the inspected revision is **not ready to be treated as a complete, sound independent verification of Appendix B**. It has a definite interval-equality soundness bug and several checks that are structural placeholders or trust input flags rather than verifying the required mathematical conditions.

The target paper's certificate was not found in the upstream repository tree. Upstream issue [#8](https://github.com/tristanbuckmaster/navier-stokes/issues/8) remained open when checked on 2026-12-05, and the repository's latest commits were still dated 2026-11-20. The published hash therefore cannot yet be applied to a released certificate.

## 1. Critical interval-equality bug

In `verify_certificate.py`, lines 37–41, `Iv.__eq__` compares interval endpoints after converting them to Python floats:
`float(self.lo) == float(o.lo) and float(self.hi) == float(o.hi)`.

This is not a sound equality test for 128-bit Arb enclosures. It loses precision and can conflate distinct endpoints that round to the same binary64 value.

More seriously, `b4_signs_weights` uses `arb(dj) != 0` at lines 180–185 to certify \(d_j\ne0\). The current `Iv.__ne__` is simply the negation of the float-endpoint equality test. Consequently, an interval such as \([-1,1]\), which contains zero, compares unequal to the point interval \([0,0]\) and is accepted as nonzero. This does not certify the required nonvanishing condition.

A direct reproduction of the predicate gives:
- \([-1,1]\ne[0,0]\): true under the current endpoint-equality logic;
- \([1,1+10^{-20}]=[1,1]\): true under exact arithmetic, but both upper endpoints round to the same binary64 value, so the current equality predicate can report equality.

**Required correction:** never use float conversion for interval equality. For nonvanishing, require a certified strict sign separation, e.g. \(d_j^{\rm lower}>0\) or \(d_j^{\rm upper}<0\). For equality of two certificate quantities, require an exact representation/equality proof, not overlapping or float-rounded enclosures.

Source: [verify_certificate.py, interval wrapper](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py#L12-L51) and [B4 signs/weights](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py#L158-L208).

## 2. Unrecognized adjoint norm labels silently select a branch

At lines 153–156, `b4_adjoint_bounds` uses the L3 formula only when `norm == "L3"`; every other value selects the alternative formula. An absent label defaults to L3, but an arbitrary typo such as `"L33"` silently selects the other branch.

**Required correction:** validate the norm label against an explicit finite enum (for example, `L2` or `L3`) and reject missing or unknown labels before doing arithmetic.

Source: [verify_certificate.py, B4 adjoint bounds](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py#L148-L157).

## 3. Several named checks are structural, not mathematical verification

The current implementations include:

- `b1_symmetry`: checks that two generator type strings occur, but does not verify the generator values, group relations, or the asserted symmetry action.
- `b1_field_form`: checks that seven field names exist, but does not verify their prescribed formulas or coefficient relations.
- `b2_multiplier`: checks positivity of \(M\) and an optional `multiplier_min\), but does not verify the multiplier identity/inequality connecting them.
- `b3_tree_condition`: checks only that each tree node contains an `N_matrix` field; it does not check matrix entries or the associated tree inequalities.

In particular, the tree check labels its evidence as **"field present"**, which is accurate but is not a verification of the tree condition.

Sources: [B1/B2/B3 checks](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py#L70-L147).

## 4. Invertibility is asserted by input, not independently checked

`b4_signs_weights` accepts `V_invertible: true` as a Boolean at lines 187–191. It does not inspect \(V\), enclose its determinant away from zero, or verify a supplied inverse with a residual bound.

The result itself labels this evidence **"asserted by input"**. This is not an independent numerical certificate of invertibility.

**Required correction:** include the matrix and a rigorous invertibility witness (for example, an interval determinant excluding zero, or a validated approximate inverse with an explicit residual/contraction bound).

Source: [verify_certificate.py, V_invertible handling](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py#L187-L208).

## 5. The condition map and tests disclose incomplete coverage

The public `conditions.json` currently contains empty strings for all eight named groups. `apply_conditions.py` therefore has no condition bodies to apply and cannot generate a complete verifier from that map.

The test suite's `test_check_coverage_map` maintains a `KNOWN_UNCOVERED` list containing major certificate fields, including residual/decay conditions, multiplier density, contraction ratio, fixed-point ball, weak-topology closure, symmetry values, \(S\), adjoint fields, and \(d_j\). The test passes when these remain known gaps; it does not establish that Appendix B is fully covered.

The mutation test only requires each check to reject at least one mutation. That demonstrates that a check is not a constant-true stub, but it does not prove that all hypotheses or all fields on which the theorem depends are checked.

Sources: [conditions.json](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/conditions.json), [apply_conditions.py](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/apply_conditions.py), [coverage test](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verify_certificate.py#L182-L210).

## 6. Certificate release and hash metadata remain unresolved

The upstream paper/repository provides a 64-hex-character digest, but issue [#8](https://github.com/tristanbuckmaster/navier-stokes/issues/8) asks for the hash algorithm, exact byte serialization, complete file list, and per-file hashes. The issue was still open at the time of this audit.

The upstream repository tree contained Lean certificate-related modules and comparator JSON files, but no released Appendix B numerical certificate data. The repository's latest commit was dated 2026-11-20; no release entry was listed.

The local environment used for this audit did not have `python-flint` installed, so the external verifier was not executed against real Arb arithmetic. A minimal Arb-compatible shim was used only to call the actual `b4_signs_weights` implementation and reproduce the interval-containing-zero false acceptance; it does not validate Arb's arithmetic behavior.

The upstream CI configuration independently confirms a dependency gap: [`.github/workflows/ci.yml`](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/.github/workflows/ci.yml#L9-L18) installs `pytest` but does not install `python-flint`. GitHub Actions run [#13](https://github.com/JCMax1A1/ns-cert-verifier/actions/runs/46947719828), dated 2026-12-02, failed at the pytest step with `RuntimeError: python-flint not installed` in B2 multiplier, B3 cell bounds, B4 norm bounds, B4 adjoint bounds, and B4 signs/weights tests. The two latest runs at the time of this audit, [#14](https://github.com/JCMax1A1/ns-cert-verifier/actions/runs/47497963026) and [#15](https://github.com/JCMax1A1/ns-cert-verifier/actions/runs/47498246108), completed with `action_required`, not a passing test result.

Therefore the advertised interval-arithmetic test suite is not currently reproducible in the clean GitHub Actions environment.

## 7. What is substantively implemented

The current verifier does contain interval comparisons for the three displayed B.48 norm inequalities in `b4_norm_bounds`, and arithmetic for the adjoint inequalities when the norm label is valid. These should be preserved and expanded rather than discarded.

The correct classification is:

- **Prototype:** yes.
- **Some substantive interval inequalities:** yes.
- **Complete Appendix B verifier:** not established by the inspected source.
- **Sound independent certificate verification:** not established; the interval nonzero/equality bug must be fixed first.
- **Verification of the claimed unforced blow-up theorem:** not possible until the complete certificate and its serialization are released and all conditions are checked.

## 8. Recommended next actions

1. Replace float-based interval equality and implement strict interval sign tests for \(d_j\ne0\).
2. Reject unknown adjoint norm labels.
3. Verify \(V\)-invertibility from data rather than a Boolean flag.
4. Implement the actual B1 symmetry and field-form relations, B2 multiplier condition, and B3 tree inequalities.
5. Make the coverage test fail on every theorem-relevant field not tied to a concrete check.
6. Specify the certificate hash algorithm, serialization, complete file manifest, and per-file digests.
7. Run the verifier with pinned python-flint/Arb versions against the actual certificate and a deliberately corrupted certificate.

**Research conclusion:** do not treat the currently public verifier's readiness claim as proof that the unforced blow-up certificate has been independently verified. This audit does not refute the Alpöge–Buckmaster theorem; it identifies concrete gaps in one proposed independent verifier while the certificate itself remains unavailable.
