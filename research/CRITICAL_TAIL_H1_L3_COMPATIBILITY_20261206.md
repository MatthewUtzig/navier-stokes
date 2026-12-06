# Critical r^-1 profile tails: simultaneous dot-H1 finiteness and L3 failure

**Date:** 2026-12-06
**Status:** conditional tail lemma; exact radial integrability argument
**Parent:** `SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md` and `LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md`.

## 1. Tail hypothesis

For a fixed similarity phase, suppose a smooth vector field satisfies, for r >= r0,

W(r,omega) = r^-1 a(omega) + R(r,omega),

where a is nonzero in L3(S2) and ||R(r,.)||_L3(S2) <= C r^(-1-delta), delta>0. Also assume |grad W(r,omega)| <= C1 r^-2 and local square-integrability of grad W. The derivative estimate is an additional hypothesis: |W| <= C/r alone does not imply it.

## 2. Global L3 divergence

Let A=||a||_L3(S2)>0. Reverse triangle gives

||r W(r,.)||_L3(S2) >= A - r ||R(r,.)||_3 >= A-C r^-delta.

Choose r1 so C r1^-delta <= A/2. For r>=r1,

||W(r,.)||_L3(S2) >= A/(2r).

Spherical coordinates then yield

integral_{r1<=|y|<=R} |W(y)|^3 dy >= (A^3/8) integral_{r1}^R dr/r = (A^3/8) log(R/r1).

Hence W is not in L3(R3), with a quantitative logarithmic divergence.

## 3. Global homogeneous H1 compatibility

The gradient tail gives

integral_{|y|>=r0} |grad W|^2 dy <= 4 pi C1^2 integral_{r0}^infinity r^-4 r^2 dr = 4 pi C1^2/r0.

With local square-integrability, grad W belongs to L2(R3). Thus the two conclusions coexist:

grad W in L2(R3), while W is not in L3(R3).

This is useful for a 1/r-tail DSS profile: global dot-H1 tracking can be meaningful even though the profile's global L3 norm is infinite.

## 4. Transfer caveat

W not in L3 is not automatically U=W+E not in L3. Cancellation by E is possible unless the tracking topology controls the far-field tail. In particular, global dot-H1 convergence of E does not imply global L3 convergence, and convergence on each fixed ball does not control the far-field L3 tail. To transfer the lower bound to U, one needs a tail-uniform estimate, for example ||r E(r,.)||_L3(S2) <= A/4 for all sufficiently large r, or another explicit annular lower-bound argument.

Therefore the Escauriaza-Seregin-Sverak endpoint criterion cannot be invoked merely from a global dot-H1 tracking statement. This is a compatibility and proof-audit lemma, not a blow-up theorem or a refutation of any construction.

## 5. Exact radial regression

In three dimensions, the L3 radial integrand for r^-1 is r^2 r^-3 = r^-1 (logarithmically divergent); the L2 radial integrand for a gradient tail r^-2 is r^2 r^-4 = r^-2 (integrable). The companion checker verifies these exponents and the general threshold beta*p>d. It is a regression aid; the analytic reverse-triangle and spherical-coordinate argument carries the proof.
