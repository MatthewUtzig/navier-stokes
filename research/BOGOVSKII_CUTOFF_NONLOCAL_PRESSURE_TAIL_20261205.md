# Nonlocal pressure tail of a finite-annulus Bogovskii cutoff

**Date:** 2026-12-05
**Status:** conditional pressure estimate; not a Navier–Stokes solution or blow-up result.
**Parent:** finite-annulus divergence-free cutoff / DSS profile audit.

## 1. Question

A Bogovskii correction makes a spatial cutoff divergence-free, but pressure is nonlocal. Does the outer correction necessarily create an order-one pressure perturbation in the interior?

Under a global inverse-radius profile bound, the answer is no: the pressure perturbation in a strictly interior ball is quadratic-order small, O(R^-2), and its gradient is O(R^-3). This estimate closes one *spatial* gap in the cutoff construction. It does not control the moving-cutoff time derivative or the full PDE residual.

## 2. Setup and conventions

Work in R^3. Let W be smooth and divergence-free with
|W(y)| <= A/|y| for |y| >= R/2.
Let chi_R be radial, equal to 1 on |y| <= R and 0 on |y| >= 2R, with |grad chi_R| <= C/R. Let z_R be divergence correction supported in R <= |y| <= 2R, and set
V_R = chi_R W + z_R,
where div V_R=0 and
||z_R||_2 <= B R^(1/2).
Assume also the annular profile bound ||W||_{L^2(R<=|y|<=2R)} <= C A R^(1/2). This follows from |W|<=A/|y|.

For a divergence-free field U, use the pressure convention
-Delta p_U = partial_i partial_j(U_i U_j),
with the decaying Newtonian solution, modulo an additive constant. Define delta p_R=p_{V_R}-p_W. Although W need not be in L^2 globally, the pressure difference is well-defined by the absolutely convergent far-field integral under the stated decay.

## 3. Interior pressure estimate

For |x|<=R/2, the pressure difference can be written
delta p_R(x) = integral K_ij(x-y) [V_R,i V_R,j - W_i W_j](y) dy,
where K_ij=partial_i partial_j(1/(4 pi |x-y|)) in the principal-value convention. On the support of the annular correction, |K_ij(x-y)| <= C |x-y|^-3 and |grad_x K_ij(x-y)| <= C |x-y|^-4.

Split the tensor difference into:
(i) the removed tail (chi_R^2-1) W tensor W, supported on |y|>=R;
(ii) the two cross terms chi_R W tensor z_R and z_R tensor chi_R W, supported on the annulus;
(iii) z_R tensor z_R, supported on the annulus.

For |x|<=R/2 and |y|>=R, |x-y| is comparable to |y|.

**Removed tail.** Pointwise decay gives
integral_{|y|>=R} |x-y|^-3 |W(y)|^2 dy
<= C A^2 integral_R^infty r^-3 r^-2 r^2 dr
<= C A^2 R^-2.
For the gradient kernel, the same calculation with r^-4 gives C A^2 R^-3.

**Annular cross and correction terms.** On R<=|y|<=2R, the kernels are O(R^-3) and O(R^-4). Also
||W||_{L^2(annulus)} <= C A R^(1/2), ||z_R||_2 <= B R^(1/2).
Cauchy–Schwarz therefore gives
||chi_R W tensor z_R||_1 + ||z_R tensor chi_R W||_1 <= C A B R,
||z_R tensor z_R||_1 <= B^2 R.
Multiplying by the kernel bounds yields O((A B+B^2)R^-2) for pressure and O((A B+B^2)R^-3) for its gradient.

Consequently,
sup_{|x|<=R/2} |delta p_R(x)| <= C (A^2+A B+B^2) R^-2,
sup_{|x|<=R/2} |grad delta p_R(x)| <= C (A^2+A B+B^2) R^-3.
The constant depends only on dimension and the fixed cutoff profile, not on R.

## 4. Similarity-time consequence

If R=R(s) grows like exp(2 kappa s), then the *instantaneous spatial* pressure defect is O(exp(-4 kappa s)) and its gradient is O(exp(-6 kappa s)), provided A and B are uniform in s.

This is not yet a stability estimate in physical variables: the rescaling of pressure, time dependence of z_R, and the moving-boundary derivative must be included in the complete transformed residual. In particular, no conclusion follows if A or B grows with s.

## 5. Why this is a genuine but limited improvement

The pressure nonlocality objection is not an order-one obstruction for inverse-radius tails with an L2-sized Bogovskii correction. It has a quantitative decay rate in the interior.

Still open:
- establish the Bogovskii correction bounds uniformly for the actual profile family;
- control d/ds z_{R(s)} and all derivatives of the moving cutoff;
- derive the pressure from the corrected field at every time;
- combine the pressure bound with transport, viscosity, and nonlinear interaction errors in a single stability norm;
- prove that the profile itself exists and meets the global hypotheses.

No blow-up theorem is claimed.

## 6. Reproducibility and dimensional check

The radial integrals are
int_R^infty r^-3 dr = (1/2)R^-2,
int_R^infty r^-4 dr = (1/3)R^-3.
The annular L1 products scale as R because each L2 factor scales as R^(1/2); multiplying by the pressure and pressure-gradient kernels gives R^-2 and R^-3 respectively.

The estimate is three-dimensional and uses the Newtonian pressure kernel. Do not reuse these exponents in other dimensions without recomputing the kernel and volume measure.
