# Alpöge–Buckmaster certificate and Appendix B independent audit

**Date:** 2026-12-06 UTC
**Status:** public-artifact audit; no certificate available for execution.
**Scope:** written assumptions, Lean formal assumptions, and the public third-party Arb/FLINT verifier. This is not a verdict on the theorem.

## 1. Certificate availability and proof boundary

The upstream repository is:
https://github.com/tristanbuckmaster/navier-stokes

Its README states that the paper's certificate is not included, that only its SHA-256 hash is published, and that the external 128-bit Arb/FLINT computation is not part of the Lean formalization or repository. Published hash:
\[
\texttt{3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5}.
\]
The repository README also says the patched 20-November Lean package was not rebuilt when assembled. As of this audit, no certificate file is present in the public repository. Issue #9 asks for a release timeline but contains no release artifact:
https://github.com/tristanbuckmaster/navier-stokes/issues/9

The logical dependency remains:
\[
\text{certificate satisfies Appendix B / formal conditions}
\Longrightarrow \text{profile existence}
\Longrightarrow \text{blow-up theorem}.
\]
The first implication is the externally computed gate. A Lean proof of the conditional theorem does not itself verify the missing certificate.

## 2. Plane-join regularity: written statement versus Lean statement

Two open upstream issues identify a precise formulation point:

- Issue #2: https://github.com/tristanbuckmaster/navier-stokes/issues/2
- Issue #3: https://github.com/tristanbuckmaster/navier-stokes/issues/3

The issue #2 analysis observes that the PDF describes weights separately on \(y_3\geq0\) and \(y_3<0\), but does not explicitly state all cross-plane matching conditions required for the integrations by parts in Proposition B.1. A piecewise-\(C^2\) weight with a kink can generate a surface measure on \(y_3=0\), which is absent from a pointwise \(|\nabla^2 Z|\) term.

The issue gives an explicit \(Z=cP(\sigma)|\eta|\) test and reports a positive discrepancy in (B.20). Issue #3 isolates the \(D\) term with an axisymmetric test field; a jump in \(\partial_zD\) creates the surface term
\[
\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS,
\]
which can dominate the bulk error for a concentrated test field.

This is a **written-assumption / formal-assumption mismatch**, not proof that the actual certificate violates the stronger conditions. The issue #2 author explicitly notes that the theorem conclusion is unaffected if the Appendix B conditions are understood as the formal statement's hypotheses. The certificate must nevertheless be checked against those stronger conditions.
### What the Lean source requires

The local upstream Lean files were inspected:

- lean/CellLayerChallenge.lean
- lean/ExtendedCoerciveChallenge.lean

The formal definitions include:

- IsJoinedScalar.same_t: upper and lower spline pieces share the time mesh.
- IsJoinedScalar.plane_joins: parity-correct matching of upper/lower derivatives at the plane \(y_3=0\), through the requested order.
- IsWeightValues.strain_joined: order-2 joining for the strain weights.
- IsWeightValues.vorticity_joined: order-2 joining for the vorticity weights.
- eps_joined and mu_joined: order-0 joining for the corresponding weights.
- convD_smooth and convZ_smooth: global \(C^2\) regularity in the formal piece-weight layer.
- eps_increment and mu_increment: global Lipschitz conditions.

The exact certificate must satisfy these conditions, not merely have separately smooth upper and lower pieces. A checker must compare the actual upper/lower spline coefficients and their derivatives at every shared plane/time boundary.

## 3. Audit of the public independent verifier

A third-party verifier is available at:
https://github.com/JCMax1A1/ns-cert-verifier

Useful components exist: a published hash check, Arb/FLINT-based inequality checks, an explicit dummy certificate, and a failure probe. However, the current public source is a **verification scaffold, not a complete Appendix B verifier**.

### 3.1 Checks that are structural or input-asserted

In verify_certificate.py:

- b1_symmetry checks that two generator labels are present; it does not verify the full group action or symmetry identities.
- b1_field_form checks that required field names exist; it does not verify their mathematical field form.
- b2_multiplier checks positivity of M and optional multiplier_min; it does not verify the full multiplier relation.
- b3_tree_condition checks only that N_matrix is present at every node.
- b3_cell_bounds checks lower <= value <= upper; it does not by itself verify the complete cell mesh, coverage, joins, or all cell hypotheses.
- b4_signs_weights trusts the input boolean V_invertible rather than proving invertibility from a certified matrix calculation.

The code's evidence labels correctly distinguish some of these cases, but a PASS from a presence check is not an interval proof of the corresponding mathematical condition.
### 3.2 Interval-wrapper equality is not rigorous

The custom Iv wrapper stores Arb objects in lo and hi, but its equality implementation compares
\[
\texttt{float(self.lo)}\quad\text{and}\quad\texttt{float(self.hi)}.
\]
This discards Arb ball radii and rounds to binary64. Distinct high-precision values can therefore compare equal after conversion. For example,
\[
1.0000000000000000000000000001\ne
1.0000000000000000000000000002,
\]
but both convert to the same binary64 value 1.0.

This equality is used in b4_signs_weights for w == w_star and indirectly by __ne__ for d_j != 0. It can therefore produce false acceptance of an equality or nonzero condition. Replace it with exact rational equality for exact certificate values, or a rigorously stated interval relation; for nonzero interval values, require the certified interval to be disjoint from zero.

The multiplication implementation also forms a hull using Python min/max over Arb ball objects. Its soundness for overlapping balls is not established by the wrapper. Replace this with a proven interval-hull implementation or direct Arb ball arithmetic, and add adversarial overlap tests.

### 3.3 Tests and schema do not establish completeness

