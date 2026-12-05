# Period-averaged \(L^p\) tail transition for backward-DSS profiles

**Date:** 2026-12-05
**Status:** conditional profile theorem assuming an independently established positive every-sphere trace L>0; not a blow-up theorem.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth backward discretely self-similar profile, periodic in \(s\) with period \(P>0\) up to an orthogonal isometry. Assume the strong-profile bounds
\[
|W(s,y)|\le \frac{C_W}{1+|y|},\qquad
|\nabla W(s,y)|\le \frac{C_\nabla}{(1+|y|)^2},
\]
and the quantitative spherical trace estimate
\[
S(R):=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds
\ge \frac L2,\qquad R\ge R_*,
\]
with \(L>0\). This follows from \(|S(R)-L|\le C_{\rm tr}/R^2\) once
\[
R_*\ge\max\left(1,\sqrt{\frac{2C_{\rm tr}}L}\right).
\]

Set \(m=4\pi P\) and
\[
M_p(R)=\int_0^P\int_{\mathbb S^2}|W(s,R\theta)|^p\,d\theta\,ds.
\]
Since \(S(R)=R^2M_2(R)\),
\[
M_2(R)\ge \frac{L}{2R^2},\qquad R\ge R_*.
\]

## 2. The \(L^p\) lower-bound family

For every \(2\le p\le3\), finite-measure Hölder on
\([0,P]\times\mathbb S^2\), whose measure is \(m\), gives
\[
\int |W|^p\ge
m^{1-p/2}\left(\int |W|^2\right)^{p/2}.
\]
Consequently,
\[
\boxed{
M_p(R)\ge c_p R^{-p},\qquad
c_p=(4\pi P)^{1-p/2}\left(\frac L2\right)^{p/2}.
}
\]
Integrating in spherical coordinates yields
\[
\boxed{
\int_0^P\int_{R_*<|y|<R}|W|^p\,dy\,ds
\ge
\begin{cases}
\displaystyle
\frac{c_p}{3-p}\left(R^{3-p}-R_*^{3-p}\right),
&2\le p<3,\\[1.2ex]
\displaystyle
c_3\log\frac R{R_*},
&p=3,
\end{cases}
}
\]
where
\[
c_3=\frac{L^{3/2}}{4\sqrt{2\pi P}},
\qquad c_3^2=\frac{L^3}{32\pi P}.
\]
The (p\uparrow3) limit of the (p<3) expression is exactly (c_3\log(R/R_*)), so the logarithmic endpoint is the continuous limit of the polynomial tail family.

The cases have a clear hierarchy:

- \(p=2\): at least linear tail growth, with \(c_2=L/2\).
- \(2<p<3\): polynomial tail divergence of order \(R^{3-p}\).
- \(p=3\): logarithmic divergence, exactly at the scale-critical exponent.

Thus
\[
\int_0^P\|W(s)\|_{L^p(\mathbb R^3)}^p\,ds=\infty
\quad\text{for every }2\le p\le3.
\]
In particular, no uniform-in-phase \(L^p\) bound is possible in this range.

## 3. The upper side: \(p>3\)

The Type-I profile bound gives, for \(R_*\ge1\) and \(p>3\),
\[
\begin{aligned}
\int_0^P\int_{|y|>R_*}|W|^p\,dy\,ds
&\le 4\pi P C_W^p
\int_{R_*}^{\infty}\frac{r^2}{(1+r)^p}\,dr\\
&\le \frac{4\pi P C_W^p}{p-3}R_*^{3-p}<\infty.
\end{aligned}
\]
Smoothness controls the interior region. Hence the profile is uniformly \(L^p\) for \(p>3\).

Within the stated profile class, \(p=3\) is therefore the exact tail-integrability threshold:
\[
\boxed{
\text{period-averaged profile tail diverges for }2\le p\le3,
\quad
\text{and is integrable for }p>3.
}
\]

## 4. Physical scaling and interpretation

For the backward similarity representation
\[
u(t,x)=(T-t)^{-1/2}
W\!\left(s(t),\frac{x-x_0}{\sqrt{T-t}}\right),
\]
the scaling relation is
\[
\|u(t)\|_{L^p_x}^p
=(T-t)^{(3-p)/2}\|W(s(t))\|_{L^p_y}^p.
\]
Only \(p=3\) is scale invariant. The period-averaged \(L^3\) divergence therefore directly identifies failure of a uniform critical \(L^\infty_tL^3_x\) bound for the exact DSS profile, consistent with the endpoint regularity criterion.

For \(p<3\), the prefactor tends to zero, so profile-tail divergence alone does not imply physical \(L^p\) blowup. For \(p>3\), the profile \(L^p\) norm is bounded, but the physical solution has the Prodi–Serrin time exponent \(q=2p/(p-3)\). In that case
\[
\|u(t)\|_p^q=(T-t)^{-1}\|W(s(t))\|_p^q.
\]
A nonzero periodic profile therefore gives a logarithmically divergent critical Serrin time integral. The profile sits at the regularity-criterion borderline; it does not satisfy the integrability hypothesis.

## 5. Scope

1. The theorem uses only the every-sphere \(L^2\) trace lower bound and finite-measure Hölder for its lower bounds.
2. The \(p>3\) upper bound additionally uses the pointwise Type-I decay \(|W|\le C_W/(1+|y|)\).
3. The result is for the similarity profile, averaged over one similarity period.
4. It does not establish existence of the profile, transfer the profile norms to the localized nonlinear solution, reproduce the unavailable numerical certificate, or prove finite-time blowup.

**Research value:** the \(p=3\) logarithmic estimate is not isolated. It is the endpoint of a full \(L^p\) tail phase transition forced by the positive spherical trace. This provides a family of independent, interval-checkable profile diagnostics.
