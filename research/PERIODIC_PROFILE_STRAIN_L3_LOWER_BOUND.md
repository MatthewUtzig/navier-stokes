# L3 strain lower bound for periodic unforced similarity profiles

**Date:** 2026-12-06  
**Status:** conditional necessary estimate; not a profile-existence or blow-up theorem.

Let W be a smooth, spatially decaying, nontrivial, similarity-time-periodic profile for unforced 3D incompressible Navier–Stokes on R^3, viscosity nu>0. Assume the integrations by parts justify the period-averaged vorticity/enstrophy identity
\[
\overline{\int \Omega\cdot S\Omega}
=\nu\overline A+\frac14\overline B,
\quad A=\|\nabla\Omega\|_2^2,\quad B=\|\Omega\|_2^2,
\]
where Omega=curl W and S=(grad W+grad W^T)/2. Assume M3=sup_s ||S(s)||_3 is finite, and fix a constant C3 in
\[
\|g\|_3\le C_3\|g\|_2^{1/2}\|\nabla g\|_2^{1/2}.
\]

For each s, Holder and this interpolation inequality give
\[
\int\Omega\cdot S\Omega
\le\|S\|_3\|\Omega\|_3^2
\le C_3^2 M_3 B(s)^{1/2}A(s)^{1/2}.
\]
Averaging and applying Cauchy–Schwarz in s yields
\[
\nu\overline A+\frac14\overline B
\le C_3^2M_3\sqrt{\overline A\,\overline B}.
\]
For r=overline A/overline B>0 this implies
\[
M_3\ge C_3^{-2}\left(\nu\sqrt r+\frac1{4\sqrt r}\right)
\ge C_3^{-2}\sqrt\nu.
\]
The minimum follows from AM–GM, with equality at r=1/(4nu).

## Significance and limits

This is a norm-sensitive necessary condition complementary to the L2-strain and weighted L-infinity strain diagnostics. It gives a falsification test only when a rigorous upper bound on sup_s ||S||_3 is available. The value of C3 must use the exact tensor/vector norm convention and be rigorously justified before numerical use. The profile decay, periodicity, exact balance and vanishing boundary terms are hypotheses. This does not construct a profile, prove blow-up, or transfer a profile to compactly supported finite-energy initial data.

## Reproducibility

The companion standard-library script checks only the scalar minimization and derivative signs using exact rational arithmetic for several positive viscosities; it does not validate the PDE identity or determine C3.
