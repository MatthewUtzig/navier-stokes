# Positive-measure phase consequence of the DSS trace law

**Date:** 2026-12-06
**Status:** conditional quantitative refinement; not a profile construction or blow-up theorem.

## 1. Hypotheses

Let \(W(s,y)\) be measurable and periodic in similarity time with period \(P>0\), up to a fixed orthogonal spatial action. Assume the quantitative spherical-trace estimate
\[
\int_0^P\int_{\partial B_r}|W(s,y)|^2\,dS\,ds\ge L/2
\qquad(r\ge R_*),
\]
where \(L>0\). Assume also the pointwise critical upper tail
\[
|W(s,y)|\le C_W |y|^{-1}\qquad(|y|\ge R_*)
\]
for almost every \(s,y\). Orthogonal return preserves the centered-annulus \(L^3\) norm.

Spherewise Hölder and radial integration give, for every \(R>R_*\),
\[
\int_0^P\int_{R_*<|y|<R}|W(s,y)|^3\,dy\,ds
\ge K\log(R/R_*),
\quad K=\frac{(L/2)^{3/2}}{2\sqrt{\pi P}}.
\]
For almost every phase, the upper tail gives
\[
F_R(s):=\int_{R_*<|y|<R}|W(s,y)|^3dy
\le H\log(R/R_*),\quad H=4\pi C_W^3.
\]

## 2. Uniform positive-measure phase set

Fix \(R>R_*\) and write \(q=\log(R/R_*)>0\). Let
\[
E_R=\{s\in[0,P):F_R(s)\ge (K/(2P))q\}.
\]
Since \(0\le F_R\le Hq\),
\[
Kq\le\int_0^P F_R(s)ds
\le (K/(2P))q\,P+Hq\,|E_R|.
\]
Consequently
\[
\boxed{|E_R|\ge K/(2H)>0.}
\]
The lower bound is independent of \(R\). It is compatible with the necessary consistency inequality \(K\le PH\), which follows by comparing the integrated lower and upper bounds.

This is stronger than selecting one high-norm phase for each radius: a fixed positive fraction of each similarity period has annular \(L^3\) mass at least \((K/(2P))\log(R/R_*)\). No phase continuity is required; measurability suffices.

## 3. Consequence under vanishing profile tracking error

Suppose a physical similarity field \(U\) satisfies
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\to0
\quad(s\to\infty).
\]
For fixed \(R\), Hölder gives
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le |B_R|^{1/6}\|U(s)-W(s)\|_6\to0.
\]
Choose \(R\) so large that \(((K/(2P))\log(R/R_*))^{1/3}>2M\). After a sufficiently late similarity time, the tracking error is less than \(M\) on \(B_R\). On every later period translate of \(E_R\), the physical similarity field therefore has local \(L^3\) norm greater than \(M\) (with a harmless choice of strict threshold margin).

Under \(u(t,x)=(T-t)^{-1/2}U(-\log(T-t),x/\sqrt{T-t})\), the critical \(L^3\) norm is invariant under this scaling. The phase set in the \(n\)-th similarity period maps to a physical-time set of measure at least
\[
|E_R|e^{-(n+1)P}>0.
\]
Thus the physical \(L^3\) norm exceeds any prescribed \(M\) on positive-measure sets arbitrarily close to \(T\), and in particular
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_3=\infty.
\]

This gives a quantitative positive-measure strengthening of the existing fixed-radius/late-period transfer argument. It still depends on the actual profile trace and upper-tail hypotheses and on the unproved vanishing \(L^6\) tracking assumption.

## 4. Proof boundary

This result does not prove that a nonzero periodic profile exists, that its hypotheses follow from the Alpöge–Buckmaster certificate, or that a smooth finite-energy solution tracks it. The positive-measure estimate is a consequence of the already-conditional trace law plus a pointwise \(C_W/r\) upper tail. It is not a new blow-up theorem and does not verify the external certificate.

## 5. Reproducibility

Run `python3 research/check_dss_trace_positive_measure_phase_set_20261206.py`. The companion exact-rational checker tests the level-set inequality, the consistency gate, and the similarity-time to physical-time measure factor. It does not certify the analytic hypotheses.
