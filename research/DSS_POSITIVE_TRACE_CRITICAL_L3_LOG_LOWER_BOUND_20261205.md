# Positive DSS spherical trace forces logarithmic spacetime L3 tail growth

**Date:** 2026-12-05  
**Status:** conditional quantitative consequence of the smooth-profile spherical trace law.  
**Inputs:** the trace law \(S(r)=L+O(r^{-2})\) with \(L>0\), on a finite similarity period \([0,P]\).

## 1. Setup

Let
\[
S(r)=\int_0^P\int_{\mathbb S^2}|rW(s,r\theta)|^2\,d\theta\,ds
=L+O(r^{-2}),\qquad L>0.
\]
Choose \(R_*\ge1\) so that \(S(r)\ge L/2\) for every \(r\ge R_*\). The phase-sphere cylinder has measure
\[
M=|[0,P]\times\mathbb S^2|=4\pi P.
\]

For each such radius, Hölder's inequality gives
\[
\left(\int_0^P\int_{\mathbb S^2}|W(s,r\theta)|^2\,d\theta\,ds\right)^{3/2}
\le M^{1/2}
\int_0^P\int_{\mathbb S^2}|W(s,r\theta)|^3\,d\theta\,ds.
\]
Since the squared integral on the left is \(S(r)/r^2\), it follows that
\[
\int_0^P\int_{\mathbb S^2}|W(s,r\theta)|^3\,d\theta\,ds
\ge {S(r)^{3/2}\over M^{1/2}r^3}
\ge { (L/2)^{3/2}\over (4\pi P)^{1/2}}r^{-3}.
\]

## 2. Logarithmic lower bound

Integrating in polar coordinates over an annulus yields
\[
\begin{aligned}
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
&=\int_{R_*}^R r^2\!
\int_0^P\int_{\mathbb S^2}|W(s,r\theta)|^3\,d\theta\,ds\,dr\\
&\ge { (L/2)^{3/2}\over (4\pi P)^{1/2}}
\int_{R_*}^R {dr\over r}.
\end{aligned}
\]
Therefore
\[
\boxed{
\int_0^P\int_{R_*<|y|<R}|W|^3\,dy\,ds
\ge { (L/2)^{3/2}\over (4\pi P)^{1/2}}
\log\!\left({R\over R_*}\right).
}
\]
In particular, the period-spacetime tail is not in \(L^3([0,P]\times\mathbb R^3)\). Equivalently,
\[
\int_0^P\|W(s)\|_{L^3(\mathbb R^3)}^3\,ds=+\infty,
\]
where the norms and integral are understood in the extended nonnegative sense. Hence the essential supremum of the phasewise \(L^3\) norm on the period is infinite.

## 3. Interpretation and limitations

This is a quantitative endpoint obstruction: a strictly positive spherical \(L^2\) trace forces at least logarithmic divergence of the phase-averaged critical \(L^3\) mass. It sharpens the qualitative statement that the profile cannot have a uniformly bounded phasewise \(L^3\) norm.

The result is conditional on the smooth-profile trace law and \(L>0\). It does not construct a profile, verify the numerical certificate, or establish an unforced blowup theorem. The divergence is a similarity-period spacetime statement; it does not assert that every individual phase has infinite \(L^3\) norm.

## 4. Exact arithmetic regression

The companion script checks the algebraic radial exponent \(r^2r^{-3}=r^{-1}\), the Hölder power \(3/2\), and the positive coefficient structure using rational arithmetic. It does not check the PDE trace law or the analytic Hölder inequality.
