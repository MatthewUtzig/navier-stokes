# Independent certificate verifier: interval equality and nonzero audit

**Date:** 2026-12-05  
**Target audited:** JCMax1A1/ns-cert-verifier commit 6a7d031790627cfe888615526d04f6445b752c85 (2026-12-02T18:52:03Z)  
**Source locations:** verify_certificate.py lines 37–41, 162 and 180–181; test_iv.py lines 18–52; test_verify_certificate.py lines 180–186.  
**Status:** source-level soundness defect identified in two predicates; actual Alpöge–Buckmaster certificate remains unavailable.  
**Scope:** this audits the public verifier implementation, not the blow-up theorem itself.

## 1. Finding

The verifier's interval wrapper implements equality by converting both endpoints to binary64 floats:
\[
\texttt{Iv.__eq__}:\
(\operatorname{float}(a_{\rm lo})=\operatorname{float}(b_{\rm lo}))
\land
(\operatorname{float}(a_{\rm hi})=\operatorname{float}(b_{\rm hi})).
\]
Its inequality operator is defined as \(\texttt{__ne__ = not __eq__}\).

The full-check routine then uses these predicates in two logically sensitive places:

1. It checks w == w_star in the B4 signs/weights check. Distinct 128-bit Arb endpoints can round to the same binary64 values, so this test can accept distinct intervals as equal.
2. It checks arb(d_j) != 0 to certify \(d_j\ne0\). For an interval such as \([-1,1]\), equality with the point interval \([0,0]\) is false, so != 0 is true—even though the interval contains zero. A rigorous interval nonzero check must prove strict separation from zero.

The current verifier's test suite has non-point tests for construction, addition, multiplication and square root, but no direct tests of equality, inequality, or interval exclusion of zero. Its coverage map already lists d_j as known-uncovered; this audit identifies a concrete reason.

## 2. Exact counterexamples

### 2.1 A zero-containing interval passes the current d_j != 0 predicate

Let \(I=[-1,1]\) and \(Z=[0,0]\). The current wrapper computes
\[
I\ne Z
\]
because the float endpoints differ. Therefore the current rejection condition does not fire.

But neither strict interval comparison holds:
\[
I>0\quad\text{is false},\qquad I<0\quad\text{is false}.
\]
Thus the interval is not certified to be nonzero. The correct test, using the wrapper's interval-order semantics, is
\[
\boxed{I>0\ \lor\ I<0.}
\]
This rejects every interval containing zero and accepts intervals strictly to either side.

### 2.2 Binary64 equality aliases distinct high-precision values

Take the exact point intervals
\[
I=[1,1],\qquad
J=[1+2^{-100},\,1+2^{-100}].
\]
They are distinct as exact rational intervals, but both endpoints round to 1.0 in binary64. The current Iv.__eq__ therefore reports I == J.

The w == w_star predicate must not discard the verifier's 128-bit precision by converting endpoints to float. Exact equality should be checked on preserved exact input endpoints (for example, canonical rational/decimal strings parsed as Fraction), or through a separately justified exact-equality representation.

## 3. Minimal regression model

The companion script mirrors the current Iv.__eq__, Iv.__ne__, Iv.__lt__ and Iv.__gt__ semantics using exact rational endpoints. It demonstrates both failures without requiring python-flint:

- a zero-containing interval is considered unequal to zero;
- two distinct exact intervals can compare equal after binary64 conversion;
- strict interval separation correctly rejects the first and accepts positive/negative intervals.

This is a source-semantics regression model, not a run of the external verifier with Arb. It isolates the defect directly from the published Python implementation.

## 4. Suggested correction for the external verifier

For the nonzero condition, replace the equality-based test with strict interval separation:
\[
d_j>0\quad\text{or}\quad d_j<0.
\]
In code, using the current Iv ordering:
if not (arb(dj) > 0 or arb(dj) < 0): fail

For exact equality such as w == w_star, retain the exact input endpoint representation and compare it without binary64 conversion. If the certificate intentionally uses interval enclosures rather than exact points, the proof obligation must be stated precisely: overlapping intervals do not establish equality.

Add tests for:
- [-1,1] rejected as nonzero;
- [1/2,3/4] accepted as strictly positive;
- [-3/4,-1/2] accepted as strictly negative;
- two distinct rationals that round to the same float rejected as exactly equal.

## 5. Consequence and limitation

The public verifier's current B4 sign/weight pass is not a rigorous certificate of these equality/nonzero predicates. This is an implementation-level verification gap. It does not show that the authors' unpublished certificate has a bad d_j, does not refute their theorem, and does not imply that the other interval inequalities are invalid. The actual certificate, its hash serialization, and complete structural data are still needed before an end-to-end independent verification can be attempted.


## 6. Exact finite-grid regression — 2026-12-05

The companion script `check_verifier_interval_equality_audit.py` now exhausts all 153 closed intervals whose endpoints lie on the quarter-grid in \\([-2,2]\\). It finds 81 intervals containing zero. The legacy predicate `I != [0,0]` returns true for 80 of those 81 intervals (all except the exact point interval), even though none of those 81 intervals proves nonzero. The strict-separation predicate

\\[
I>0\\quad\\text{or}\\quad I<0
\\]

rejects all 81 zero-containing intervals and accepts all 72 intervals that exclude zero.

The same regression retains the exact \\(2^{-100}\\) binary64 collision. These are exact-rational source-semantics tests; they do not execute python-flint/Arb or establish the behavior of an unavailable certificate. They make the logical zero-exclusion obligation and the binary64 equality failure reproducible without external dependencies.
