# Shrinking-radius pressure far-field debt: an energy-class obstruction

Date: 2026-12-06 UTC
Status: exact functional obstruction to closing the moving-radius far-field estimate from the Leray energy inequality alone; not a statement that Navier–Stokes realizes the extremizing time profile.

## 1. Starting estimate

For the pressure source \(S=\operatorname{tr}((\nabla u)^2)\), the exterior part of a Calderón–Zygmund Hessian split at radius \(R(t)>0\) satisfies
\[
F_{R(t)}(x(t),t)
\le C R(t)^{-3}\|S(t)\|_{L^1}
\le C R(t)^{-3}\|\nabla u(t)\|_2^2.
\]
For a Leray–Hopf solution, the energy inequality gives only
\[
\int_0^T D(t)\,dt
\le \frac{\|u_0\|_2^2}{2\nu},
\qquad D(t)=\|\nabla u(t)\|_2^2.
\]
If the split radius is fixed below by \(R_*>0\), this yields a finite time-integrated far-field debt bounded by \(C R_*^{-3}\|u_0\|_2^2/(2\nu)\).

## 2. No uniform bound for a shrinking split radius

There is no bound on
\[
\int_0^T R(t)^{-3}D(t)\,dt
\]
depending only on \(\int_0^T D(t)dt\) when \(R(t)\downarrow0\) is allowed.

A discrete exact witness makes the obstruction explicit. On disjoint time intervals \(I_n\) accumulating at \(T\), prescribe
\[
R(t)=2^{-n},\qquad \int_{I_n}D(t)dt=2^{-n}.
\]
Then the energy-class budget is finite:
\[
\sum_{n=1}^\infty\int_{I_n}D(t)dt
=\sum_{n=1}^\infty2^{-n}=1,
\]
but the weighted far-field majorant diverges:
\[
\sum_{n=1}^N R_n^{-3}\int_{I_n}D(t)dt
=\sum_{n=1}^N2^{3n}2^{-n}
=\sum_{n=1}^N4^n\longrightarrow\infty.
\]
This is a counterexample to the proposed *functional estimate from the energy budget alone*. It is not a constructed Navier–Stokes trajectory and does not show that the actual pressure debt diverges.

## 3. Consequence for a moving material core

A pressure argument that shrinks its localization radius with a candidate blow-up core cannot invoke the global energy inequality to control the exterior term uniformly. It needs at least one additional ingredient:

1. a weighted enstrophy estimate \(\int R(t)^{-3}D(t)dt<\infty\);
2. a better far-field cancellation or moment estimate than \(R^{-3}\|S\|_1\);
3. a decomposition whose far-field radius stays bounded below while the local estimate remains valid; or
4. a dynamical relation tying the enstrophy concentration to the core radius strongly enough to make the weighted integral finite.

This sharpens the pressure-Hessian closure obligation: fixed-radius time integrability is available from energy, but it does not automatically follow for a shrinking radius.

## 4. Verification scope

The companion checker uses exact rational arithmetic to verify the summable energy budget and the diverging weighted partial sums. The result is a functional-analysis obstruction to an energy-only estimate, not a lower bound on the pressure Hessian of a Navier–Stokes solution.

**Conclusion:** the exterior pressure debt is time-integrable at any fixed radius, but energy-class control alone cannot justify sending that radius to zero along a putative singular core.
