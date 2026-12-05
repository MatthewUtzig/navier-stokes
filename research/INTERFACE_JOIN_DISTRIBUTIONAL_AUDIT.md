# Interface-join audit for the piecewise similarity-profile weights

**Date:** 2026-12-05  
**Upstream source pin:** tristanbuckmaster/navier-stokes commit ad53419de079eb8f95f60313473374624a348546 (2026-11-20).  
**Related upstream discussion:** issues #2 and #3.  
**Status:** exact distributional interface identity and formal join crosswalk established; actual certificate join values remain unavailable.

## 1. Distributional second derivative across the symmetry plane

Let a scalar coefficient be piecewise \(C^2\) across \(z=0\):
\[
D(z)=D_+(z)\mathbf1_{z>0}+D_-(z)\mathbf1_{z<0}.
\]
Write the jumps
\[
[D]=D_+(0)-D_-(0),\qquad [D']=D_+'(0)-D_-'(0).
\]
In distributions,
\[
D''=D_+''\mathbf1_{z>0}+D_-''\mathbf1_{z<0}
+[D']\delta_0+[D]\delta_0'.
\tag{1}
\]
Thus even when \(D\) is continuous, a jump in its first derivative creates a delta contribution in the second derivative. For a test function \(\phi\), if \([D]=0\),
\[
\langle D'',\phi\rangle
=\int_{z\ne0}D''\phi\,dz+[D']\phi(0).
\tag{2}
\]
An integration-by-parts estimate that treats \(D''\) as an ordinary piecewise function misses this surface term unless the first derivative joins.

## 2. The cusp example and its exact jump

The upstream issue #3 considers, near a circle of radius \(r\),
\[
D(z)=\frac12+\frac{|z|}{4r}.
\]
Its one-sided derivatives are
\[
D_+'(0)=\frac1{4r},\qquad
D_-'(0)=-\frac1{4r},
\]
so
\[
[D']=\frac1{2r},\qquad
D''\supset\frac1{2r}\delta_0.
\tag{3}
\]
Consequently, the integration-by-parts expression contains the positive surface contribution
\[
\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS
\]
reported in issue #3. That issue supplies an axisymmetric streamfunction test for which this surface term is \(O(\epsilon)\) while the cited bulk error is \(O(\epsilon^2)\); hence the proposed estimate can fail for sufficiently small \(\epsilon\) if the join is omitted.

This is not merely a regularity nicety. The derivative jump changes the distributional operator and contributes a term of the same sign as the dangerous strain contribution.

## 3. Exact correspondence with the Lean plane-join condition

The upstream Lean source represents the lower half-plane using a reflected coordinate \(\zeta=-z\ge0\). Let \(P_+(\zeta)\) and \(P_-(\zeta)\) be the upper and lower chart polynomials. The physical lower branch is \(P_-(-z)\). Therefore the physical derivative of order \(o\) from below is
\[
\left.\partial_z^oP_-(-z)\right|_{z=0^-}
=(-1)^oP_-^{(o)}(0).
\]
The exact plane-join condition is consequently
\[
\boxed{P_+^{(o)}(0)=(-1)^oP_-^{(o)}(0).}
\tag{4}
\]
This is precisely the reflection sign in the Lean SplineJoins plane_joins field.

At the pinned source:
- CellLayerChallenge.lean defines SplineJoins with x-, time-, and plane-join clauses (around lines 2362–2375).
- IsJoinedScalar includes the plane-join requirement (around lines 2380–2386).
- IsWeightValues requires order-two joins for the strain and vorticity weights and order-zero joins for the epsilon and mu weights (around lines 2498–2527).
- IsWeightInstance incorporates those weight-value conditions (around lines 2535–2543).
- IsInstanceEntry and CellSystemCondition carry the weight instance into the formal cell-system hypotheses (around lines 2587–2597 and 7027–7049).

In particular, the order-one plane join forces \([D']=0\) for the corresponding physical scalar. The order-two join is stronger and also matches the second derivatives. Upstream issue #3 explicitly notes that the order-one plane_joins condition in Lean rules out its cusp example.

## 4. Polynomial regression examples

The companion checker uses exact rational polynomial coefficients in the reflected coordinate:
- Cusp: \(P_+(\zeta)=P_-(\zeta)=1/2+\zeta/(4r)\). It passes order zero but fails order one; the physical derivative jump is \(1/(2r)\).
- Smooth even profile: \(P_+=P_-=1/2+\zeta^2/(4r^2)\). It passes joins through order two.
- Smooth odd profile: \(P_+(\zeta)=\zeta\), \(P_-(\zeta)=-\zeta\). It passes the reflection-signed order-one join.

This verifies the mathematical content of the plane_joins sign convention and exhibits the exact failure mode excluded by the formal condition.

## 5. Certificate audit consequence

The formal Lean data impose the join conditions, but the paper's Appendix B.1/weight exposition was challenged in issue #2 for not stating the \(y_3=0\) join explicitly. Issue #3 shows why at least the order-one join is essential for the D-term integration-by-parts estimate.

The independent Python verifier snapshot 6a7d031790627cfe888615526d04f6445b752c85 lists the entire S weight dictionary as known-uncovered in its test coverage map. The actual certificate is absent from the upstream repository. Therefore the public materials do not yet establish that the numerical certificate satisfies the formal plane-join conditions.

Required next evidence:
1. The exact certificate spline coefficients and their complete schema.
2. Exact verification of (4) for every relevant weight, at every spline cell and time knot.
3. A crosswalk from the paper's D/Z/weight notation to the Lean strain/vorticity/epsilon/mu weight fields.
4. A verifier report that rejects the cusp regression and checks all joins with exact rational or validated interval arithmetic.

## 6. References

- Upstream Lean source, pinned at the commit above: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/CellLayerChallenge.lean#L2362-L2386
- Weight-value and instance requirements: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/CellLayerChallenge.lean#L2498-L2597
- Cell-system use of the instance: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/CellLayerChallenge.lean#L7027-L7049
- Upstream issue #2 (join wording in Appendix B): https://github.com/tristanbuckmaster/navier-stokes/issues/2
- Upstream issue #3 (axisymmetric D-term test): https://github.com/tristanbuckmaster/navier-stokes/issues/3
- Independent verifier coverage audit: https://github.com/JCMax1A1/ns-cert-verifier

## 7. Scope

Equations (1)–(4) and the polynomial examples are established here. The audit explains why the formal join hypothesis matters and why a certificate checker must verify it. It does not show that the unpublished certificate violates the join, does not refute the main theorem, and does not supply the missing certificate.
