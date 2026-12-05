# Fractional homogeneous-Sobolev tracking criterion for discretely self-similar blow-up

**Date:** 2026-12-05  
**Status:** conditional scaling lemma; no profile, certificate, or blow-up solution is constructed.  
**Parent:** SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md

## 1. Exact fractional scaling

Let tau=T-t, s=-log(tau/T), y=x/sqrt(tau), and
u(t,x)=tau^(-1/2)U(s,y), U=W+E.
For homogeneous Sobolev order sigma in dimension three, the Fourier scaling law gives
`||u(t)||_{Hdot^sigma}=tau^(1/4-sigma/2)||U(s)||_{Hdot^sigma}`.
Indeed, for f_ell(x)=f(x/ell), `||f_ell||_{Hdot^sigma}=ell^(3/2-sigma)||f||_{Hdot^sigma}`.

## 2. Tracking-to-blow-up lemma

Fix sigma>1/2. Suppose a classical unforced solution on [t0,T) has the similarity representation above and, along s_n -> infinity,
`||W(s_n)||_{Hdot^sigma} >= c0 > 0`, while `||E(s_n)||_{Hdot^sigma} -> 0`.
By the reverse triangle inequality, `||U(s_n)||_{Hdot^sigma} >= c0/2` for all sufficiently large n. With t_n=T-T exp(-s_n),
`||u(t_n)||_{Hdot^sigma} >= (c0/2)(T-t_n)^(-(sigma/2-1/4)) -> infinity`.
Thus a continuation through T bounded in Hdot^sigma is excluded.

If the profile obeys `W(s+P,y)=R W(s,R^{-1}y)` for an orthogonal isometry R, then its homogeneous Sobolev norm is invariant under this recurrence. A single phase with nonzero finite norm supplies the recurrent lower bound.

## 3. Criticality

The similarity exponent is `1/4-sigma/2`:
- sigma>1/2: tracking a nonzero recurrent profile forces norm blow-up.
- sigma=1/2: the norm is scale invariant; this argument gives no divergence.
- sigma<1/2: the scaling factor tends to zero; this argument gives no blow-up conclusion.

At sigma=1, the rate is `(T-t)^(-1/4)`, recovering the existing global dot-H1 criterion. The interval 1/2<sigma<1 may be useful if a stability theorem supplies global fractional tracking but not full dot-H1 convergence.

## 4. Proof obligations

1. E=U-W must tend to zero in the **global** Hdot^sigma(R^3) norm, not merely locally, weakly, or in a weaker topology.
2. W(s*) must have nonzero finite Hdot^sigma norm.
3. The DSS recurrence must be an orthogonal spatial isometry; affine or non-isometric maps require a separate norm factor.
4. The physical solution must solve the unforced equation and satisfy the required initial-data class.
5. Compare the exact topology and exponents in the target stability theorem; do not silently strengthen them.
6. If using a 1/r far-field profile, prove its Hdot^sigma membership from the actual angular leading term and differentiated remainder; do not infer it from pointwise O(1/r) alone without a low-frequency argument.

## 5. Scope and possible use

This extends the dot-H1 tracking lemma to every Sobolev order strictly above the Navier–Stokes critical index 1/2. It can reduce the regularity burden only if the actual stability theorem supplies global Hdot^sigma tracking for some sigma in (1/2,1). It does not establish that the Alpöge–Buckmaster construction satisfies this hypothesis, and it does not verify the missing numerical certificate. The result is a conditional norm-divergence bridge, not a blow-up construction or independent proof of the Clay problem.
