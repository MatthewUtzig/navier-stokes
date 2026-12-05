# Core-completed pressure-gradient tail estimate

**Date:** 2026-12-05  
**Status:** correction/addendum to the conditional estimate in PR #20780. This closes a missing near-origin hypothesis; it does not remove the far-field derivative-bound or profile-certificate obligations.

## Corrected hypotheses

Let W(s,.) be C^2_loc(R^3), uniformly on the s-range under consideration. For |y|>=2 assume

|W| <= C0 |y|^-1,  |grad W| <= C1 |y|^-2,  |nabla^2 W| <= C2 |y|^-3.

For each component g_k = partial_k(W_i W_j), also require the finite uniform core quantity

G_core = sup_s integral_{|y|<=2} |g_k(s,y)| dy < infinity.

Set A=2 C0 C1 and B=2(C1^2+C0 C2). Then, for |y|>=2,

|g_k(y)| <= A |y|^-3,   |grad g_k(y)| <= B |y|^-4.

The core condition follows, for example, from a uniform C^2 bound for W on B_2; it is stated separately because the far-field hypotheses alone say nothing about |y|<2.

## Corrected Calderon-Zygmund split

For R=|x|>=4, represent the pressure-gradient component as the decaying-gauge distributional R_i R_j g_k. Its kernel is a principal-value homogeneous kernel K with |K(z)|<=C_K |z|^-3, zero spherical mean, plus its standard local delta term.

Split into (i) |y|<R/2, (ii) |x-y|<R/2, and (iii) the remainder of |y|>=R/2. The first two sets are disjoint up to their boundary; the third is the complement.

**Interior.** Since |x-y|>=R/2, the kernel is O(R^-3). The core |y|<=2 contributes at most C_K R^-3 G_core. The annulus 2<=|y|<R/2 contributes

C_K R^-3 4 pi A integral_2^(R/2) dr/r
= C_K R^-3 4 pi A log(R/4).

**Local singular region.** For z=x-y and |z|<R/2, every point x-tz has radius at least R/2>=2. Subtract g_k(x) using zero spherical mean. The mean-value theorem gives |g_k(x-z)-g_k(x)|<=16 B R^-4 |z|. Thus the principal-value contribution is bounded by a dimensional kernel constant times B R^-3. The local delta term is bounded by a constant times A R^-3.

**Exterior remainder.** On R/2<=|y|<=2R with |x-y|>=R/2, use |K|<=C_K R^-3 and |g_k|<=8 A R^-3; its volume is O(R^3), giving O(C_K A R^-3). On |y|>2R, |x-y|>=|y|/2, so the radial integral is bounded by a constant times C_K A integral_(2R)^infinity r^-4 dr = O(C_K A R^-3).

Consequently there is a dimensional constant C_* (depending only on the fixed Riesz-kernel normalization and dimension) such that

|partial_k q(s,x)| <= C_* R^-3 [G_core + A(1+log R) + B],   R>=4.

The key correction is the explicit G_core term. The original far-field-only statement cannot bound the interior integral over |y|<2 from C0,C1,C2, because those assumptions apply only for |y|>=2.

## Transport consequence

If the backward self-similar profile equation and the same derivative bounds hold, the characteristic identity remains

d(rW)/ds = r [Delta W - (W.grad)W - grad q],  r(s)=r0 exp((s-s0)/2).

The corrected pressure estimate yields

|d(rW)/ds| <= C r^-2 [1+log r] + C_* G_core r^-2,

with constants uniform in phase, provided G_core is uniform in s. This is integrable because

integral_(s0)^infinity r(s)^-2 [1+log r(s)] ds
= r0^-2 [1+log r0 + 1/2],

and integral r(s)^-2 ds = r0^-2. Therefore the same uniform convergence and O(r^-2 log r) remainder for rW follow, now with the core norm included in the constant.

## Scope and remaining gaps

This addendum repairs a missing local hypothesis and makes the radial logarithmic contribution explicit. It does not prove the far-field bounds for a DSS profile, instantiate G_core or C0,C1,C2 from a certificate, or establish same-solution tracking. No unconditional blow-up conclusion follows.
