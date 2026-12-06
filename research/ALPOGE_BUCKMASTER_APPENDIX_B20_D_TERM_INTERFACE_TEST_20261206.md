# Appendix B.20 D-term: independent axisymmetric interface test

**Date:** 2026-12-06  
**Status:** reported analytic counterexample to the unjoined piecewise formulation; the normal-derivative jump is independently derived here, while the full (O(\varepsilon)) versus (O(\varepsilon^2)) inequality comparison is recorded from the open authors' issue and has not been independently replayed.

## 1. D-term kink

The authors' open issue #3 isolates the (D) term in (B.20) by setting (Z=0). Near the circle (r=1,z=y_3=0), it takes
[
D(r,z)=\frac12+\frac{|z|}{4\sqrt{r^2+z^2}}.
]
At fixed (r>0),
[
\partial_zD(r,0^+)=\frac{1}{4r},\qquad
\partial_zD(r,0^-)=-\frac{1}{4r},
]
hence
[
[\partial_zD]_{0^-}^{0^+}=\frac{1}{2r}.
]
Integration by parts therefore produces an interface contribution of the form
[
\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS.
]
A calculation that applies classical second-derivative estimates independently in (z>0) and (z<0), without the plane-join condition, omits this surface term.

## 2. Localized axisymmetric test

Issue #3 proposes the axisymmetric stream function
[
\psi_\varepsilon
=\varepsilon z\,
a\!\left(\frac{r-1}{\varepsilon}\right)
a\!\left(\frac{z}{\varepsilon}\right),
]
where (a) is a fixed even bump with (a(0)=1). Its support is a tube of radial and axial thickness (O(\varepsilon)) around the circle (r=1,z=0). The reported scaling is:
- the plane term is (O(\varepsilon));
- the bulk error is (O(\varepsilon^2)).

Thus, for sufficiently small (\varepsilon), the reported right-hand side of (B.20) exceeds its left-hand side. This is a stationary axisymmetric mode; the obstruction is not dependent on a complicated non-axisymmetric test field.

The issue's point is that the order-one plane join in the Lean `plane_joins` predicate rules out this kink. This complements issue #2, which exhibits a (Z=cP(\sigma)|\eta|) kink and a reported B.20 violation.

## 3. Relation to the formal statement

The current Lean `IsJoinedScalar 2` requires matching of normal derivatives through order two across the plane for the strain and vorticity weights; `IsJoinedScalar 0` requires continuity of the epsilon and mu weights. The D example already fails the order-one join.

Consequently the formal theorem's regularity hypothesis excludes the proposed D field. The issue is the written Appendix B data description: it must specify the same cross-plane joins, and the certificate verifier must check them against the actual upper/lower spline coefficients.

## 4. Evidence and limitations

- The jump ([\partial_zD]=1/(2r)) is an exact one-sided derivative calculation.
- The localized stream-function family and its (O(\varepsilon))/(O(\varepsilon^2)) comparison are reported in open issue #3; that complete estimate has not been independently reproduced here.
- This is a counterexample to applying the stated B.20 inequality to the unjoined piecewise class, not to the joined class required by Lean.
- It does not show that the unpublished certificate uses an unjoined D, and does not refute the Lean theorem or Theorem 1.1 if the actual certificate satisfies the stronger joins.

## References

- Authors' open issue #3: https://github.com/tristanbuckmaster/navier-stokes/issues/3
- Authors' open issue #2: https://github.com/tristanbuckmaster/navier-stokes/issues/2
- Lean join definition: https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/CellLayerChallenge.lean
