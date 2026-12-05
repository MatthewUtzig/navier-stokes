# Fractional homogeneous-Sobolev dilation coercivity for DSS Navier–Stokes profiles

**Date:** 2026-12-05
**Status:** exact Hilbert-space identity under explicit domain assumptions; a necessary profile estimate and scale-family obstruction, not a profile construction or blow-up theorem.
**Research parent:** integer-order temporal dilation coercivity and its weighted extension.

## 1. Setup

In spatial dimension $d\geq2$, consider the unforced backward similarity-profile equation
\[
\partial_s W + D_0 W -\nu\Delta W +(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
where
\[
D_0=\frac12(y\cdot\nabla+1).
\]
Let $\Lambda^\sigma=(-\Delta)^{\sigma/2}$ be the homogeneous Fourier multiplier with symbol $|\xi|^\sigma$.

Assume relative-periodicity
\[
W(s+S,y)=QW(s,Q^{-1}y),\qquad Q\in O(d),
\]
and enough smoothness and decay that $F=\Lambda^\sigma W$, $\partial_sF$, and $y\cdot\nabla F$ belong to $L^2([0,S]\times\mathbb R^d)$, with the spatial integration-by-parts boundary term vanishing. The orthogonal recurrence preserves the homogeneous Sobolev norm because $\Lambda^\sigma$ commutes with orthogonal transformations.

These are domain assumptions for the operator identity. Pointwise decay of integer derivatives alone should not be silently treated as a proof of every fractional-domain condition.

## 2. Fractional commutator and the exact gap

The Fourier identity
\[
\widehat{y\cdot\nabla f}(\xi)
=-d\widehat f(\xi)-\xi\cdot\nabla_\xi\widehat f(\xi)
\]
and homogeneity of $|\xi|^\sigma$ give
\[
\Lambda^\sigma D_0 W
=D_\sigma F,\qquad
D_\sigma=\frac12(y\cdot\nabla+\sigma+1).
\]
The $L^2(\mathbb R^d)$ skew-symmetric dilation generator is
\[
A_d=\frac12\left(y\cdot\nabla+\frac d2\right).
\]
Consequently
\[
D_\sigma=A_d+c_{d,\sigma}I,\qquad
c_{d,\sigma}=\frac{2\sigma+2-d}{4}.
\]

Define
\[
K_d=\partial_s+A_d.
\]
The time derivative is skew in the period-averaged real $L^2$ pairing because the endpoint norms of $F$ agree under the orthogonal recurrence. The spatial operator $A_d$ is skew by integration by parts:
\[
\langle F,A_dF\rangle
=\frac14\int y\cdot\nabla |F|^2\,dy
+\frac d4\|F\|_2^2=0.
\]
Thus $K_d$ is skew. Expanding the square and using
$\operatorname{Re}\langle K_dF,F\rangle_{s,y}=0$ gives the exact identity
\[
\boxed{
\overline{\|\Lambda^\sigma(\partial_sW+D_0W)\|_2^2}
=
\overline{\|K_d\Lambda^\sigma W\|_2^2}
+c_{d,\sigma}^2\,
\overline{\|\Lambda^\sigma W\|_2^2}.
}
\tag{1}
\]
In particular,
\[
\boxed{
\overline{\|\Lambda^\sigma(\partial_sW+D_0W)\|_2^2}^{1/2}
\geq
\frac{|2\sigma+2-d|}{4}
\overline{\|\Lambda^\sigma W\|_2^2}^{1/2}.
}
\tag{2}
\]
The bar denotes the average over one similarity period.

The Navier–Stokes critical homogeneous Sobolev order in dimension $d$ is
\[
\sigma_c=\frac d2-1.
\]
The scalar shift is exactly
\[
c_{d,\sigma}=\frac{\sigma-\sigma_c}{2}.
\]
Therefore the coercivity gap vanishes precisely at the scale-critical order and is positive away from it. In $d=3$, $\sigma_c=1/2$; the familiar integer-order constants are recovered at $\sigma=1$ ($1/4$) and $\sigma=2$ ($3/4$).

At the critical order, (1) remains an equality but gives no positive lower bound proportional to $\|W\|_{\dot H^{\sigma_c}}$. This is the exact operator-level reason this argument alone cannot control the critical norm. For a generic $W(y)\sim |y|^{-1}$ tail in three dimensions, $\dot H^{1/2}$ is borderline (typically logarithmically divergent); its finiteness must be verified rather than assumed.

## 3. Consequence for the unforced profile equation

Apply the Leray projection $\mathbb P$:
\[
\partial_sW+D_0W
=\nu\Delta W-\mathbb P[(W\cdot\nabla)W].
\]
The Leray projection commutes with $\Lambda^\sigma$ and is an orthogonal projection in unweighted $L^2$. Hence every profile in the stated domain satisfies
\[
\boxed{
\frac{|\sigma-\sigma_c|}{2}
\|W\|_{L^2_s\dot H^\sigma_y}
\leq
\left\|\Lambda^\sigma
\left(\nu\Delta W-\mathbb P[(W\cdot\nabla)W]\right)
\right\|_{L^2_{s,y}}.
}
\tag{3}
\]
By the triangle inequality, a further necessary condition is
\[
\boxed{
\frac{|\sigma-\sigma_c|}{2}
\|W\|_{L^2_s\dot H^\sigma_y}
\leq
\nu\|W\|_{L^2_s\dot H^{\sigma+2}_y}
+
\|\mathbb P[(W\cdot\nabla)W]\|_{L^2_s\dot H^\sigma_y}.
}
\tag{4}
\]
This is a continuous family of profile diagnostics, not a bound on either term separately and not an existence theorem.

## 4. Fractional low-frequency dilation obstruction

Let $\phi(s,z)$ be smooth, divergence-free, periodic up to the same orthogonal action, and compactly supported in $z$. Define the Navier–Stokes-scaled family
\[
W_L(s,y)=L^{-1}\phi(s,y/L),\qquad L\geq1.
\]
A change of variables and homogeneity of $\Lambda^\sigma$ give
\[
\|\Lambda^\sigma W_L\|_{L^2_{s,y}}
=L^{d/2-1-\sigma}\|\Lambda^\sigma\phi\|_{L^2_{s,z}},
\]
\[
\|\Lambda^\sigma\Delta W_L\|_{L^2_{s,y}}
=L^{d/2-3-\sigma}\|\Lambda^\sigma\Delta\phi\|_{L^2_{s,z}},
\]
and
\[
\|\Lambda^\sigma\mathbb P[(W_L\cdot\nabla)W_L]\|_{L^2_{s,y}}
=L^{d/2-3-\sigma}
\|\Lambda^\sigma\mathbb P[(\phi\cdot\nabla)\phi]\|_{L^2_{s,z}}.
\]
Both terms on the right of (4) are smaller than the profile norm by $L^{-2}$.

If $\sigma\ne\sigma_c$ and $\Lambda^\sigma\phi$ is nonzero, a family of exact profiles of this form for arbitrarily large $L$ would force
\[
\frac{|\sigma-\sigma_c|}{2}\|\Lambda^\sigma\phi\|_{L^2_{s,z}}
\leq L^{-2}
\left(
\nu\|\Lambda^\sigma\Delta\phi\|_{L^2_{s,z}}
+\|\Lambda^\sigma\mathbb P[(\phi\cdot\nabla)\phi]\|_{L^2_{s,z}}
\right),
\]
which is impossible as $L\to\infty$.

Thus the fractional identity excludes this uniformly controlled large-scale dilation family at every noncritical Sobolev order in its domain. At the critical order the scalar gap vanishes, so this argument alone gives no contradiction. This is a scale-family obstruction, not a compactness theorem for arbitrary profiles.

## 5. Interpretation for three-dimensional blow-up research

For $d=3$, the generic $|y|^{-1}$ velocity tail of a backward DSS profile is compatible with $\dot H^\sigma$ for $\sigma>1/2$, while $\sigma=1/2$ is the borderline critical order. The exact gap
\[
c_{3,\sigma}=\frac{\sigma-1/2}{2}
\]
therefore gives a continuum of necessary inequalities just above criticality. The gap tends to zero as $\sigma\downarrow1/2$.

This has two practical uses for profile reconstruction and certificate review:

1. A candidate profile and its PDE residual can be checked at several fractional orders, rather than only at integer derivative orders.
2. The critical endpoint is identified as the unique scale-invariant order at which this scalar coercivity disappears. The estimates above cannot by themselves control the critical norm or close the blow-up argument.

## 6. Exact-rational companion and scope

Run:
\[
\texttt{python3 research/check\_fractional\_homogeneous\_dss\_dilation\_coercivity.py}
\]

The companion checks the rational shift $c_{d,\sigma}$, its relation to the critical index, the integer-order special cases, and the $L^{-2}$ residual/profile scaling gap across representative dimensions and rational fractional orders. It does not prove the Fourier commutator, the continuum skew-adjointness statement, the profile equation, or existence of a profile.

**Classification**
- **Exact under the stated operator-domain assumptions:** the fractional commutator and temporal dilation square identity.
- **Conditional PDE consequence:** the residual lower bound for a smooth relative-periodic profile.
- **Exact scaling consequence:** exclusion of the specified uniformly controlled large-scale dilation family for $\sigma\ne\sigma_c$.
- **Not established:** existence or nonexistence of a DSS profile, verification of the Alpöge–Buckmaster certificate, stability, admissible initial-data matching, or finite-time blow-up.

The fractional extension is a necessary-condition improvement. It is not a blow-up theorem and does not replace independent verification of the numerical certificate.