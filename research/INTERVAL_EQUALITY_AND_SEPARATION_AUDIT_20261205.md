# Exact interval equality, separation, and ordering audit

**Date:** 2026-12-05
**Classification:** exact-rational counterexample and reference predicates.
**Target:** independent validation of the Alpöge–Buckmaster Appendix B verifier.

## 1. Concrete binary64 equality collision

The upstream verifier's interval wrapper compares endpoints by converting them to Python binary64:

\[
I=J\quad\text{if}\quad
\operatorname{float}(I_-) = \operatorname{float}(J_-)
\quad\text{and}\quad
\operatorname{float}(I_+) = \operatorname{float}(J_+).
\]

This is not a sound equality test for exact interval endpoints.

Take the two rational point intervals

\[
I=[1,1],\qquad
J=[1+2^{-60},1+2^{-60}].
\]

They are distinct and disjoint, but binary64 rounds both endpoints to 1.0:

\[
\operatorname{float}(1)=
\operatorname{float}(1+2^{-60})=1.0.
\]

Therefore a float-endpoint equality predicate can report equality for two distinct exact intervals. Making inequality the logical complement of that equality does not repair the underlying collision.

The regression test constructs this pair with exact Fraction values, demonstrates the binary64 collision, and verifies that the reference predicate rejects equality.

## 2. Equality of enclosures is not equality of enclosed values

For a closed interval \(I=[a,b]\), the fact that \(I\neq[0,0]\) does not prove that the represented real is nonzero: \([-1,1]\neq[0,0]\) but contains zero.

Likewise, two identical non-point enclosures do not prove that two independently represented real quantities are equal. Without a separate symbolic identity witness, this reference implementation proves value equality only when both intervals are exact singletons with the same rational endpoint.

For the Appendix B identity \(w\equiv w_*=39/50\), an exact rational point representation can be checked directly. A nonzero-width enclosure cannot establish this identity merely by comparing its floating endpoints.

## 3. Correct closed-interval predicates

For \(I=[a,b]\) and \(J=[c,d]\):

- Zero containment: \(a\leq0\leq b\).
- Zero exclusion: \(b<0\) or \(a>0\). Touching zero is not exclusion.
- Exact rational equality: \(a=b=c=d\).
- Definite strict ordering: \(b<c\).
- Definite non-strict ordering: \(b\leq c\).

The implementation exposes these as separate methods:
contains_zero, excludes_zero, is_singleton, is_exactly,
equals_exact_singleton, definitely_less_than, definitely_disjoint, and definitely_leq.
It intentionally does not overload interval object equality as a statement
about the represented real values.

## 4. Exact interval multiplication

For \(I=[a,b]\) and \(J=[c,d]\), exact rational multiplication uses

\[
IJ=[\min(ac,ad,bc,bd),\max(ac,ad,bc,bd)].
\]

Because endpoints are Fractions, the four products and their min/max ordering
are exact and decidable. This is a reference semantics for checking the
sign-sensitive endpoint logic in an Arb-based verifier; an Arb implementation
must use sound outward interval operations or fail closed when endpoint
comparisons are indeterminate.

## 5. Relation to the upstream verifier work

The repository's verifier re-audit identifies binary64 equality and uncertain
endpoint ordering as outstanding proof-critical concerns. Upstream PR #1 adds
an explicit disjointness predicate for nonzero checks and makes inequality the
complement of equality, but a float-based equality implementation still
requires separate review. This local reference pack is not a patch to that
external repository.

## 6. Scope and limitations

The exact-rational predicates are a reusable reference implementation for
rational interval endpoints. They do not implement Arb's ball semantics, prove
the source certificate's interval enclosures, validate the paper-to-Lean
crosswalk, reconstruct the missing certificate, or establish a Navier–Stokes
profile or blow-up theorem.

The purpose is to make the logical distinction between equality, overlap,
ordering, and zero exclusion explicit and testable before those predicates
are used in a proof-critical certificate checker.
