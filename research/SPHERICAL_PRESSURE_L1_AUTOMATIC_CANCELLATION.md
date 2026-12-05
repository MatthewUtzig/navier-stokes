# Automatic cancellation of the degree-one pressure resonance

**Date:** 2026-12-05  
**Scope:** smooth divergence-free homogeneous degree -1 leading velocity on R^3\{0}; exact structural identity.

## Theorem

Let (a:mathbb R^3\setminus\{0\}\tomathbb R^3) be smooth, homogeneous of degree (-1), and divergence-free:
\[
a(\lambda y)=\lambda^{-1}a(y),\qquad \nabla\cdot a=0.
\]
Define
\[
S(y)=\partial_i a_j\,\partial_j a_i
=r^{-4}G(n),\qquad n=y/r.
\]
Then the degree-one angular moments vanish:
\[
\boxed{\int_{S^2}G(n)n_k\,dS(n)=0,\qquad k=1,2,3.}
\]
Consequently, the Fredholm compatibility condition for the homogeneous pressure equation
\[
(\Delta_{S^2}+2)Q=-G
\]
is automatic for every such smooth divergence-free homogeneous degree -1 field. It is not an additional obstruction within this class.

## Proof

Set (T_{ij}=a_i a_j). Since (\nabla\cdot a=0),
\[
\partial_jT_{ij}=a_j\partial_j a_i=(a\cdot\nabla)a_i,
\]
and hence
\[
\partial_i\partial_jT_{ij}
=\partial_i a_j\,\partial_j a_i
+a_j\partial_j(\partial_i a_i)
=S.
\]
Thus (S=\partial_i\partial_jT_{ij}). The tensor (T) is homogeneous of degree (-2).

Fix (1<R<\infty) and integrate over the annulus (A_R=\{1<|y|<R\}), testing against the linear harmonic function (y_k). Two integrations by parts, with the second derivative of (y_k) equal to zero, give
\[
\begin{aligned}
\int_{A_R}S(y)y_k\,dy
&=\int_{\partial A_R}
\left(n_i\partial_jT_{ij}\,y_k-n_jT_{kj}\right)dS.
\end{aligned}
\]
On a sphere of radius (r), the integrand scales as (r^{-2}) and the surface measure as (r^2), so this boundary integral is independent of the radius when the normal is the outward radial normal. The annulus has opposite orientations on its inner and outer boundary; therefore the two boundary contributions cancel exactly and
\[
\int_{A_R}S(y)y_k\,dy=0.
\]
On the other hand, homogeneity gives
\[
\int_{A_R}S(y)y_k\,dy
=\left(\int_1^R\frac{dr}{r}\right)
\left(\int_{S^2}G(n)n_k\,dS(n)\right)
=\log R\int_{S^2}G(n)n_k\,dS(n).
\]
Since (R>1) is arbitrary, every degree-one moment is zero. \(\square\)

## Consequences

1. The degree-one kernel of (\Delta_{S^2}+2) remains present, so (Q) is still determined only up to addition of a degree-one harmonic (pressure gauge).
2. But the forcing (G) is automatically orthogonal to that kernel. The degree-one Fredholm test cannot reject a smooth divergence-free homogeneous degree -1 tail.
3. The forced next coefficient (C_*=(a\cdot\nabla)a+\nabla q-\Delta a) is also automatically divergence-free once (-\Delta q=S), because
\[
\nabla\cdot C_*=S+\Delta q=0.
\]
Thus neither of these two checks supplies an independent obstruction at this order.
4. The pressure gauge, the remaining vector components of the next profile equation, periodic solvability, far-field matching, and controlled remainder estimates remain genuine tasks.

## Hypotheses and limitations

Smoothness on the punctured space and exact degree -1 homogeneity are used to justify the annular integration by parts and radius-independent boundary flux. For asymptotic expansions with remainders, the theorem applies to the leading homogeneous coefficient only; transferring it to an actual profile requires differentiated remainder control. This is not a construction of a global DSS profile or a blow-up solution.
