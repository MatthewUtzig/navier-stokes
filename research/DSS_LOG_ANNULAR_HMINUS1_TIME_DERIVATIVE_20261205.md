# Uniform local H^-1 bound for DSS similarity-time derivatives

**Date:** 2026-12-05  
**Status:** conditional analytic estimate; no profile existence or blow-up theorem is claimed.  
**Depends on:** the canonical-pressure estimate in `ZERO_TRACE_CANONICAL_PRESSURE_HMINUS1_20261205.md`.

## 1. Profile equation in logarithmic radius

Let (W(s,y)) solve the unforced backward similarity-profile equation
[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
]
Set (r=e^\rho), (Z(s,\rho,\theta)=rW(s,r\theta)), and
(G(s,\rho,\theta)=r\nabla_yq(s,r\theta)). Componentwise polar differentiation gives
[
\partial_sZ+\tfrac12\partial_\rho Z
-\nu e^{-2\rho}(\partial_\rho^2Z-\partial_\rho Z+\Delta_{\mathbb S^2}Z)
+e^{-2\rho}\mathcal N(Z,DZ)+G=0,
]
where
[
\mathcal N(Z,DZ)
=Z\cdot\nabla_{\mathbb S^2}Z
 +(Z\cdot\theta)(\partial_\rho Z-Z).
]
Here angular derivatives act componentwise on the Cartesian vector (Z).

## 2. Hypotheses

For all (sin[0,P]) and (hoge a_0-1), assume
[
|Z|+|\partial_\rho Z|+|\nabla_{\mathbb S^2}Z|\le M.
]
Assume the canonical Riesz pressure hypotheses and the (W=O(r^{-1})) tail from the companion pressure lemma, so that
[
\|G(s)\|_{H^{-1}(D_a)}
\le C_p e^{-3a/2}\sup_s\|W(s)\|_4^2,
\qquad D_a=(a-1,a+1)\times\mathbb S^2.
]
All constants below are independent of the annulus center (age a_0).

## 3. Weak-form estimate

Take (\psi\in C_c^\infty(D_a;\mathbb R^3)). Since
(e^{-2\rho}\le e^{-2(a-1)}) on (D_a), integration by parts gives
[
\left|\int_{D_a}e^{-2\rho}\partial_\rho^2Z\cdot\psi\right|
\le e^{-2(a-1)}\|\partial_\rho Z\|_2
(\|\partial_\rho\psi\|_2+2\|\psi\|_2),
]
and
[
\left|\int_{D_a}e^{-2\rho}\Delta_{\mathbb S^2}Z\cdot\psi\right|
\le e^{-2(a-1)}\|\nabla_{\mathbb S^2}Z\|_2
\|\nabla_{\mathbb S^2}\psi\|_2.
]
The first-order diffusion term contributes at most
(e^{-2(a-1)}\|\partial_\rho Z\|_2\|\psi\|_2).
Because (D_a) has fixed volume, the (L^\infty) hypothesis yields
[
\|\mathcal N(Z,DZ)\|_{L^2(D_a)}\le C M^2.
]
Thus its weighted contribution is bounded by
(C M^2e^{-2(a-1)}\|\psi\|_2).
The drift term is bounded by (C M\|\psi\|_2). Combining these estimates with the pressure bound gives
[
\boxed{
\|\partial_sZ(s)\|_{H^{-1}(D_a)}
\le C\left[
M+\nu M e^{-2(a-1)}
+M^2e^{-2(a-1)}
+e^{-3a/2}\sup_s\|W(s)\|_4^2
\right].
}
]
The constant depends only on fixed geometric norm conventions and the numerical factors in the profile equation, not on (a) or (s). In particular,
[
\sup_{a\ge a_0}\sup_{s\in[0,P]}
\|\partial_sZ(s)\|_{H^{-1}(D_a)}<\infty.
]

No second-derivative pointwise bound is used: the Laplacian is transferred to the test function by one integration by parts.

## 4. Consequent time modulus

For (s,s'\in[0,P]), the distributional fundamental theorem of calculus gives
[
\|Z(s)-Z(s')\|_{H^{-1}(D_a)}
\le C|s-s'|.
]
The assumed spatial (H^1(D_a)) bound gives
[
\|Z(s)-Z(s')\|_{H^1(D_a)}\le C M.
]
Interpolation between (H^{-1}) and (H^1), with a fixed cutoff/nested-slab extension if needed, yields
[
\|Z(s)-Z(s')\|_{L^2(D_a)}
\le C|s-s'|^{1/2}.
]
The difference has a uniform spatial Lipschitz bound. In three slab dimensions, the Lipschitz-to-(L^\infty) inequality therefore gives
[
\boxed{\|Z(s)-Z(s')\|_{L^\infty(D_a)}
\le C|s-s'|^{1/5}.}
]

## 5. Scope and remaining obligations

This closes the local (H^{-1}) estimate for the similarity-time derivative **conditional on** the stated uniform (Z,DZ) envelope and the canonical-pressure hypotheses. The envelope follows from the profile bounds (W=O(r^{-1})), (
abla W=O(r^{-2})) when those bounds hold uniformly in phase.

It does not prove those profile bounds, the radial trace identity, existence of a nontrivial DSS profile, the stability theorem, or blow-up. The exact-rational checker validates only the radial scaling and interpolation exponents; the weak-form PDE estimates above remain an analytical proof.

**Classification:** conditional local estimate, suitable as a lemma in the zero-trace DSS bootstrap.

