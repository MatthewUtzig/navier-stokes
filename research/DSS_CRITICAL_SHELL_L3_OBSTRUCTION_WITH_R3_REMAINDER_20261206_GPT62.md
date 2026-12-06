# Quantitative critical-shell obstruction with a decaying DSS tail remainder

**Date:** 2026-12-06
**Status:** rigorous conditional lemma; exact-rational regression companion.
**Scope:** excludes a nonzero log-periodic critical r^-1 leading tail from global L^3 when the remainder is O(r^(-1-delta)). It is not a Navier–Stokes blow-up construction.

## Theorem

Let L>0, delta>0, and let G:R x S^2 -> R^3 be measurable, L-periodic in its first variable, with
\[
 A:=\int_0^L\int_{S^2}|G(\eta,\omega)|^3\,d\omega\,d\eta>0,
 \qquad \|G\|_{L^\infty}\le C_G.
\]
Suppose that for r>=r0>=1,
\[
 W(r\omega)=r^{-1}G(\log r-\sigma,\omega)+E(r,\omega),
 \qquad |E(r,\omega)|\le C_Er^{-1-\delta},
\]
uniformly in omega, for a fixed phase sigma. Then W is not in L^3 on the exterior region.

For every integer k>=0 with e^(kL)>=r0, let
\[
 \mathcal S_k=\{e^{kL}\le |x|<e^{(k+1)L}\}.
\]
Then
\[
 \boxed{\int_{\mathcal S_k}|W(x)|^3\,dx
 \ge A-\frac{12\pi C_G^2C_E}{\delta}e^{-\delta kL}.}
\]
The error is geometrically summable in k, while the leading contribution is A on every shell. Hence every sufficiently large shell contributes at least A/2 and the exterior L^3 integral diverges.

For delta=2 this recovers the sharper bound 6 pi C_G^2 C_E e^(-2kL) used in the earlier O(r^-3) special case.

## Proof

Put a(r,omega)=r^-1 G(log r-sigma,omega) and b=E. For nonnegative a0=|a| and b0=|b|,
\[
 |a+b|^3\ge (a_0-b_0)_+^3\ge a_0^3-3a_0^2b_0.
\]
On S_k, polar coordinates and eta=log r-sigma give
\[
 \int_{\mathcal S_k}|a|^3dx
 =\int_{kL-\sigma}^{(k+1)L-\sigma}\int_{S^2}|G(\eta,\omega)|^3d\omega d\eta=A.
\]
The error obeys
\[
 3|a|^2|b|\le 3C_G^2C_Er^{-3-\delta}.
\]
Thus
\[
 \int_{\mathcal S_k}3|a|^2|b|dx
 \le 12\pi C_G^2C_E\int_{e^{kL}}^{e^{(k+1)L}}r^{-1-\delta}dr
 \le \frac{12\pi C_G^2C_E}{\delta}e^{-\delta kL}.
\]
Subtracting proves the shell bound. Since delta L>0, the error series converges and tends to zero, so the positive shell mass A cannot be cancelled.

## Twisted DSS return

If the angular profile is periodic only after a fixed orthogonal transformation Q, apply the argument over the full return period and change variables omega -> Q omega on each return. Surface measure and the angular L^3 norm are invariant under Q, so the same shell-mass argument applies to the full return period.

## Connection to Navier–Stokes DSS analysis

For an exact discretely self-similar profile with a nonzero log-periodic critical r^-1 tail, this proves failure of global strong L^3 under the stated uniform remainder bound. In settings where the Escauriaza–Seregin–Sverak endpoint criterion applies to the associated physical solution, this is a compatibility obstruction, not a contradiction by itself: the criterion concerns the physical solution's time-dependent L^3 control, and the profile-to-solution transfer must be proved.

## Limitations and retained proof obligations

- Periodicity (or a full twisted return) and the uniform O(r^(-1-delta)) remainder are hypotheses.
- A>0 is essential; this theorem does not show that a candidate profile has a nonzero leading coefficient.
- No profile existence, admissible initial-data realization, or finite-time singularity is established.
- For a localized physical solution, prove the lower shell bound on a growing family of physical annuli and control all cutoff/outer-region errors.
- Do not infer finite-time blow-up from this norm classification alone.

## Reference

Escauriaza, Seregin and Sverak (2003), “L_{3,infinity}-solutions of Navier–Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58(2), 211–250.
