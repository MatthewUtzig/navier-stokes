# Public certificate-verifier arithmetic and coverage audit

**Date:** 2026-12-05  
**Audited project:** \`JCMax1A1/ns-cert-verifier\`, public \`main\` branch as inspected on this date.  
**Related paper:** Alpöge–Buckmaster, *Finite-time blow-up for the Navier–Stokes equations*, Appendix B.  
**Status:** concrete soundness defects identified in the public Python verifier; independent reference arithmetic and regression tests added here.  
**Scope:** this audits the public verifier implementation, not the unpublished certificate and not the separate Lean development.

## 1. Executive finding

The public Python verifier cannot currently be treated as a rigorous verifier of Appendix B. Three arithmetic paths are unsafe:

1. \`Iv.__eq__\` compares \`float\` conversions of Arb endpoints. Python-flint's Arb values are midpoint-radius balls, and float conversion uses the midpoint; distinct balls with the same midpoint therefore compare equal.
2. \`Iv.__ne__\` is simply the negation of that equality. The verifier uses \`arb(d_j) != 0\` as a nonzero test, but an interval can be unequal to zero while still containing zero.
3. \`Iv.__mul__\` applies Python's built-in \`min\` and \`max\` directly to Arb balls. Arb comparisons are certified separation tests, not a total ordering: overlapping balls are incomparable. Python's \`min\`/\`max\` can consequently retain a non-extremal first candidate and return a product interval that fails to enclose all four endpoint products.

The verifier also contains checks that only test whether fields or flags are present, rather than verifying the mathematical conditions those fields are intended to certify. Its own test file describes some inequalities as not yet transcribed.

**Conclusion:** a passing run of this public verifier is not evidence that the complete Appendix B certificate has been checked rigorously. This finding does not establish that the paper's theorem is false; it establishes that this particular public verifier is incomplete and has unsound interval operations.

## 2. Equality and nonzero counterexamples

### 2.1 Midpoint equality is not interval equality

The audited \`Iv.__eq__\` compares the float conversions of the lower and upper Arb endpoints. Consider the two Arb balls
\[
A=[0.9,1.1],\qquad B=[0.8,1.2].
\]
Both have midpoint \(1\), so their float conversions agree, although the balls are different. When each is used as both endpoints of an \`Iv\`, the verifier's equality method reports equality.

This is directly relevant to the B4 weight check, which compares the certificate weight \`w\` with the computed \`w_star\`. Equal midpoints do not prove equal real values or equal enclosures.

A safe equality check must be task-specific. If the certificate fields are intended to be exact decimal/rational values, parse them as exact rationals and compare those. If they are independent interval enclosures, midpoint equality is never sufficient; the exact mathematical identity must be established separately. A fail-closed verifier should reject equality claims it cannot certify.

### 2.2 Interval inequality is not a nonzero predicate

The verifier uses \`arb(d_j) != 0\` in its B4 sign/weight check. But
\[
D=[-0.1,0.3]
\]
is not the singleton interval \([0,0]\), so ordinary interval inequality returns true, while \(0\\in D\).

The required predicate is instead
\[
D\\text{ excludes zero}
\\quad\\Longleftrightarrow\\quad
D_{\\rm hi}<0\\ \\text{or}\\ D_{\\rm lo}>0.
\]
This must use outward-certified endpoints. It must not be encoded by Python's \`!=\` operator.

### 2.3 The multiplication hull can be too narrow

The audited multiplication code forms four endpoint products and then calls Python \`min\`/\`max\` on the Arb balls. Arb's comparisons certify strict separation of balls; if two balls overlap, neither ordering comparison is true. Built-in \`min\`/\`max\` do not compute the hull of partially ordered balls.

An exact rational model of the failure uses the following valid endpoint balls:
\[
\begin{aligned}
L_x&=[-1.01,-0.99],&H_x&=[0.99,1.01],\\
L_y&=[0.99,1.01],&H_y&=[1.02,1.04].
\end{aligned}
\]
The four product balls are
\[
\begin{aligned}
c_1=L_xL_y&=[-1.0201,-0.9801],\\
c_2=L_xH_y&=[-1.0504,-1.0098],\\
c_3=H_xL_y&=[0.9801,1.0201],\\
c_4=H_xH_y&=[1.0098,1.0504].
\end{aligned}
\]
Here \(c_1\) overlaps \(c_2\), and \(c_3\) overlaps \(c_4\). Under Arb's separation comparisons, \(c_2<c_1\) is not certified and \(c_4>c_3\) is not certified. Python \`min\` can therefore retain \(c_1\), and \`max\) can retain \(c_3\), omitting the true lower and upper extremes.

The companion test reproduces this failure using exact rational endpoints and the documented partial-order comparison semantics. It does not require python-flint to be installed.

## 3. Coverage gaps in the public verifier

The public implementation should be regarded as a prototype, not a complete Appendix B checker:

- The B1 field-form and symmetry paths check selected fields/generator labels, but do not establish all the corresponding field identities and symmetry equations.
- The B3 tree-condition path checks for the presence of an \`N_matrix\` field; presence alone does not verify the required matrix/tree inequalities.
- The invertibility condition for \(V\) is supplied as a certificate flag rather than derived from a rigorous determinant or singular-value enclosure.
- The B4 path uses the equality/nonzero operations discussed above.
- The test suite is small and uses a dummy certificate/failure probe. Its comments explicitly note that the relevant inequalities have not yet all been transcribed. It does not test midpoint collisions, intervals containing zero, or overlapping product balls.

The pinned certificate hash is not a substitute for the certificate bytes or for a sound verifier. Without the certificate file, an independent end-to-end run is not possible.

## 4. Correct arithmetic contract

A sound interval wrapper should expose proof predicates explicitly:

- \`excludes_zero()\`: true only if the entire interval is strictly positive or strictly negative.
- \`is_positive()\`: true only if the certified lower endpoint is positive.
- \`certainly_le(other)\`: true only if the certified upper endpoint of the left interval is no greater than the certified lower endpoint of the right interval.
- \`same_exact_value(other)\`: true only when both operands are certified exact point values and those exact values agree.

For multiplication, compute the four Arb product balls \(p_i\), then extract outward endpoints before taking extrema:
\[
\\ell=\\min_i p_i.\\operatorname{lower}(),
\\qquad
h=\\max_i p_i.\\operatorname{upper}().
\]
The lower/upper extraction must return certified outward bounds. Validate the ordering of input endpoint enclosures and reject indeterminate or non-finite cases.

Do not overload \`__ne__\` to mean “certifiably nonzero.” Ordinary set inequality and exclusion of zero are different mathematical predicates.

For certificate fields such as \(w=w_*\), use exact rational parsing when the data are exact decimals, or a separately verified identity. Never use midpoint conversion as an equality proof.

## 5. Reference implementation added to this repository

This branch adds:

- \`research/rational_interval_reference.py\`: a dependency-free exact-rational interval reference with exact addition/multiplication, certified zero-exclusion predicates, reciprocal checks, and outward rational square-root enclosures.
- \`research/test_rational_interval_reference.py\`: regression tests for exact decimal parsing, midpoint collisions, zero-containing intervals, mixed-sign multiplication, partial-order min/max failure, square-root enclosure, and reciprocal safety.

This reference implementation is intentionally limited to rational endpoints and square roots. It is a cross-check for rational parts of a future certificate audit, not a drop-in replacement for Arb transcendental arithmetic.

## 6. Validation

Run:
\`\`\`bash
python3 -B research/test_rational_interval_reference.py
\`\`\`

Expected result: 7 tests pass. The tests use only the Python standard library and exact \`fractions.Fraction\` arithmetic.

## 7. Sources and limits

- Public verifier: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py
- Public verifier tests: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verifier.py
- python-flint Arb documentation: https://python-flint.readthedocs.io/en/latest/arb.html
- python-flint source: https://github.com/flintlib/python-flint/blob/main/src/flint/types/arb.pyx
- Navier–Stokes paper repository: https://github.com/tristanbuckmaster/navier-stokes

This audit does not inspect or verify the unpublished certificate, and it does not invalidate the separate Lean theorem statements. It establishes that the current public Python verifier must be repaired and expanded before it can be relied upon as an independent certificate check.
