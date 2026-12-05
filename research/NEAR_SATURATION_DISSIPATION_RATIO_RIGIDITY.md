# Near-saturation rigidity for the peak dissipation/enstrophy ratio

**Date:** 2026-12-05  
**Status:** exact scalar consequence of the pointwise peak estimate; useful as a certificate consistency test.  
**Target:** the strong smooth periodic profile class described in
\texttt{POINTWISE\_ENSTROPHY\_AND\_SHARP\_PEAK\_THRESHOLD.md} and
\texttt{EXPLICIT\_SOBOLEV\_PEAK\_ENSTROPHY\_FLOOR.md}.

## 1. Peak inequality in dimensionless form

Let \(s_*\) be a maximum point of
\(G(s)=\|\nabla W(s)\|_2^2\) over one similarity period, and set
\[
X_* = \|\nabla W(s_*)\|_2,\qquad
Y_* = \|\Delta W(s_*)\|_2,\qquad
r=Y_*/X_*.
\]
The explicit Sobolev floor and the peak-time enstrophy identity give
\[
X_*\ge
2\sqrt3\,\pi\,\nu^{3/4}
\,\phi(x),\qquad
x=\frac{4\nu}{3}r^2,
\]
where
\[
\phi(x)=\frac{3x+1}{4x^{3/4}},\qquad x>0.
\]
The function \(\phi\) has its unique minimum \(1\) at \(x=1\). Thus the optimizer is
\[
r^2=\frac{Y_*^2}{X_*^2}
=\frac{D_*}{G_*}=\frac{3}{4\nu},
\]
where \(D_* = \|\Delta W(s_*)\|_2^2\) and
\(G_* = \|\nabla W(s_*)\|_2^2\).


## 2. Exact factorization and rigidity

Write \(t=x^{1/4}>0\). Then
\[
\phi(x)-1
=\frac{3t^4-4t^3+1}{4t^3}
=\frac{(t-1)^2(3t^2+2t+1)}{4t^3}.
\]
Since
\[
3t^2+2t+1-4t
=3\left(t-\frac13\right)^2+\frac23>0,
\]
we obtain the global lower bound
\[
\phi(x)-1\ge\frac{(t-1)^2}{t^2}
=\left(1-\frac1t\right)^2.
\]

Suppose a candidate profile has a certified peak upper bound within relative error
\(\varepsilon\in[0,1)\) of the universal floor:
\[
X_*\le(1+\varepsilon)\,2\sqrt3\,\pi\,\nu^{3/4}.
\]
Combining with \(X_*\ge2\sqrt3\pi\nu^{3/4}\phi(x)\) gives
\(\phi(x)\le1+\varepsilon\). Therefore
\[
\frac1{1+\sqrt\varepsilon}
\le t\le
\frac1{1-\sqrt\varepsilon}.
\]
Since \(x=t^4\), the dissipation/enstrophy ratio must obey
\[
\boxed{
\frac{3}{4\nu}(1+\sqrt\varepsilon)^{-4}
\le
\frac{D_*}{G_*}
\le
\frac{3}{4\nu}(1-\sqrt\varepsilon)^{-4}.
}
\]

For example, if the certified peak is within one percent of the floor
(\(\varepsilon=1/100\)), then
\[
\frac{3}{4\nu}\left(\frac{10}{11}\right)^4
\le \frac{D_*}{G_*}\le
\frac{3}{4\nu}\left(\frac{10}{9}\right)^4.
\]
This is a rigorous near-saturation test; it does not assume the profile actually saturates the inequality.

## 3. Research use and limitations

- A candidate profile close to the amplitude floor must also have its peak ratio \(D_*/G_*\) close to \(3/(4\nu)\). Checking only the amplitude is insufficient.
- The ratio must be evaluated at a time attaining the full-period maximum of \(G\), not at an arbitrary phase.
- For interval-certified data, enclose \(X_*\), \(D_*\), and \(G_*\) over the same peak-time interval and verify the boxed inequality with outward rounding.
- This is a consequence of the existing peak estimate, not an independent existence theorem. It does not prove profile existence, stability, or blow-up.
