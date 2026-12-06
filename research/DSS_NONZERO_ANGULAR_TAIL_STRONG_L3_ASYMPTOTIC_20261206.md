# Strong-L3 asymptotics from a nonzero inverse-radius DSS tail

**Date:** 2026-12-06
**Status:** rigorous conditional profile lemma; not a profile-existence result and not a blow-up theorem.

## 1. Tail hypothesis

Let \(W:\mathbb R^3\to\mathbb R^3\) be measurable and locally in \(L^3\). Write \(y=r\omega\), \(r>R_0\), \(\omega\in S^2\), and suppose
\[
W(r\omega)=r^{-1}a(\omega)+R(r,\omega),
\qquad a\in L^3(S^2;\mathbb R^3).
\]
Define \(E(r,\omega)=rR(r,\omega)\). Assume
\[
\|E(r,\cdot)\|_{L^3(S^2)}\longrightarrow0
\quad\text{as }r\to\infty.
\]
The convergence may be interpreted in the essential-supremum tail sense.

## 2. Logarithmic change of variables

Polar coordinates give
\[
\begin{aligned}
\|W\|_{L^3(\{R_0<|y|<R\})}^3
&=\int_{R_0}^R\int_{S^2}|r^{-1}(a(\omega)+E(r,\omega))|^3r^2\,d\omega\,dr\\
&=\int_{\log R_0}^{\log R}
 \|a+E(e^\sigma,\cdot)\|_{L^3(S^2)}^3\,d\sigma.
\end{aligned}
\]
The inverse-radius tail is exactly borderline: radial volume cancels the cubic decay, leaving logarithmic measure \(dr/r=d\sigma\).

Continuity of the \(L^3\) norm and \(E(r)\to0\) imply
\[
\|a+E(r)\|_{L^3(S^2)}^3\longrightarrow\|a\|_{L^3(S^2)}^3.
\]
Cesàro averaging therefore yields
\[
\boxed{
\lim_{R\to\infty}
\frac{\|W\|_{L^3(\{R_0<|y|<R\})}^3}{\log(R/R_0)}
=\|a\|_{L^3(S^2)}^3.
}
\]
If \(a\ne0\), then \(W\notin L^3(\mathbb R^3)\), and
\[
\|W\|_{L^3(B_R)}=
\|a\|_{L^3(S^2)}(\log R)^{1/3}(1+o(1)).
\]

## 3. Explicit finite-radius lower bound

For every \(\varepsilon\in(0,\|a\|_3)\), choose \(R_\varepsilon\) such that
\[
\operatorname*{ess\,sup}_{r\ge R_\varepsilon}
\|E(r,\cdot)\|_{L^3(S^2)}\le\varepsilon.
\]
Use product measure \(d\sigma\,d\omega\) on
\([\log R_\varepsilon,\log R]\times S^2\). Minkowski gives
\[
\begin{aligned}
\|W\|_{L^3(R_\varepsilon<|y|<R)}
&=\|a+E(e^\sigma,\omega)\|_{L^3(d\sigma d\omega)}\\
&\ge (\log(R/R_\varepsilon))^{1/3}
  \big(\|a\|_{L^3(S^2)}-\varepsilon\big).
\end{aligned}
\]
This is a usable certificate target: enclose a positive lower bound for \(\|a\|_3\) and an upper bound for the angular remainder beyond a certified radius.

A cone lower bound \(|W(r\omega)|\ge c/r\) on a positive-solid-angle cone is a simpler sufficient condition, but does not identify the sharp leading logarithmic coefficient.

## 4. DSS phase-uniform version

For a log-periodic or discretely self-similar profile \(W(s,r,\omega)\), suppose on a phase interval \(I\) of positive length,
\[
W(s,r\omega)=r^{-1}a(s,\omega)+R(s,r,\omega),
\]
with
\[
\inf_{s\in I}\|a(s,\cdot)\|_{L^3(S^2)}\ge a_*>0,
\qquad
\operatorname*{ess\,sup}_{s\in I,\ r\ge R_*}
\|rR(s,r,\cdot)\|_{L^3(S^2)}\le\varepsilon<a_*.
\]
Then for every \(s\in I\) and \(R>R_*\),
\[
\|W(s)\|_{L^3(R_*<|y|<R)}
\ge(a_*-\varepsilon)(\log(R/R_*))^{1/3}.
\]
This supplies phase persistence for endpoint-transfer arguments; nonzero leading coefficient at one isolated phase is insufficient.

Under the separate physical/profile transfer and continuity hypotheses in LOCAL_L3_ENDPOINT_DIVERGENCE_FROM_DSS_TAIL.md, the lower bound transfers to positive-measure physical-time bands and forces
\(\operatorname*{ess\,sup}_{t<T}\|u(t)\|_3=\infty\). Those transfer hypotheses must be checked independently.

## 5. Relation to endpoint regularity

The Escauriaza–Seregin–Šverák criterion excludes a finite-time singularity with bounded \(L^\infty_tL^3_x\) norm in its applicable solution class. This lemma shows that a DSS profile with a nonzero \(r^{-1}\) leading coefficient is not globally in strong \(L^3\). It does not construct a Navier–Stokes solution or establish blow-up.

Do not infer non-\(L^3\) from the upper decay estimate \(|W(y)|\le C/(1+|y|)\). The lower leading coefficient and small angular remainder are essential.

## 6. Proof and verification boundary

The proof uses polar coordinates, continuity of the \(L^3(S^2)\) norm, Cesàro averaging, and Minkowski's inequality. The companion rational regression script tests the finite-dimensional reverse-triangle inequality used in the explicit lower bound. It is a regression aid, not a proof of continuum hypotheses.

**Next falsifiable task:** determine whether the exact Alpöge–Buckmaster certificate or Appendix B conditions imply a nonzero angular \(r^{-1}\) coefficient with a uniform-in-phase \(L^3(S^2)\) remainder bound. If not, identify the additional certificate fields required.
