# Independent certificate-verifier audit update

**Date:** 2026-12-05  
**Upstream verifier:** JCMax1A1/ns-cert-verifier  
**Inspected revision:** 6a7d031790627cfe888615526d04f6445b752c85  
**Status:** static source/issue audit; the Alpöge–Buckmaster certificate itself remains unavailable in the inspected public artifacts.

## Changes since the earlier audit

The verifier author fixed a genuine constructor defect in revision
6a7d031: when an Arb-valued lower endpoint was passed together with a
distinct upper endpoint, the constructor previously collapsed the interval
to a point. The corrected fast path now applies only when the upper endpoint
is omitted. The revision adds direct non-point tests for constructor
preservation, addition, multiplication and square root.

The author also added a coverage map that distinguishes fields checked by
each verifier group from fields that remain unchecked. This is a useful
improvement in claim labeling; it does not turn presence-only checks into
mathematical verification.

## Remaining proof-critical concerns confirmed at 6a7d031

1. **Interval equality still converts endpoints to binary64.** The current
   Iv.__eq__ compares float(self.lo) and float(self.hi). Distinct
   high-precision endpoints can therefore compare equal after rounding.
   The constructor fix did not remove this equality issue.
2. **Interval multiplication still uses Python min/max.** The implementation
   forms four Arb endpoint products and selects min and max using Python
   ordering. The audit has not established that this is a rigorous outward
   interval hull when endpoint ordering is overlapping or undecidable.
3. **Coverage remains partial.** The new coverage map explicitly leaves
   residual, decay, layer decomposition, multiplier subfields,
   fixed-point-ball, weak-topology-closure, top-level symmetry, full S
   dictionary, adjoint-field and N-matrix obligations unchecked or only
   partially checked.
4. **No certificate bytes are available.** The verifier cannot be run against
   the actual numerical certificate; passing dummy or synthetic inputs does
   not validate the theorem's numerical hypotheses.

## Concrete binary64 collision

The exact decimal values
\(1.0000000000000000001\) and \(1.0000000000000000002\) are distinct, but
both convert to the same IEEE-754 binary64 value. Thus equality based on
float(endpoint) is not an equality test for high-precision Arb endpoints.
The companion regression script demonstrates this collision using only
Python's Decimal and float types.

## Public artifact status

As of this update, upstream issues #7, #8 and #9 remain open:
- #7: independent Arb/FLINT verifier and remaining coverage questions.
- #8: exact certificate hash algorithm, serialization and complete file list.
- #9: certificate release timeline and data format.

The issue #7 author response confirms the constructor correction, but does
not report fixes for the remaining float-equality and min/max concerns.
No latest release is published for the upstream Navier–Stokes repository,
and its README still states that the certificate is not included.

## Required next steps

1. Replace proof-critical float equality with Arb-native, rigorously defined
   point equality or exact serialized endpoint identity.
2. Replace Python endpoint ordering in multiplication with a proven outward
   interval hull operation; fail closed if ordering cannot be certified.
3. Add direct tests for high-precision endpoint collisions and overlapping
   endpoint products.
4. Close the documented field-coverage gaps, mapping each check to the exact
   Appendix B hypothesis and Lean proposition.
5. Obtain the actual certificate, its complete manifest and hash/serialization
   rules, then reproduce the interval checks from a clean pinned environment.

**Conclusion:** the constructor bug is fixed, but the inspected verifier
revision is still not a complete independent certificate verification.
This is a limitation of the verifier artifact, not a refutation of the
claimed Navier–Stokes construction.