The current public test_verifier.py contains two tests: a structural dummy pass and a failure-probe test. The latter's comment explicitly says the full run should fail because inequalities are not yet transcribed. The current failure_probe.py mutates M, w, one cell value, and one adjoint field; it is not a test of every Appendix B condition.

The current schema.json lists a small set of top-level required fields. It does not encode all fields and mathematical constraints consumed by the verifier, and verify_certificate.py does not invoke a JSON Schema validator.

The full checks that do use interval arithmetic include the B.48 norm and adjoint inequalities. They are useful components, but do not turn the other structural/input-asserted checks into verified conditions.

### 3.4 Required verifier hardening

Before treating any PASS report as independent certificate verification:

1. Remove float-based equality from Iv.
2. Prove or replace the multiplication hull operation for overlapping Arb balls.
3. Verify V invertibility from a validated matrix computation, not a boolean.
4. Implement the full B1 group and field-form identities.
5. Implement the full B2 multiplier relation.
6. Implement the B3 mesh, cell coverage, tree, and join conditions.
7. Add explicit upper/lower plane-join checks matching IsJoinedScalar.
8. Make the schema cover every consumed field and constraint.
9. Add adversarial tests for interval overlap, float collisions, intervals containing zero, missing joins, malformed meshes, and false input assertions.
10. Label each result as interval-verified, exact-rationally verified, structurally checked, or asserted by input.
## 4. Research conclusion and next action

The current evidence supports three separate conclusions:

1. The unforced blow-up paper's conditional mathematical route is formally represented in Lean, but the external certificate and interval computation remain unavailable in the upstream repository.
2. The paper's Appendix B presentation appears to omit some plane-join hypotheses that are explicit in the Lean definitions. The actual certificate must be checked against the stronger formal conditions before the numerical gate can be accepted.
3. The public third-party verifier is useful scaffolding, but its current PASS output is not a complete independent validation. In particular, float-based equality must be removed before its equality/nonzero checks can be trusted.

When the certificate is released, the first audit wave should:
- verify its exact SHA-256 hash;
- parse all spline meshes and upper/lower pieces;
- check all same-time and plane joins to the required orders;
- independently verify all B1-B4 conditions with exact rational or validated Arb arithmetic;
- compare every numerical condition to the Lean statement and the paper's Appendix B;
- rebuild the pinned Lean package after the patched source is reconciled.

No conclusion that the Alpöge–Buckmaster blow-up theorem is false follows from these issues. They identify verification obligations and a concrete gap in the public verifier. Until the certificate is available and these checks pass, the unforced blow-up claim remains unverified.

## Sources

- Paper repository and certificate status: https://github.com/tristanbuckmaster/navier-stokes
- Lean formalization README: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md
- Plane joins issue: https://github.com/tristanbuckmaster/navier-stokes/issues/2
- Axisymmetric \(D\)-term issue: https://github.com/tristanbuckmaster/navier-stokes/issues/3
- Certificate release question: https://github.com/tristanbuckmaster/navier-stokes/issues/9
- Independent verifier source: https://raw.githubusercontent.com/JCMax1A1/ns-cert-verifier/main/verify_certificate.py
- Independent verifier tests: https://raw.githubusercontent.com/JCMax1A1/ns-cert-verifier/main/test_verifier.py
- Independent verifier schema: https://raw.githubusercontent.com/JCMax1A1/ns-cert-verifier/main/schema.json
- Independent verifier failure probe: https://raw.githubusercontent.com/JCMax1A1/ns-cert-verifier/main/failure_probe.py


## 5. Local distributional check for the plane kink

The surface term can be seen without the full axisymmetric test. Near a point with cylindrical radius \(r>0\), consider
\[
D(r,z)=\frac12+\frac c4\frac{|z|}{\sqrt{r^2+z^2}}.
\]
For \(z\ne0\),
\[
\partial_zD(r,z)
=\frac c4\,\operatorname{sgn}(z)
\frac{r^2}{(r^2+z^2)^{3/2}}.
\]
Therefore
\[
\partial_zD(r,0^+)=\frac{c}{4r},\qquad
\partial_zD(r,0^-)=-\frac{c}{4r},
\]
and the jump is \(c/(2r)\). In the distributional second derivative,
\[
\partial_z^2D
=(\partial_z^2D)_{\rm classical,\ z\ne0}
+\frac{c}{2r}\delta_0(z).
\]
Thus any integration-by-parts identity that uses only the classical pointwise Hessian away from the plane omits this interface measure. This is exactly the mechanism behind the reported surface term in issue #3. Requiring the appropriate first-derivative matching removes the delta; global \(C^2\) joining is the clean hypothesis used by the Lean formalization.


## 6. Safe rational interval kernel added

A dependency-free alternative arithmetic kernel is now in the research checkout:

- research/certificate_rational_interval.py
- research/check_certificate_rational_interval.py

It parses decimal strings exactly as rational endpoints and implements addition, subtraction, multiplication, division with zero exclusion, exact hull/intersection, explicit partial-order predicates, and outward dyadic square-root enclosures. It rejects binary-float inputs and deliberately provides no total ordering on interval objects, so callers cannot accidentally use Python min/max on overlapping intervals. Dataclass equality means identical interval endpoints; the explicit proves_exactly_equal method proves equality only when both represented values are exact points.

Twelve regression tests pass, including:
- distinct high-precision decimals that collide after binary64 conversion;
- intervals containing zero;
- multiplication with overlapping/sign-changing endpoints;
- division rejection when the denominator contains zero;
- outward square-root enclosure;
- comparisons that remain undecided for overlapping intervals.

This is an arithmetic kernel, **not** a complete verifier. It currently accepts exact decimal endpoint data; it does not parse the missing certificate, emulate Arb ball serialization, implement B1-B4, or prove the paper's certificate conditions. Its purpose is to provide a safe base for the independent verifier once the actual certificate format is available.
