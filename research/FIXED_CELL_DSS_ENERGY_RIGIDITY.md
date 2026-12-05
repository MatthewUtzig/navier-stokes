# Fixed-cell energy rigidity for discretely self-similar profiles

**Date:** 2026-12-05  
**Status:** conditional analytic lemma; not a blow-up theorem  
**Parent:** MASTER_PROMPT.md, unforced 3D Navier–Stokes branch

## Exact fixed-cell equation

Let the similarity-cell length be ell(s)=L exp(s/2), and pull a divergence-free profile W back to the unit torus by q(s,z)=W(s,ell(s)z). With the corresponding pressure pi, the transformed equation is

  q_s + (1/2)q + ell(s)^(-1)(q·∇_z)q
    = -ell(s)^(-1)∇_z pi + nu ell(s)^(-2) Δ_z q,
  div_z q = 0.

All coefficients are time dependent. In particular this is not an autonomous stationary-profile equation.

## Energy identity

Take the L2(T^3) inner product with q. Periodicity and div q=0 give

  ∫ q·(q·∇)q dz = ∫ q·∇(|q|^2/2) dz = 0,
  ∫ q·∇pi dz = 0,
  ∫ q·Δq dz = -||∇q||_2^2.

Consequently,

  (1/2) d/ds ||q(s)||_2^2 + (1/2)||q(s)||_2^2
      = -nu ell(s)^(-2)||∇q(s)||_2^2.

Equivalently,

  d/ds ||q(s)||_2^2 + ||q(s)||_2^2
      = -2 nu ell(s)^(-2)||∇q(s)||_2^2 <= 0.

Thus e^s ||q(s)||_2^2 is nonincreasing. More precisely, for s1<s2,

  ||q(s2)||_2^2 <= exp(-(s2-s1)) ||q(s1)||_2^2.

## Conditional DSS rigidity corollary

Suppose, in addition, that the fixed-cell pullback is exactly periodic in similarity time with period T>0: q(s+T,z)=q(s,z). Then its L2 norm is periodic. The decay inequality gives

  ||q(s)||_2^2 = ||q(s+T)||_2^2
      <= exp(-T)||q(s)||_2^2.

Since exp(-T)<1, necessarily ||q(s)||_2=0 for every s. Hence q is identically zero.

This rules out a **nonzero exactly time-periodic fixed-cell profile satisfying this transformed equation and the stated smoothness/periodicity assumptions**. It is a conditional rigidity statement, not a proof that arbitrary Navier–Stokes solutions cannot blow up.

## Critical caveats / audit obligations

1. Verify that the proposed physical solution genuinely induces a unit-torus pullback q with the exact relation q(s+T)=q(s); do not infer this merely from a name such as discretely self-similar.
2. Verify that the moving similarity cell is a legitimate periodic fundamental cell at every s and that the coordinate map preserves the intended physical boundary identifications.
3. Require enough regularity to justify the L2 energy identity, or establish it by approximation for the solution class in question.
4. Confirm that no forcing, boundary flux, defect measure, or source term survives the transformation. Any such term changes the energy balance.
5. Check the sign and normalization of the similarity drift against the exact physical-to-similarity coordinate convention.
6. The result does not rule out asymptotically periodic profiles, nonperiodic profiles, profiles with nontrivial boundary flux, or other blow-up mechanisms.

## Fourier cross-check

For n != 0, let P_n=I-(n⊗n)/|n|^2 be the Leray projector. With Fourier convention exp(2π i n·z), the projected system is

  d qhat_n/ds + (1/2)qhat_n
    + (2π i/ell) P_n sum_{k+m=n} (qhat_k·m) qhat_m
      = -4π^2 nu |n|^2 ell^(-2) qhat_n.

The zero mode satisfies qhat_0' +(1/2)qhat_0=0 because the spatial mean of (q·∇)q vanishes for divergence-free periodic q. Summing the modewise energy identity recovers the physical-space identity above.

## Verification status

The derivation is an integration-by-parts identity under smooth periodic assumptions. It has not been independently checked against a particular claimed blow-up construction, and it does not validate any numerical certificate. Next decisive step: compare the precise DSS definition and physical lattice identifications in the target profile construction with the fixed-cell periodicity hypothesis.
