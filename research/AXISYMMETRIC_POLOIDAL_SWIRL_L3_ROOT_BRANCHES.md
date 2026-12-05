# Axisymmetric poloidal–swirl L3 gate: exact root branches and degeneracy

**Date:** 2026-12-05  
**Parent:** `AXISYMMETRIC_POLOIDAL_SWIRL_L3_CONDITION.md`  
**Status:** exact algebraic refinement of the finite-dimensional compatibility condition; not a Navier–Stokes profile or blow-up construction.

## 1. Compatibility polynomial

For normalized swirl amplitude `g=1`, the degree-three pressure compatibility condition is

\[
25b\alpha^2+168\alpha+135b-279b^3=0.
\]

For `b != 0`, the two real roots are

\[
\alpha_\pm(b)=\frac{-168\pm\sqrt{D(b)}}{50b},\qquad
D(b)=27900b^4-13500b^2+28224.
\]

## 2. Uniform exact discriminant margin

Put `x=b^2 >= 0`. Completing the square gives

\[
D=27900\left(x-\frac{15}{62}\right)^2+\frac{824319}{31}.
\]

Consequently

\[
D(b)\ge \frac{824319}{31}>0
\]
for every real `b`. Thus the compatibility equation has two distinct real roots for every nonzero poloidal amplitude, with a uniform discriminant margin. This is stronger and more transparent than merely observing that the quadratic discriminant (as a polynomial in `b^2`) is negative.

## 3. The two branches behave differently at zero poloidal amplitude

The branch with the plus sign has a removable singularity at `b=0`. Rationalizing its numerator gives

\[
\alpha_+(b)=\frac{6b(93b^2-45)}{168+\sqrt{D(b)}}.
\]

It therefore extends continuously by `alpha_+(0)=0`. Its local expansion is

\[
\alpha_+(b)=-\frac{45}{56}b
+\frac{274773}{175616}b^3+O(b^5).
\]

The other branch is genuinely singular:

\[
\alpha_-(b)=-\frac{168}{25b}+\frac{45}{56}b+O(b^3).
\]

Hence the mixed poloidal–swirl compatibility surface contains one branch smoothly approaching the pure-swirl point `(b,alpha)=(0,0)`, while its second branch escapes to infinite `|alpha|` as `b -> 0`. The pure-swirl point itself is obtained directly from the original polynomial and forces `alpha=0`.

## 4. Vieta consistency checks

For every `b != 0`, the roots satisfy

\[
\alpha_++\alpha_-=-\frac{168}{25b},\qquad
\alpha_+\alpha_- = \frac{135-279b^2}{25}.
\]

These identities provide independent exact checks of any numerical root implementation and make the singular branch unavoidable: the root sum diverges like `1/b`, while one root remains bounded.

## 5. Scope and next obstruction

This result resolves only the scalar degree-three pressure-kernel compatibility equation inside the specified axisymmetric homogeneous ansatz. It does not solve the remaining vector profile equation, establish existence or periodicity of a discretely self-similar profile, control the far-field remainder, or prove finite-time blow-up. The next meaningful step remains the full next-order vector equation and matching conditions, not further optimization of this scalar gate.

## 6. Reproduction

Run `python3 -B research/check_axisymmetric_poloidal_swirl_l3_roots.py`. It checks the exact completed-square identity, the positive discriminant margin, Vieta relations and the removable-root rationalization using rational arithmetic.
