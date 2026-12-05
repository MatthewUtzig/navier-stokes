# Near-critical asymptotics of the minimum gradient-cap obstruction

**Date:** 2026-12-05
**Status:** asymptotic consequence of the exact normalized envelope; necessary condition only.

Let \(\rho\in(0,1/3)\) be the normalized required moment ratio and let
\(Q_{\min}(c,\rho)\) solve \(\alpha(c,Q_{\min})=\rho\). From the exact
large-\(Q\) expansion,
\[
\alpha(c,Q)=\frac13\left(1-\frac{2\sqrt3\,c}{\sqrt Q}
+O(c^2/Q)\right),
\]
we obtain, as \(\varepsilon=1/3-\rho\downarrow0\),
\[
\varepsilon=\frac{2\sqrt3\,c}{3\sqrt{Q_{\min}}}
+O(c^2/Q_{\min}),
\]
and therefore
\[
\boxed{\displaystyle
Q_{\min}(c,\rho)\sim
\frac{4c^2}{3(1/3-\rho)^2}.}
\]
Equivalently,
\[
\lim_{\rho\uparrow1/3}
\frac{Q_{\min}(c,\rho)(1/3-\rho)^2}{c^2}
=\frac43.
\]

This shows a severe conditioning effect: when the required ratio \(\rho\)
approaches the limiting coefficient \(1/3\), the necessary peak-gradient
cap grows quadratically in \((1/3-\rho)^{-1}\). A numerical certificate
whose required \(\rho\) is close to \(1/3\) must therefore resolve a very
large global gradient cap; a modest cap would be incompatible with the
moment inequality.

For \(c=1/4\), representative inversion values are:
| \(\rho\) | \(Q_{\min}\) | \(\sqrt{Q_{\min}}\) |
|---:|---:|---:|
| 0.001 | 0.125975 | 0.354929 |
| 0.01 | 0.190544 | 0.436513 |
| 0.05 | 0.401668 | 0.633772 |
| 0.10 | 0.794186 | 0.891171 |
| 0.20 | 3.46613 | 1.86176 |
| 0.30 | 70.2722 | 8.38285 |
| 0.32 | 456.992 | 21.3774 |

These are dimensionless examples of the scalar inequality, not measured
Navier–Stokes profile data. The lower moment is established at the fixed
threshold \(c=1/4\); no other threshold is substituted.

The regression research/check_gradient_cap_inversion_asymptotic.py now uses exact-rational root brackets from research/check_rational_interval_gradient_cap_root.py. For four rational values of epsilon approaching zero, it certifies that the scaled Q_min intervals increase, remain below 4/3, and that the final lower endpoint is within 1e-4 of the asymptotic coefficient. No binary floating-point values enter these assertions.


## Sharp first-order envelope and a finite-parameter lower bound

Write
\[
x=\frac{c}{\sqrt Q},\qquad d=\frac{D}{\sqrt Q}=\sqrt{48+9x^2}.
\]
Then
\[
\alpha(x)=2\,\frac{(d+3x)(2-3x^2)^3}{(d+9x)^3},
\qquad 0<x<\sqrt{2/3}.
\]
For fixed \(x>0\),
\[
\frac{d}{dd}\frac{d+3x}{(d+9x)^3}
=-\frac{2d}{(d+9x)^4}<0.
\]
Since \(d\ge4\sqrt3\) and \((2-3x^2)^3\le8\),
\[
\alpha(x)\le
G(x):=16\,\frac{4\sqrt3+3x}{(4\sqrt3+9x)^3}.
\]
Moreover \(G'(x)<0\), \(G(0)=1/3\), and \(G(x)\to0\). For every
\(0<\rho<1/3\), let \(x_G(\rho)\) be the unique positive root of
\(G(x_G)=\rho\). At the true root \(\alpha(x)=\rho\), the envelope gives
\(\rho\le G(x)\); monotonicity therefore implies \(x\le x_G\), hence
\[
\boxed{\quad Q_{\min}(c,\rho)\ge
\frac{c^2}{x_G(\rho)^2}.\quad}
\]
This is a finite-parameter lower bound, not merely a formal asymptotic.

The envelope is sharp to first order:
\[
G(x)=\frac13-\frac{2}{\sqrt3}x+O(x^2).
\]
With \(\delta=1/3-\rho\), this gives
\(x_G(\rho)\sim(\sqrt3/2)\delta\), and consequently
\[
\frac{c^2}{x_G(\rho)^2}\sim
\frac{4c^2}{3(1/3-\rho)^2}.
\]
Thus the envelope lower bound has the same leading asymptotic coefficient
as the exact gradient-cap root.

A simpler closed-form corollary follows from
\(G(x)\le16/(4\sqrt3+9x)^2\):
\[
\boxed{\quad
Q_{\min}(c,\rho)\ge
\frac{81c^2\rho}{16(1-\sqrt{3\rho})^2}.
\quad}
\]
This elementary bound is weaker in its leading constant, but avoids solving
the envelope cubic.

The companion exact-rational regression brackets \(x_G\) by enclosing
\(\sqrt3\) with dyadic rationals. It compares \(c^2/x_{G,\mathrm{hi}}^2\)
against the independently bracketed exact \(Q_{\min}\) for four values of
\(\rho\) approaching \(1/3\). The ratio lower bound increases and exceeds
\(0.999\) at the final sample. No binary floating-point arithmetic is used.
Run research/check_gradient_cap_envelope_lower_bound.py.
