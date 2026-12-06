# Alpöge–Buckmaster Appendix B.1: missing cross-plane join conditions

**Date:** 2026-12-06  
**Status:** serious paper/Lean hypothesis discrepancy identified in the authors' public issue tracker. The explicit counterexample's numerical values have not been independently replayed here; the distributional jump mechanism and Lean-side join requirements were checked directly from source.

## 1. Reported discrepancy

Open issue #2 in the authors' repository reports that Proposition B.1 (paper p. 55) uses weights specified separately on (y_3\ge0) and (y_3<0), with piecewise (C^2) functions of ((\sigma,|\eta|)), but does not state the matching conditions across (y_3=0). The issue gives a concrete choice
[
Z=cP(\sigma)|\eta|,qquad \eta=y_3/|y|,
]
with (c>0) and a smooth nonnegative piecewise-polynomial (P), and reports an interval-arithmetic evaluation for which the right-hand side of (B.20) minus its left-hand side is strictly positive. The reported positive plane contribution comes from the jump in the normal derivative across (y_3=0).

This is not merely a question of notation: a piecewise (C^2) function with a kink is not globally (C^2), and its distributional Hessian contains a measure supported on the interface. A pointwise Hessian calculation performed separately on the two half-spaces does not automatically account for that term.

## 2. Direct interface calculation

Fix a tangential point where (P(\sigma)>0) and treat the normal coordinate (z=y_3) locally, with the smooth positive radial factor held fixed. The model kink (g(z)=cP|z|) has
[
g'(0^-)= -cP,qquad g'(0^+)=cP,
]
so the jump is
[
[g']_{0^-}^{0^+}=2cP>0.
]
In distributions,
[
g''=2cP\,\delta_0
]
for the frozen-coefficient model. In the full (\eta=y_3/|y|) expression, smooth radial/tangential factors add regular terms, while the normal-derivative jump still produces an interface measure proportional to (2cP/|y|). This is exactly the type of term that a half-space-only classical Hessian bound can omit.

## 3. Lean formal statement includes the missing joins

The authors' current Lean source defines `IsJoinedScalar a S` with:
- upper and lower splines each satisfying their internal tensor-mesh joins;
- equality of upper/lower time breakpoints (`same_t`);
- `plane_joins` across the (y_3=0) plane for every derivative order (o\le a).

The `IsWeightValues` structure requires `IsJoinedScalar 2` for both strain and vorticity weights, and `IsJoinedScalar 0` for the epsilon and mu weights. The extended coercive statement also requires global `ContDiff ℝ 2` conditions for the convolved weights.

Therefore the formal theorem has cross-plane regularity obligations not stated explicitly in the cited paper description of the piecewise weights. If the certificate data satisfy the Lean joins, the formal theorem's hypothesis includes them; the issue is that the written Appendix B specification must make this obligation explicit so the certificate format and verifier cannot omit it.

Primary Lean source locations (authors' current repository):
- `lean/CellLayerChallenge.lean`: `SplineJoins`, `IsJoinedScalar`, and `IsWeightValues`.
- `lean/ExtendedCoerciveChallenge.lean`: global smoothness assumptions for convolved weights.

## 4. Secondary tensor-index convention hazard

The same issue reports a paper/Lean index-order convention difference in (B.10): the paper's (e_b\cdot(e_a\cdot\nabla)v) uses (a) as differentiation direction and (b) as component, while Lean's `CellMatField.frameMap` uses the first index as component. The mapping must be documented explicitly when serializing or verifying the certificate arrays; otherwise a verifier can check a transposed tensor convention.

## 5. What is and is not established

- The distributional jump of the (|y_3|) model is exact and independently derived above.
- The issue author reports an explicit interval-arithmetic counterexample to (B.20) without the join assumptions. This report has not been independently reproduced in this work package.
- The Lean definitions explicitly impose the cross-plane joins.
- This identifies a paper/Lean specification gap in Appendix B.1, not a demonstrated failure of the Lean theorem.
- It does not establish that the actual unpublished certificate violates the joins.
- It does not refute Theorem 1.1 if the actual certificate satisfies the stronger Lean hypotheses.
- The missing certificate bytes prevent checking whether the actual data satisfy the joins.

## 6. Required resolution before certificate acceptance

1. State cross-plane matching at (y_3=0) in the paper's Appendix B data specification.
2. Specify which derivatives match for each weight family: order 2 for (D_\iota,Z_\iota), order 0 for (\lambda_p,\mu_p), as reflected by the Lean declarations.
3. Require the certificate schema and verifier to check these joins, not merely the presence of upper/lower pieces.
4. Document the paper-to-Lean tensor-index transposition in the serialized field schema.
5. Independently reproduce the issue's B.20 counterexample and its interval bounds with a reviewed interval implementation.
6. Once the certificate is released, test the actual piecewise data against every join and global regularity condition before accepting the certificate.

## References

- Authors' open issue #2: https://github.com/tristanbuckmaster/navier-stokes/issues/2
- Authors' `CellLayerChallenge.lean`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/CellLayerChallenge.lean
- Authors' `ExtendedCoerciveChallenge.lean`: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/ExtendedCoerciveChallenge.lean
