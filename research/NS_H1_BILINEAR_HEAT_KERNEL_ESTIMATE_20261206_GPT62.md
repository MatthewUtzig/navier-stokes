# Homogeneous-H1 bilinear estimate and the heat-kernel endpoint

**Date:** 2026-12-06  
**Status:** rigorous estimate; manuscript-correspondence not yet established  
**Scope:** local mild formulation only; this is not a blow-up construction.

## 1. Statement

In three dimensions, let (u,v) be divergence-free vector fields with
(u,v\in \dot H^1(\mathbb R^3)\). The Sobolev inequality gives
\[
\|u\|_{L^6}\le C_S\|\nabla u\|_{L^2}.
\]
Consequently,
\[
\|u\cdot\nabla v\|_{L^{3/2}}
\le \|u\|_{L^6}\|\nabla v\|_{L^2}
\le C_S\|\nabla u\|_2\|\nabla v\|_2.
\tag{1}
\]
The product is well-defined as an (L^{3/2}) vector field. No separate
(L^2) or (L^3) bound on either factor is used.

Let (P) be the Leray projection. For (0<\tau\le T), the standard
heat-kernel estimate in dimension three is
\[
\|\nabla e^{\tau\Delta}P f\|_2
\le C\tau^{-3/4}\|f\|_{3/2}.
\tag{2}
\]
The exponent is
\[
\frac12+\frac32\left(\frac{2}{3}-\frac12\right)
=\frac12+\frac14=\frac34.
\]
It is strictly below one, so the time singularity is integrable.

For the bilinear Duhamel operator
\[
\mathcal B(u,v)(t)
=\int_0^t e^{(t-s)\Delta}P(u(s)\cdot\nabla v(s))\,ds,
\]
(1) and (2) imply
\[
\sup_{0\le t\le T}\|\nabla\mathcal B(u,v)(t)\|_2
\le 4 C C_S T^{1/4}
\|\nabla u\|_{L^\infty_tL^2_x}
\|\nabla v\|_{L^\infty_tL^2_x}.
\tag{3}
\]
The factor (4T^{1/4}) follows exactly from
\(\int_0^t(t-s)^{-3/4}ds=4t^{1/4}\).

There is also an (L^2) output estimate. The heat bound from (L^{3/2})
to (L^2), without a derivative, has exponent
\[
\frac32\left(\frac23-\frac12\right)=\frac14,
\]
hence
\[
\sup_{0\le t\le T}\|\mathcal B(u,v)(t)\|_2
\le \frac43 C_0 C_S T^{3/4}
\|\nabla u\|_{L^\infty_tL^2_x}
\|\nabla v\|_{L^\infty_tL^2_x}.
\tag{4}
\]
Thus the nonlinear Duhamel term itself gains both (L^2) and
\(\dot H^1\) control even though the input estimate used only
homogeneous \(\dot H^1\).

## 2. What this does and does not resolve

This calculation removes one specific objection to the alternative
homogeneous-H1 bilinear route: the derivative heat-kernel exponent is
(3/4), not (1), and its time integral is finite. In particular, the
naive endpoint-log-divergence objection would be incorrect for this
source/target pair.

It does **not** by itself verify Proposition 2.1 or Lemma 4.8 of the
target manuscript. That requires checking the exact correction space,
time weights, vector/tensor conventions, pressure projection, boundary
terms, and every additional source term. Nor does (3) establish a global
bound or finite-time blow-up. It is a local bilinear estimate consistent
with the standard local strong-solution mechanism.

## 3. Proof obligations for manuscript transfer

1. Confirm that the manuscript nonlinearity is exactly (u\cdot\nabla v)
   (or use divergence-free equivalence with \(\nabla\cdot(u\otimes v)\)).
2. Confirm the target norm includes \(L^\infty_t\dot H^1_x\), with the
   same time interval and no stronger weighted norm.
3. Verify boundedness of (P) on (L^{3/2}(\mathbb R^3)).
4. Verify the semigroup estimate (2) for the precise domain and boundary
   conditions.
5. Track the constants and any viscosity scaling.
6. Re-run the estimate for each forcing/correction term separately.
7. Compare the resulting (T^{1/4}) smallness factor with the manuscript's
   stated (C_\kappa) norm and contraction threshold.

## 4. Exact exponent regression

The companion checker uses rational arithmetic to verify:
- the spatial Hölder exponents satisfy (1/6+1/2=2/3=1/(3/2));
- the derivative heat exponent is (3/4);
- the time integral exponent is (1/4);
- the undifferentiated heat exponent is (1/4), with time gain (3/4).

The checker is an arithmetic regression only; the functional inequalities
remain justified analytically above.
