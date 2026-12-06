# DSS critical-shell obstruction with a shellwise-L3 remainder

**Date:** 2026-12-06 UTC
**Status:** rigorous conditional lemma; strictly weakens the pointwise remainder hypothesis in the earlier critical-shell estimate. Not a profile-existence or blow-up theorem.

## Theorem

Let L>0 and let G be measurable and L-periodic on R x S^2, with
\[
A=\int_0^L\int_{S^2}|G(\eta,\omega)|^3\,d\omega\,d\eta>0.
\]
For r>=r0>=1, write
\[
W(r\omega)=r^{-1}G(\log r-\sigma,\omega)+E(r,\omega).
\]
Let S_k={e^{kL}<=|x|<e^{(k+1)L}}, for all k with e^{kL}>=r0. Assume only that
\[
\|E\|_{L^3(S_k)}\longrightarrow0
\quad (k\to\infty).
\]
No pointwise bound, angular uniformity, or derivative bound on E is required for this conclusion. Then W is not in L^3 on the exterior. More quantitatively, for every sufficiently large k such that
\[
\|E\|_{L^3(S_k)}\le\tfrac12 A^{1/3},
\]
we have
\[
\boxed{\int_{S_k}|W|^3\,dx\ge A/8.}
\]

## Proof

Put a(r,omega)=r^{-1}G(log r-sigma,omega). Polar coordinates and eta=log r-sigma give
\[
\|a\|_{L^3(S_k)}^3
=\int_{kL-\sigma}^{(k+1)L-\sigma}\int_{S^2}|G|^3\,d\omega d\eta=A
\]
by periodicity. The reverse triangle inequality in L^3 gives
\[
\|W\|_{L^3(S_k)}
=\|a+E\|_{L^3(S_k)}
\ge \|a\|_{L^3(S_k)}-\|E\|_{L^3(S_k)}
\ge A^{1/3}/2.
\]
Cubing proves the shell lower bound A/8. Infinitely many disjoint shells each contribute at least A/8, so the exterior L^3 integral diverges.

## Why this strengthens the earlier estimate

The earlier O(r^-3) pointwise remainder implies a geometrically decaying shellwise L^3 norm. The present result needs only that the shellwise L^3 error tends to zero. It therefore covers highly nonuniform angular and radial remainders that may not admit a useful pointwise envelope.

The condition is still a hypothesis about the actual profile: it must be proved from the PDE/certificate. It does not follow from weak convergence or an unquantified asymptotic expansion.

## Navier–Stokes interpretation

A nonzero log-periodic critical r^-1 leading coefficient cannot be repaired into a global L^3 profile by any remainder whose L^3 norm on each geometric shell tends to zero. Thus a candidate DSS profile that is required to have global L^3 must either have zero leading coefficient in L^3(S^2 x [0,L]) or fail this shellwise-small-remainder condition.

This is a spatial profile obstruction only. It is not a physical-time L^3 transfer theorem and does not contradict a blow-up construction unless that construction separately requires the profile to lie in global L^3. The Escauriaza–Seregin–Šverák endpoint criterion concerns the physical solution and must not be applied directly to a nonlocalized profile.

## Verification boundary

- The only analytic tool beyond polar coordinates is reverse Minkowski in L^3.
- No PDE profile, pressure, initial-data matching, or finite-time singularity is constructed.
- The accompanying exact-rational regression checks the scalar threshold (a-e)^3 >= a^3/8 for 0<=e<=a/2; it is a bookkeeping check, not a substitute for the functional-analytic proof.
