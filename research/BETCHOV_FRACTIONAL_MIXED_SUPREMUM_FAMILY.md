# Fractional Betchov mixed-supremum interpolation family

**Date:** 2026-12-05
**Status:** independently derived scalar consequence; local research note, not yet board-claimed or merged.
**Parent:** BETCHOV_FRACTIONAL_TIME_SUPREMUM_CLOSURE.md
**Scope:** smooth decaying similarity-periodic profiles satisfying the same period-averaged enstrophy identity as the parent note.

## Result

Let
\[
A=\overline{Y^2}>0,\qquad B=\overline{X^2}>0,\qquad r=A/B,
\]
and let \(X_* = \operatorname{ess\,sup}_s X(s)\), \(Y_* = \operatorname{ess\,sup}_s Y(s)\). The fractional Betchov estimate and averaged enstrophy identity imply, for every \(a\in[0,1]\),
\[
\boxed{
X_*^aY_*^{1-a}
\ge
\frac{3\sqrt6\pi}{3-2a}
\left(\frac{4\nu(3-2a)}{1+2a}\right)^{(1+2a)/4}.
}
\tag{1}
\]
This is a continuum of mixed peak-norm lower bounds. The endpoint \(a=1\) is the \(X_*\) floor; \(a=0\) is the \(Y_*\) floor. The result is a scalar interpolation consequence of the parent estimates, not a new PDE identity.

## Derivation

For \(a\in[0,1]\), pointwise
\[
X^{3/2}Y^{3/2}
\le X_*^aY_*^{1-a}X^{3/2-a}Y^{1/2+a}.
\]
Cauchy–Schwarz/Hölder over one normalized similarity period gives
\[
\overline{X^{3/2-a}Y^{1/2+a}}
\le B^{(3/2-a)/2}A^{(1/2+a)/2}.
\]
Therefore
\[
\overline{X^{3/2}Y^{3/2}}
\le X_*^aY_*^{1-a}B^{(3/2-a)/2}A^{(1/2+a)/2}.
\]
Using
\[
\nu A+\tfrac14B
\le C_f\overline{X^{3/2}Y^{3/2}},
\qquad C_f=(3\sqrt6\pi)^{-1},
\]
and \(r=A/B\), we obtain
\[
X_*^aY_*^{1-a}
\ge C_f^{-1}(\nu r+\tfrac14)
r^{-(1+2a)/4}.
\]
Set \(c=(1+2a)/4\in[1/4,3/4]\). The scalar function
\[
F(r)=(\nu r+\tfrac14)r^{-c}
\]
has derivative
\[
F'(r)=r^{-c-1}\bigl(\nu(1-c)r-c/4\bigr).
\]
It decreases before and increases after the unique minimizer
\[
r_* = \frac{c}{4\nu(1-c)}
=\frac{1+2a}{4\nu(3-2a)}.
\]
At this point \(\nu r_*+1/4=1/(3-2a)\), giving (1).

## Endpoint and consistency checks

- \(a=1\): \(X_*\ge 12\pi\nu^{3/4}/3^{1/4}\).
- \(a=0\): \(Y_*\ge 6\pi\nu^{1/4}/3^{1/4}\).
- Multiplying the endpoint bounds obtained from the parent note yields the existing joint bound \(X_*Y_*\ge54\pi^2\nu\). No stronger product bound is claimed here.
- The parameter \(a\) is a tradeoff between two peak norms; it does not create an additional independent estimate beyond the averaged identity and fractional Betchov bound.

## Limitations

This estimate does not prove existence of a profile, rule one out without certified upper bounds, construct smooth finite-energy initial data, or establish finite-time blow-up. It inherits all whole-space decay, smoothness, pressure-flux, and similarity-periodicity hypotheses of its parent. The period average must be normalized consistently.

## Verification

The companion script checks the derivative, unique minimizer, endpoint reductions, and random rational parameter substitutions symbolically/numerically. It does not verify the analytic parent estimates.
