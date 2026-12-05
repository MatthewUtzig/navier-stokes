# Exact rational interval semantics for certificate verification

**Purpose:** provide a small independent reference implementation for rational parts of numerical-certificate verification. It directly addresses a known soundness hazard: converting interval endpoints to binary floats before equality or ordering decisions.

## Required semantics

- Parse integer and rational-string endpoints exactly. Reject float endpoints.
- Enforce lower <= upper at construction.
- Perform rational addition, subtraction, multiplication, division, and integer powers exactly.
- Reject division or reciprocal when the denominator interval contains zero.
- Do not define a total ordering for intervals. A < B is proved only when A.hi < B.lo; A <= B is proved only when A.hi <= B.lo.
- Overlapping intervals produce an undecided relation, never an implicit true/false comparison.
- Distinguish same enclosure from exact equality of singleton points.
- Reject implicit interval equality and truthiness so callers must choose an explicit predicate.
- Never convert endpoints to float for verifier branch decisions.

## Regression target

The unit test constructs distinct exact rationals a=1/2^60 and b=a+1/2^120. These collapse to the same IEEE-754 binary64 float, although a != b exactly. The reference interval type must distinguish them.

Run from the research directory:

`python3 -m unittest -v test_exact_rational_interval.py`

## Scope and limitations

This implementation is exact for rational endpoints and rational arithmetic. It is not a replacement for Arb or another rigorous transcendental interval library. Exponential, logarithmic, trigonometric, and square-root operations require separately certified rational enclosures and explicit remainder bounds. The module is intended as an independent semantic reference and regression oracle, not as a claim that the external Appendix B verifier has been repaired.
