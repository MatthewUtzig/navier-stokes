# Canonical Riesz-pressure control in the zero-trace DSS bootstrap

**Date:** 2026-12-05  
**Status:** conditional analytical lemma; no profile existence or blow-up theorem is claimed.

## Statement

Let (W(s,y)) be a smooth divergence-free profile on ([0,P]\times\mathbb R^3), with
[
|W(s,y)|\le C_0(1+|y|)^{-1}
]
uniformly in (s). Let its pressure be the canonical whole-space Riesz pressure
[
q(s)=\sum_{i,j=1}^3 R_iR_j(W_iW_j)(s),
]
with no additional nonconstant harmonic pressure gradient. Then
[
\sup_s\|W(s)\|_4^2<\infty,\qquad
\|q(s)\|_2\le\|W(s)\|_4^2,
\qquad
\|\nabla q(s)\|_{\dot H^{-1}}=\|q(s)\|_2.
]
The last identity uses the Fourier definition of the homogeneous vector norm and is exact.

## Proof of the global pressure estimate

The pointwise tail gives
[
\int_{|y|\ge R_0}|W|^4dy
\le 4\pi C_0^4\int_{R_0}^\infty r^{-2}dr<\infty.
]
Smoothness bounds the compact core, uniformly over a compact similarity-time period. Thus (F=W\otimes W\in L^2), with (\|F\|_2=\|W\|_4^2).

For nonzero frequency, the pressure multiplier is contraction with
[
M(\xi)=\frac{\xi\otimes\xi}{|\xi|^2},\qquad |M(\xi)|_F=1.
]
Hence ( |\widehat q(\xi)|\le|\widehat F(\xi)|_F), and Plancherel gives (\|q\|_2\le\|F\|_2). Moreover,
[
\|\nabla q\|_{\dot H^{-1}}^2
=\int_{\mathbb R^3}|\xi|^{-2}|\xi\widehat q(\xi)|^2d\xi
=\|q\|_2^2.
]
This establishes the boxed estimate. It does not require a pointwise pressure-value estimate.

## Pullback to logarithmic annuli

Put (r=e^\rho), (D_a=(a-1,a+1)\times\mathbb S^2), and
(G(s,\rho,\theta)=r\nabla q(s,r\theta)). For a compactly supported vector test function (\psi\) on (D_a), define
[
\Phi(y)=|y|^{-2}\psi(\log|y|,y/|y|).
]
Since (dy=r^3d\rho d\theta),
[
\langle G,\psi\rangle_{D_a}
=\langle\nabla q,\Phi\rangle_{\mathbb R^3}.
]
The Cartesian gradient obeys
[
|\nabla_y\Phi|\le C r^{-3}
(|\partial_\rho\psi|+|\psi|+|\nabla_{\mathbb S^2}\psi|).
]
Therefore
[
\|\nabla_y\Phi\|_2
\le C e^{-3(a-1)/2}\|\psi\|_{H^1(D_a)},
]
and duality yields
[
\boxed{\|r\nabla q(s,r\theta)\|_{H^{-1}(D_a)}
\le C e^{-3a/2}\|W(s)\|_4^2.}
]
The constant absorbs the fixed factor (e^{3/2}) and geometric chart constants, and is independent of the annulus center (a).

## Consequence for the zero-trace bootstrap

If the remaining profile-equation terms are bounded uniformly in local (H^{-1}(D_a)), this pressure estimate supplies the pressure part of a uniform (H^{-1}) bound for (\partial_s Z), where (Z=rW(s,r\theta)). Combined with a uniform spatial (H^1\cap W^{1,\infty}) bound, interpolation gives
[
\|Z(s)-Z(s')\|_{L^2(D_a)}\le C|s-s'|^{1/2},
\qquad
\|Z(s)-Z(s')\|_{L^\infty(D_a)}\le C|s-s'|^{1/5}.
]
The second exponent uses the three-dimensional Lipschitz-to-(L^\infty) inequality. If the radial trace satisfies (S(r)\le Cr^{-1}), the time-angular maximum argument gives (\|Z_r\|_\infty\le Cr^{-1/9}), hence (W=O(r^{-10/9})) and an integrable (L^3) radial tail.

This is a conditional implication only: the radial trace law, profile derivative bounds, pressure gauge, and profile existence must be proved independently. If the reconstructed physical solution is in the suitable endpoint class, the resulting uniform (L^\infty_tL^3_x) bound is an obstruction to blow-up by the ESS endpoint criterion.

## Explicit obligations

1. Verify the pressure is exactly the canonical Riesz pressure in the solution class; exclude nonconstant harmonic gradients.
2. Prove the uniform compact-core (L^4) bound and the assumed (r^{-1}) velocity tail for the actual profile.
3. Establish the remaining local (H^{-1}) profile-equation estimates with nested cutoffs.
4. Prove the radial trace identity and its (O(r^{-1})) remainder.
5. Verify the physical reconstruction satisfies the mild/suitable-solution hypotheses required by endpoint regularity.

**Classification:** pressure estimate proved under its stated assumptions; downstream zero-trace exclusion remains conditional.
