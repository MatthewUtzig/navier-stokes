# No-go for universal positivity of compactly localized radial swirl flux

**Date:** 2026-12-06
**Parent:** `AXISYMMETRIC_SWIRL_PRESSURE_TERM_RADIAL_FLUX_IDENTITY_20261206_GPT62.md`
**Status:** exact localization obstruction with an explicit smooth divergence-free test field.
**Scope:** rules out a naive positive-weight localization of one favorable whole-radius identity; it does not rule out signed-source or coupled estimates.

## 1. Exact weighted identity

The unweighted swirl-pressure contribution is
\[
-\xi^2-2r\xi\partial_r\xi=-\partial_r(r\xi^2).
\]
For a nonnegative compactly supported radial weight \(\phi\), integration by parts gives
\[
I_\phi[\xi]
=\int_0^\infty \phi(r)r[-\partial_r(r\xi^2)]\,dr
=\int_0^\infty (r\phi(r))'\,r\xi(r)^2\,dr.
\tag{1}
\]
There is no boundary term when \(r\phi\) is compactly supported.

## 2. Sign-change theorem

Let \(\phi\in C_c^1((0,\infty))\) be nonnegative and not identically zero, and set \(\psi(r)=r\phi(r)\). Then \(\psi\ge0\), is compactly supported, and is nonzero. Since
\[
\int_0^\infty \psi'(r)\,dr=0,
\]
\(\psi'\) cannot be nonnegative everywhere: otherwise \(\psi\) would be nondecreasing from zero and could not return to zero after becoming positive. Thus \(\psi'<0\) on a nonempty open interval.

Choose a nonzero \(\xi\in C_c^\infty\) supported inside that interval. Equation (1) then gives
\[
I_\phi[\xi]<0.
\]
Likewise, choosing support where \(\psi'>0\) gives a positive value. Therefore no nonzero nonnegative compact radial cutoff makes the localized swirl term nonnegative for every smooth swirl profile.

This is not merely an arbitrary scalar test: for axisymmetric velocity, the pure-swirl field
\[
u(r,\theta,z)=r\xi(r)e_\theta
\]
is smooth, compactly supported away from the axis, divergence-free, and finite-energy. The counterexample is admissible as smooth initial velocity data for the unforced equations with any \(\nu>0\).

## 3. Explicit polynomial witness

Take
\[
\phi(r)=(r-1)^2(2-r)^2\quad(1<r<2),
\]
and zero otherwise. On \(1<r<2\),
\[
(r\phi)'=(r-1)(2-r)(-5r^2+9r-2).
\]
For \(9/5\le r\le19/10\), the quadratic factor is strictly negative: its derivative \(-10r+9<0\), and its value at \(9/5\) is \(-2\). The other two factors are positive. Hence \((r\phi)'<0\) throughout this interval.

Any nonzero smooth bump \(\xi\) supported in \((9/5,19/10)\) yields \(I_\phi[\xi]<0\). The weight is C1 at its support endpoints, which is sufficient for (1); a standard smooth compact cutoff can also be used, since the strict negative interval persists under a sufficiently small C1 perturbation.

## 4. Research consequence

The full radial identity has a favorable nonnegative integral under vanishing boundary flux, but a compactly localized radial observer necessarily introduces a sign-changing commutator coefficient. A proof cannot simply multiply the global identity by a compact cutoff and retain positivity.

Viable alternatives include:
1. keep the exact signed boundary/commutator debit in the same-trajectory source ledger;
2. use a noncompact monotone weight and prove its tail flux vanishes with the actual solution;
3. combine the localized swirl term with pressure, transport, and diffusion terms in a new inequality that controls the negative region.

This obstruction is local to the proposed multiplier argument. It does not exclude a different localized estimate or an unforced blow-up mechanism.

## 5. Exact regression

Run:
```sh
python3 -B -W error research/check_compact_radial_swirl_weight_sign_obstruction_20261206.py
```

**Claim status:** exact sign obstruction to universal positivity for compact radial weights; no blow-up or regularity theorem claimed.
