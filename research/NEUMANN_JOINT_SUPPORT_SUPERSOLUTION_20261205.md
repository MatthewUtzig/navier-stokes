# Joint-support nonlinear supersolution for the inverse norm

2026-12-05. Conditional theorem and opt-in finite-dimensional verifier.
Extends #552. No actual Appendix B certificate is verified.

Let V range over an independent closed interval matrix box, fix B,
and write R=I-VB, P=R^2, N=B(I+R). For x>=0 define

    T(x)_i = sup_V sum_j |P(V)_ij| x_j,
    K(x)   = sup_V max_i sum_j |N(V)_ij| x_j.

The exact joint support algorithm of #552 computes T and K on positive
rational vectors in its small-dimension scope. Both maps are monotone
and positively homogeneous; T is componentwise subadditive. In fact
|T(x)-T(y)| <= T(|x-y|), by the supremum triangle inequality.

Suppose w>0 and d=w-T(w)>0 componentwise. Put
q=max_i T(w)_i/w_i<1. Then T is q-Lipschitz in the weighted infinity
norm on the closed nonnegative orthant. F(x)=1+T(x) has a unique
nonnegative fixed point x_* by contraction; x_*>=1. This is a robust
majorant, not the pointwise inverse of any particular V.

Set alpha=max_i 1/d_i and x_0=alpha*w. Then
x_0>=1+T(x_0). Define x_(k+1)=1+T(x_k). By monotonicity the sequence
descends, retaining the supersolution inequality. Every x_k>=x_*.

For each V, |P(V)|w<=T(w)<w, and the nonnegative matrix series for
|P(V)| converges. Since x_k>=1+|P(V)|x_k, summation gives
|(I-P(V))^(-1)|1 <= (I-|P(V)|)^(-1)1 <= x_k.
The identity V^(-1)=N(I-P)^(-1) then yields

    ||V^(-1)||_inf <= K(x_k).

All bounds are exact rational. Also alpha <= 1/((1-q) min_i w_i);
therefore K(x_0)=alpha*K(w) is no worse than the scalar receipt of
#552, and monotonicity ensures all later bounds are no worse.

An a posteriori enclosure of the robust fixed point is available:
let delta=||x_k-F(x_k)||_w/(1-q). By contraction,
||x_k-x_*||_w<=delta, so max(1,x_k-delta*w)<=x_*<=x_k.
The lower endpoint is a lower bound for the robust fixed point only,
not a lower bound for the actual inverse norm.

## Exact example

For the strict-rescue box in #552 (radius 1/10, default unit weights),
q=71/100 and the exact scalar inverse bound is 850/29.
Two nonlinear refinements give respectively

    850/29 -> 3147/116 -> 18621/725.

The final robust supersolution is (16579/5800,3901/1160).
No common interval entrywise contraction majorant was needed.

## Scope and reproduction

    python3 -B research/check_neumann_joint_support_supersolution.py --self-test

Retain all earlier candidates and choose the smallest rigorous bound.
The implementation uses exactly two refinements and the existing
dimension-five support cap; no unbounded iteration or large computation.
This is an opt-in research checker, not a production acceptance change.
Input box provenance, paper-theorem correspondence, the actual external
certificate and the unforced blow-up claim remain unverified.
No fleet dispatch.
