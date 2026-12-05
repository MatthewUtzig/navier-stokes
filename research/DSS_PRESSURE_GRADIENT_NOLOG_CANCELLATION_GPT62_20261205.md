# No-log far-field pressure-gradient decay from differentiated Riesz-kernel cancellation

**Date:** 2026-12-05

**Status:** proved conditional analytic estimate for the canonical whole-space pressure; not a profile-existence or blow-up theorem.

**Research contribution:** an explicit kernel proof of the pressure-gradient decay used in the strong DSS profile class. It removes the logarithmic loss in the earlier absolute-value estimate.

## 1. Statement

Let \(W(s,y)\) be a smooth divergence-free field on \(\mathbb R^3\), with bounds uniform over one similarity-time period:
\[
|D^j W(s,y)|\le A_j(1+|y|)^{-1-j},
\qquad j=0,1,2.
\]
Let \(q\) be the canonical whole-space pressure
\[
q=\mathcal R_i\mathcal R_j(W_iW_j),
\qquad -\Delta q=\partial_i\partial_j(W_iW_j),
\]
with the usual Riesz normalization (equivalently, no nonconstant harmonic pressure is added).

Then there is a constant \(C=C(A_0,A_1,A_2)\), uniform in \(s\), such that
\[
\boxed{|\nabla q(s,y)|\le C(1+|y|)^{-3}.}
\tag{1.1}
\]

The derivative assumptions are the \(j=0,1,2\) bounds recorded for the strong profile in **lean/README.md**; that README identifies the pressure-gradient estimate as a standard consequence of the profile velocity bounds. This note supplies an explicit kernel argument for that consequence.

## 2. Pressure kernel and its derivative

In three dimensions the Riesz pressure kernel is, up to the fixed sign convention,
\[
K_{ij}(z)=\operatorname{p.v.}
\frac{3z_i z_j-|z|^2\delta_{ij}}{4\pi |z|^5}
-\frac13\delta_{ij}\delta_0.
\]
Set \(f_{ij}=W_iW_j\). Away from the origin,
\[
H_{ijk}(z):=\partial_kK_{ij}(z)
=\frac{3}{4\pi}
\left[
\frac{\delta_{ik}z_j+\delta_{jk}z_i+\delta_{ij}z_k}{|z|^5}
-\frac{5z_i z_j z_k}{|z|^7}
\right].
\tag{2.1}
\]
Thus \(|H_{ijk}(z)|\le C_H|z|^{-4}\), and \(H_{ijk}\) is odd.

The distributional derivative also contains a local contact term (a fixed multiple of \(\partial_k f_{ij}(y)\)); this term is \(O(|y|^{-3})\) under the stated assumptions and is included in the final bound.

## 3. The cancellation that removes the logarithm

For \(\theta\in\mathbb S^2\), the normalized spherical moments are
\[
\frac1{4\pi}\int_{\mathbb S^2}\theta_a\theta_b\,d\theta
=\frac{\delta_{ab}}3,
\]
\[
\frac1{4\pi}\int_{\mathbb S^2}
\theta_a\theta_b\theta_c\theta_d\,d\theta
=\frac{
\delta_{ab}\delta_{cd}+
\delta_{ac}\delta_{bd}+
\delta_{ad}\delta_{bc}}{15}.
\]
Using (2.1), oddness gives
\[
\int_{\mathbb S^2}H_{ijk}(\theta)\,d\theta=0,
\]
and the second/fourth moment identities give, for every \(\ell\),
\[
\boxed{\int_{\mathbb S^2}\theta_\ell H_{ijk}(\theta)\,d\theta=0.}
\tag{3.1}
\]
Indeed, after dividing by \(4\pi\), the linear terms contribute
\[
\delta_{ik}\delta_{\ell j}
+\delta_{jk}\delta_{\ell i}
+\delta_{ij}\delta_{\ell k},
\]
while the cubic term contributes exactly the negative of this expression.

Since \(H\) is homogeneous of degree \(-4\), (3.1) implies the annular moment cancellations
\[
\int_{a<|z|<b}H_{ijk}(z)\,dz=0,\qquad
\int_{a<|z|<b}z_\ell H_{ijk}(z)\,dz=0
\tag{3.2}
\]
for all \(0<a<b\). The first identity follows also from oddness. The second is the crucial cancellation: its radial integral would otherwise be logarithmic.

The exact-rational companion checker enumerates all \(3^4=81\) index choices in (3.1) and verifies the cancellation without floating-point arithmetic. It checks the power counts below, not the PDE or the singular-integral theorem.

## 4. Derivative bounds for the quadratic source

The product rule and the assumptions on \(W\) imply
\[
|f(s,y)|\le C_f(1+|y|)^{-2},
\]
\[
|Df(s,y)|\le C_f'(1+|y|)^{-3},
\]
\[
|D^2f(s,y)|\le C_f''(1+|y|)^{-4},
\tag{4.1}
\]
where one may take constants proportional to
\[
C_f=A_0^2,\qquad
C_f'=2A_0A_1,\qquad
C_f''=2(A_1^2+A_0A_2),
\]
up to harmless dimension-dependent tensor-norm factors.

## 5. Split-kernel estimate

Fix \(x\) with \(R=|x|\ge2\), and write the convolution for \(\partial_kq(x)\) using \(H_{ijk}(z)f_{ij}(x-z)\), together with its local contact term. Split into:

