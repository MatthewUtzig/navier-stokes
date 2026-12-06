# NS-07-S6: explicit radial-homotopy solenoidal cutoff for a DSS 1/r tail

**Date:** 2026-12-06  
**Evidence:** R1 conditional analytic lemma; scalar regression checks passed.  
**Base:** `26957c95017ba0d79a70aa4225ef50af275f5c95`  
**Scope:** alternative to the annular Bogovskii correction in NS-07-S3. This does not establish a DSS profile, nonlinear stability, or blow-up.

## 1. Statement

Let W be smooth and divergence-free on R^3, with
[
|W(y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(y)|\le C_1(1+|y|)^{-2}.
]
For any R>=1 choose a smooth radial cutoff chi_R equal to one on B_R, zero outside B_(2R), with
[
|\nabla\chi_R|\le c_1/R,\qquad
|\nabla^2\chi_R|\le c_2/R^2.
]
Then there exists an explicit smooth compactly supported divergence-free W_R, equal to W on B_R, such that
[
\|W_R-W\|_{\dot H^1}^2\le C R^{-1},\qquad
\|W_R\|_2^2\le C R.
]
The constant depends on C_0,C_1,c_1,c_2 and the fixed local profile bounds, not on R.

## 2. Explicit vector potential

Define the radial Poincare-homotopy potential
[
A(y)=\int_0^1 t\,W(ty)\times y\,dt.
]
For divergence-free W,
[
\nabla\times(F\times y)=2F+(y\cdot\nabla)F-y\,\nabla\cdot F
]
and hence
[
\nabla\times[tW(ty)\times y]
=2tW(ty)+t^2(y\cdot\nabla W)(ty)
=\frac{d}{dt}[t^2W(ty)].
]
Integration from zero to one gives curl A=W.

Put r=|y| and
[
I_1(r)=\int_0^1\frac{t}{1+rt}\,dt
=\frac{r-\log(1+r)}{r^2},
]
[
I_2(r)=\int_0^1\frac{t^2}{(1+rt)^2}\,dt
=\frac{1+r-2\log(1+r)-(1+r)^{-1}}{r^3},
]
with continuous limits I_1(0)=1/2 and I_2(0)=1/3.

The inequality log(1+r)>=r/(1+r) implies
[
I_1(r)\le(1+r)^{-1},\qquad
rI_2(r)\le(1+r)^{-1}.
]
Indeed, after clearing positive denominators, each reduces to log(1+r)>=r/(1+r).

Therefore
[
|A(y)|\le C_0rI_1(r)
=C_0\frac{r-\log(1+r)}r\le C_0.
]
Differentiation under the integral gives
[
|\nabla A(y)|\le C_0I_1(r)+C_1rI_2(r)
\le\frac{C_0+C_1}{1+r}.
]
No angular symmetry, spherical-harmonic cancellation, or singular-integral gauge estimate is needed.

## 3. Solenoidal cutoff

Set
[
W_R=\nabla\times(\chi_RA)
=\chi_RW+\nabla\chi_R\times A.
]
Then W_R is smooth, divergence-free and supported in B_(2R). Since chi_R=1 and grad chi_R=0 on B_R, W_R=W there.

The error is
[
W_R-W=(\chi_R-1)W+\nabla\chi_R\times A.
]
Its gradient is bounded by the sum of
[
(1-\chi_R)\nabla W,\quad
|\nabla\chi_R||W|,\quad
|\nabla^2\chi_R||A|,\quad
|\nabla\chi_R||\nabla A|.
]
The exterior derivative tail satisfies
[
\int_{|y|>R}|\nabla W|^2dy
\le4\pi C_1^2\int_R^\infty r^2(1+r)^{-4}dr
\le C C_1^2/R.
]
On R<r<2R, each of the last three pointwise terms is O(R^-2); the shell volume is O(R^3), so each squared L2 contribution is O(R^-1). Thus
[
\boxed{\|W_R-W\|_{\dot H^1}\le C R^{-1/2}.}
]
Also
[
\|W_R\|_2^2\le C\int_{r<2R}(1+r)^{-2}dy
+C R^{-2}|B_{2R}\setminus B_R|\|A\|_\infty^2
\le C R.
]
Each datum has finite kinetic energy; the energy is not uniformly bounded as R tends to infinity.

## 4. Pointwise tail, pressure, and heat consequences

On R<r<2R, |W_R|<=C/R by the bounds on W, A and grad chi_R. Outside B_(2R), W_R=0. Consequently
[
|W-W_R|\le C/R\quad(r\ge R),
\qquad
|W\otimes W-W_R\otimes W_R|
\le C r^{-2}\mathbf1_{r\ge R}.
]
For x in B_(R/2), the pressure difference has no local singular contribution because its stress source is supported outside B_R. Using the double-Riesz kernel K(z)=O(|z|^-3) and its gradient O(|z|^-4), the absolutely convergent tail integrals give
[
|p[W](x)-p[W_R](x)|\le C R^{-2},\qquad
|\nabla p[W](x)-\nabla p[W_R](x)|\le C R^{-3}.
]
These bounds presume the pressure is defined by the same whole-space Riesz-transform convention for both fields.

For positive viscosity nu and t>0, the Gaussian heat kernel and the support/pointwise error bound imply
[
\|e^{\nu t\Delta}(W-W_R)\|_{L^\infty(B_{R/2})}
\le \frac{C}{R}\exp\!\left(-\frac{R^2}{C\nu t}\right).
]
This is a heat-semigroup tail estimate only; it is not a nonlinear Navier-Stokes stability estimate.

## 5. DSS equivariance

If W(s+S,y)=QW(s,Q^Ty) for Q in SO(3), then
[
A(s+S,y)=QA(s,Q^Ty)
]
because proper rotations preserve cross products. A radial cutoff commutes with Q, so W_R has the same DSS recurrence. This statement is pointwise in s and does not yet bound the s-derivative of the cutoff correction.

## 6. Comparison with the Bogovskii construction

The existing NS-07-S3 route uses a bounded right inverse of divergence on a fixed annulus. This homotopy route replaces that operator with an explicit potential and an algebraic curl. It has the same O(R^-1/2) homogeneous-H1 error and O(R) kinetic-energy cost, exact agreement on B_R, and compatible pointwise tail estimates.

Potential advantages are explicit constants, no annular elliptic solve, and direct SO(3)-equivariance. The key remaining comparison is time dependence: a moving-profile residual requires estimates for A_s, equivalently a suitable tail estimate for W_s, not just the spatial bounds proved here.

## 7. Limitations and next obligations

This result does not establish:
1. existence of a nonzero DSS profile with the assumed pointwise tails;
2. the profile certificate or any interval-arithmetic verification;
3. time-derivative bounds for A(s,y) or the moving cutoff residual;
4. nonlinear stability or persistence of the profile's unstable/stable manifold;
5. admissibility under any stronger topology than the stated homogeneous-H1 approximation;
6. finite-time breakdown for the unforced Navier-Stokes equations.

Next: derive a conditional A_s bound from the profile equation with explicit pressure-tail hypotheses, then compare the resulting moving-cutoff residual against NS-07-S4/S5 without duplicating their Bogovskii estimates.
