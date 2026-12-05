# Period-averaged residual budget: explicit fractional-Betchov profile floor

**Date:** 2026-12-05
**Status:** conditional necessary estimate for approximate profiles; no profile construction or blow-up theorem.

## Setup

Let (W(s,x)) be smooth, divergence-free, decaying on (mathbb R^3), periodic in similarity time with period (P). Let
\[
X(s)=\|\nabla W(s)\|_2,\quad
Y(s)=\|\Delta W(s)\|_2,\quad
A=\overline{Y^2}>0,\quad B=\overline{X^2}>0,
\]
where the overbar denotes the average over one period. Suppose its profile equation has residual (mathcal R), and the corresponding enstrophy identity is
\[
\frac12G'(s)+\nu Y(s)^2+N_{\rm adv}(s)+\frac14G(s)
=e(s),\quad
G=X^2,\quad e(s)=\langle\mathcal R(s),-\Delta W(s)\rangle.
\]
Assume the period-averaged identity is valid (so the average of (G') vanishes), and use the fractional-Betchov estimate
\[
|N_{\rm adv}(s)|\le C_f X(s)^{3/2}Y(s)^{3/2},
\qquad C_f=\frac1{3\sqrt6\pi}.
\]
Define the normalized period residual budget
\[
R_2=\left(\overline{\|\mathcal R(s)\|_2^2}\right)^{1/2},
\qquad \eta=\frac{R_2}{\sqrt B}.
\]

## Theorem

If (0\le\eta<\sqrt\nu), then
\[
\boxed{
X_*:=\operatorname*{ess\,sup}_s X(s)
\ge \frac1{C_f}\,
\frac{4\nu z_*-2\eta}{3\sqrt{z_*}},
\qquad
z_* = \frac{\sqrt{\eta^2+3\nu}-\eta}{2\nu}.
}
\]
At zero residual this reduces exactly to the fractional-Betchov profile floor
\[
X_*\ge \frac{12\pi}{3^{1/4}}\nu^{3/4}.
\]
As (eta\uparrow\sqrt\nu), the lower bound tends to zero; beyond that threshold this argument gives no positive floor.

## Proof

Averaging the enstrophy identity over a period gives
\[
\nu A+\frac14B
\le \overline{|N_{\rm adv}|}+|\overline e|.
\]
By Hölder,
\[
\overline{X^{3/2}Y^{3/2}}
\le X_* B^{1/4}A^{3/4}.
\]
By Cauchy–Schwarz in space and similarity time,
\[
|\overline e|
\le R_2\sqrt A.
\]
Set (r=A/B>0) and (eta=R_2/\sqrt B). Dividing by (B) yields
\[
\nu r+\frac14
\le C_f X_* r^{3/4}+\eta r^{1/2}.
\]
Therefore
\[
C_fX_*\ge f(r)
:=\nu r^{1/4}+\frac14r^{-3/4}-\eta r^{-1/4}.
\]
Writing (z=\sqrt r), the derivative equation (f'(r)=0) is equivalent to
\[
4\nu z^2+4\eta z-3=0.
\]
It has the unique positive root (z_*) displayed above. When (eta^2<\nu), the numerator
(\nu z^2-\eta z+1/4) is strictly positive for every (z>0), and (f) tends to (+\infty) at both endpoints (r\downarrow0) and (r\to\infty). Thus this critical point is the global minimum. Using the critical equation to simplify its value gives
\[
f(r_*)=\frac{4\nu z_*-2\eta}{3\sqrt{z_*}}.
\]
This proves the bound.

## Interpretation and limitations

- This replaces a pointwise-in-s residual condition by a single period-averaged (L^2_sL^2_x) residual budget.
- The normalization by (sqrt B) is essential: (eta) is dimensionless relative to the profile's RMS strain.
- The estimate is useful for screening approximate numerical profiles: if a certified residual budget and strain RMS give (eta<sqrt
u), the peak strain cannot be arbitrarily small.
- It is a necessary condition only. It does not certify a profile, its boundary decay, the numerical certificate, nonlinear stability, or a physical Navier–Stokes blow-up solution.
- The argument requires the exact period-averaged enstrophy identity, including vanishing boundary fluxes. Those hypotheses must be independently justified for any proposed profile.