- near region: \(|z|<R/2\);
- middle region: \(|z|\ge R/2\) and \(|x-z|\le2R\);
- outer region: \(|y|=|x-z|>2R\).

### Near region

By (3.2), subtract the affine Taylor polynomial of \(f\) at \(x\) without changing the finite-part integral on spherical annuli:
\[
f(x-z)-f(x)+Df(x)z.
\]
For \(|z|<R/2\), every point on the segment from \(x\) to \(x-z\) has radius at least \(R/2\). Taylor's theorem and (4.1) therefore give
\[
|f(x-z)-f(x)+Df(x)z|
\le C R^{-4}|z|^2.
\]
Consequently,
\[
\begin{aligned}
\left|\operatorname{f.p.}\int_{|z|<R/2}
H(z)\,[f(x-z)-f(x)+Df(x)z]\,dz\right|
&\le C R^{-4}
\int_0^{R/2} r^{-4}r^2r^2\,dr\\
&\le C R^{-3}.
\end{aligned}
\tag{5.1}
\]
The integral is absolutely convergent at the origin after the affine subtraction.

### Middle region

Here \(|z|\ge R/2\), so \(|H(z)|\le CR^{-4}\). Also
\[
\int_{|y|\le2R}|f(y)|\,dy
\le C\int_0^{2R}\frac{r^2}{(1+r)^2}\,dr
\le CR.
\]
Thus the middle contribution is \(O(R^{-4}R)=O(R^{-3})\).

### Outer region

If \(|y|>2R\), then \(|x-y|\ge |y|/2\). Hence
\[
\begin{aligned}
\int_{|y|>2R}|H(x-y)||f(y)|\,dy
&\le C\int_{2R}^\infty r^{-4}r^{-2}r^2\,dr\\
&\le CR^{-3}.
\end{aligned}
\tag{5.2}
\]
The local contact term is \(O(|Df(x)|)=O(R^{-3})\). Combining (5.1), the middle estimate and (5.2) proves (1.1) for \(R\ge2\). Smoothness and uniform bounds on the compact core enlarge the constant to cover all \(R\).

## 6. Why the earlier logarithm disappears

Applying the order-zero kernel \(K\) directly to \(Df\) and taking absolute values in the far region gives
\[
R^{-3}\int_{|y|\le2R}|Df(y)|\,dy
=O(R^{-3}\log R).
\]
That estimate discards cancellation.

Instead, differentiating the kernel moves one derivative onto \(K\). The derivative kernel has decay \(|z|^{-4}\); its zeroth and first spherical moments vanish. The affine subtraction controls the near singularity, while the improved far-field kernel decay makes the middle and outer integrals \(O(R^{-3})\). This is the precise source of the no-log gain.

## 7. Consequence for the radial trace law

The bound (1.1) makes \(q(s,r\theta)\) converge along every ray. For two directions, the tangential gradient bound gives
\[
|q(s,r\theta)-q(s,r\phi)|
\le \pi r C(1+r)^{-3}\longrightarrow0,
\]
so the limit is a common \(c(s)\). Radial integration then gives
\[
|q(s,y)-c(s)|\le C(1+|y|)^{-2}.
\]

For the paired radial energy identity, the pressure boundary flux is therefore
\[
\left|\int_0^P\int_{\partial B_R}
(q-c(s))\,W\cdot n\,dS\,ds\right|
\le CR^{-1}.
\]
The convective and viscous boundary terms are also \(O(R^{-1})\) under the \(W=O(R^{-1})\), \(\nabla W=O(R^{-2})\) bounds. Thus the total radial remainder is \(O(R^{-1})\), not \(O(R^{-1}\log R)\).

Combined with the finite-part radial energy identity, this yields
\[
S(R)=L+O(R^{-2}),
\qquad
S(R)=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds.
\]
For a nonzero profile in this strong class, the same finite-part identity forces \(L>0\). Hence \(S(R)\ge L/2\) for all sufficiently large \(R\), activating the positive-measure critical-\(L^3\) tail argument.

This strengthens the pressure-tail step in the existing DSS phase-tail analysis. It does not establish the profile, verify the missing Appendix-B numerical certificate, or prove blow-up independently.

## 8. Scope and caveats

1. The estimate is for the canonical Riesz pressure. If one starts only from the Poisson equation, a nonconstant harmonic pressure can be added; the standard whole-space normalization (or the profile pressure-gradient decay that removes this harmonic ambiguity) is required.
2. Uniformity in similarity time follows from uniform \(D^jW\) bounds over one period and the orthogonal DSS matching.
3. The proof uses the second-derivative decay. With only \(W=O(r^{-1})\) and \(\nabla W=O(r^{-2})\), this Taylor remainder estimate is not justified.
4. The exact-rational checker validates the spherical moment identities and scaling exponents only. It is not a computer-assisted proof of the singular-integral estimate.
5. No claim of literature novelty is made; the contribution is an explicit, auditable derivation of the pressure estimate already described as standard in the formalization README.

## 9. References within the repository

- **lean/README.md**, “Theorem 1.1”: strong-profile derivative bounds and the pressure-gradient consequence.
- **research/CRITICAL_TAIL_ENERGY_FLUX_IDENTITY.md**: paired radial energy identity and finite-part limit.
- **research/QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md**: propagation from the radial remainder to \(S(R)=L+O(R^{-2})\).
- **research/DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md**: positive-measure critical-\(L^3\) tail consequence.

**Classification:** proved conditional analytic lemma for canonical pressure; not a blow-up construction.
