# Appendix B.1 interface measure: exact distributional audit

**Date:** 2026-12-06  
**Status:** exact local interface identity; conditional on the stated smooth tangential coefficient. This is an audit lemma, not a finding that the unpublished certificate violates the authors' Lean hypotheses.

## 1. Local model

Let z=y_3 and let rho=(y_1^2+y_2^2)^{1/2}>0. Set
[
\eta(z,\rho)=\frac{z}{(\rho^2+z^2)^{1/2}},\qquad
Z(z,y')=c,P(\sigma(z,y'))|\eta(z,\rho)|,
]
where c>0 and sigma is C^1 across z=0. Write G(z,y')=cP(sigma(z,y')). The coefficient G is continuous across the plane.

For z not equal to zero,
[
\partial_z\eta=\frac{\rho^2}{(\rho^2+z^2)^{3/2}},
\qquad
\partial_z|\eta|=\operatorname{sgn}(z)
\frac{\rho^2}{(\rho^2+z^2)^{3/2}}.
]
Since |eta| vanishes at z=0, the term (partial_z G)|eta| has zero trace there. Consequently
[
[\partial_z Z]_{0^-}^{0^+}
=\frac{2G(0,y')}{\rho}
=\frac{2cP(\sigma(0,y'))}{\rho}.
]

## 2. Distributional Hessian

A continuous, piecewise C^2 scalar function whose normal derivative has jump J across z=0 has distributional second derivative
[
\partial_{zz}Z=(\partial_{zz}Z)_{\rm classical}
+J(y')\,\delta_0(z).
]
Therefore the singular part of the full Hessian is
[
(D^2Z)_{\rm sing}
=\frac{2cP(\sigma(0,y'))}{\rho}
\,e_3\otimes e_3\,\delta_0(z),
]
and the singular part of the Laplacian is
[
(\Delta Z)_{\rm sing}
=\frac{2cP(\sigma(0,y'))}{\rho}\,\delta_0(z).
]
There are no tangential-normal delta terms: the tangential derivative traces of |eta| vanish on the plane. If P(sigma(0,y')) is bounded near the axis, the coefficient 1/rho is locally integrable in the two tangential dimensions: its total variation over a disk of radius epsilon is O(epsilon). It is unbounded pointwise, so any L-infinity coefficient estimate still needs separate treatment; the distributional measure itself is locally finite.

For constant G, the regular normal second derivative is explicitly
[
(\partial_{zz}|\eta|)_{\rm classical}
=-\frac{3\rho^2|z|}{(\rho^2+z^2)^{5/2}},\qquad z\ne0.
]
The delta term is independent of this classical expression and must be included in any distributional Hessian or integration-by-parts estimate.

## 3. Required matching condition

A proof that uses a global C^2 Hessian bound for Z must impose J=0, equivalently
[
P(\sigma(0,y'))=0
quad\text{on the interface}
]
for this particular |eta| model (or replace the kink by a genuinely joined smooth construction). If the theorem only needs piecewise estimates, it must instead carry the displayed interface measure through every weak formulation and coercivity estimate.

The current Lean-side joined-weight declarations reportedly impose cross-plane matching. This local calculation therefore identifies a specification obligation for the paper/certificate schema; it does **not** establish that the actual certificate violates the stronger formal hypotheses.

## 4. Reproduction

Run:
`python3 -B -W error research/check_ab_appendix_b1_interface_measure_20261206.py`

The checker verifies the one-sided derivative, jump coefficient, regular second derivative, and exact scaling under (z,rho)->(lambda z,lambda rho). It checks this local model only; it does not reproduce the issue's full B.20 interval counterexample or inspect the unpublished certificate.

## 5. Acceptance checklist

- Encode the plane-join condition in the serialized certificate schema.
- Check the normal derivative traces, not just the two half-space polynomial pieces.
- Include the delta contribution in any weak Hessian/trace identity if the join is not imposed.
- Separately check the rho=0 axis, where the displayed coefficient is singular unless the angular weight vanishes at a sufficient rate.
- Bind every checked field and index convention to the corresponding Lean predicate and paper inequality.

**Conclusion:** the interface defect is an exact distributional term of size (2cP(\sigma(0,y'))/\rho). A pointwise half-space Hessian calculation omits it unless the cross-plane join is separately verified.
