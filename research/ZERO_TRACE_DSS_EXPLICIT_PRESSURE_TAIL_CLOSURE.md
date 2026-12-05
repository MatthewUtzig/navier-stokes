# Explicit pressure-tail closure for the zero-trace DSS route

**Date:** 2026-12-05  
**Classification:** conditional analytic lemma; not a blow-up proof.  
**Parent:** `research/INDEPENDENT_ZERO_TRACE_AUDIT.md` in the X24 zero-trace audit workspace.

## Statement

Let (F_{ij}=W_iW_j) on (mathbb R^3), and assume for (R=|x|\ge R_0\ge1)
[
|F(y)|\le C_0(1+|y|)^{-2},\qquad
|\nabla F(y)|\le C_1(1+|y|)^{-3}.
]
Assume the pressure is the decaying whole-space representative
[
q=\sum_{i,j} R_iR_jF_{ij},
]
with the standard distributional kernel decomposition: a local multiple of (F), plus principal-value kernels (K_{ij}) satisfying
[
|K_{ij}(z)|\le c_K|z|^{-3},\qquad
\int_{|z|=1}K_{ij}(z)\,dS(z)=0.
]
Then the pressure obeys the pointwise bound
[
|q(x)|\le C\,(C_0+C_1)R^{-2}
]
for (R\ge 2R_0), where (C) depends only on the finite tensor sum, kernel constants and local delta coefficient.

The decay rate is exactly the one needed to make (Q(s,\rho,\theta)=r^2q(s,r\theta)) bounded on unit log-radial slabs. It does **not** by itself bound derivatives of (Q) in (L^\infty); the weak (H^{-1}) pressure-gradient argument must be kept separate.

## Proof by three regions

Write (z=x-y), (R=|x|), and split the principal-value integral into:

1. **Near field:** (|z|<R/2). Since the ball is centered at the kernel singularity and the kernel has zero spherical mean, subtract (F(x)). On this ball, (|x-\tau z|\ge R/2), so
   [
   |F(x-z)-F(x)|\le 8 C_1 R^{-3}|z|.
   ]
   Hence each kernel contribution is bounded by
   [
   4\pi c_K\,8C_1R^{-3}\int_0^{R/2}dr
   =16\pi c_KC_1R^{-2}.
   ]

2. **Middle field:** (|z|\ge R/2), (|y|\le2R). Here (|K(z)|\le8c_KR^{-3}), and
   [
   \int_{|y|\le2R}|F(y)|dy
   \le4\pi C_0\int_0^{2R}dr=8\pi C_0R.
   ]
   The product is at most (64\pi c_KC_0R^{-2}).

3. **Far field:** (|y|>2R). Then (|z|\ge|y|/2), so
   [
   |K(z)F(y)|\le8c_KC_0|y|^{-5}.
   ]
   Integrating in three dimensions gives
   [
   32\pi c_KC_0\int_{2R}^{\infty}r^{-3}dr
   =4\pi c_KC_0R^{-2}.
   ]

The local delta contribution is bounded by (C_\delta C_0R^{-2}). Summing the finitely many tensor components proves the claim.

## Exact assumptions that must not be hidden

- The pressure gauge is the decaying double-Riesz representative. A harmonic component is not controlled by this estimate and must be excluded from the actual reconstructed solution, not merely declared absent.
- The derivative bound on (F) must be uniform in similarity time.
- The kernel cancellation is used only on the centered near-field ball.
- The estimate assumes the tensor-product pressure reconstruction; it does not establish it from the profile equation.
- No estimate for (\nabla q) in (L^\infty) follows. For the time-regularity step, one must formulate (\nabla Q\) as a distribution in (H^{-1}) on fixed log-radial slabs and prove uniform constants with nested cutoffs.

## Consequence and remaining gap

Under the stated assumptions, (r^2q(s,r\theta)=O(1)). This closes the *bounded-pressure* input in the proposed log-radial (H^{-1}) bootstrap. The following remain independent obligations: derive the velocity and gradient tails from the candidate profile; establish the exact cutoff identity (S(R)=L+O(R^{-1})); prove the uniform slab weak formulation; and verify that the reconstructed physical solution lies in the endpoint (L^\infty_tL^3_x) continuation class.

This is a conditional pressure estimate, not evidence that the zero-trace branch or the claimed blow-up construction is correct.
