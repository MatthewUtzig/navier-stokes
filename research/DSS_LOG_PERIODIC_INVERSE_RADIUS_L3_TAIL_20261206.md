# Log-periodic inverse-radius tails and the strong-L3 obstruction

**Date:** 2026-12-06  
**Status:** conditional analytic lemma; no certificate or profile existence is asserted.

## 1. Why stationary angular tails are unnecessarily restrictive

A stationary leading tail has the form
\[
W(r\omega)=r^{-1}a(\omega)+o_{L^3(S^2)}(r^{-1}).
\]
The radial phase in Appendix B, around equation (B.9) on page 52, is stated to differ from \(\log r\) by a constant for large radius. If the angular/harmonic coefficient depends periodically on that phase, the natural leading term is instead
\[
W(r\omega)=r^{-1}A(\log r,\omega)+R(r,\omega),
\]
where \(A(\sigma+P,\omega)=A(\sigma,\omega)\) for some \(P>0\).
This is a possible asymptotic structure to test against the actual
certificate; it is not claimed here that the constructed profile has it.

Set \(E(r,\omega)=rR(r,\omega)\). Assume
\[
A\in L^\infty_{\rm per}(\mathbb R;L^3(S^2;\mathbb R^3)),
\qquad
\operatorname*{ess\,sup}_{r\geq R_*}
\|E(r,\cdot)\|_{L^3(S^2)}\longrightarrow0
\quad(R_*\to\infty).
\]
Define the logarithmic-phase mean
\[
M_A=\frac1P\int_0^P\|A(\sigma,\cdot)\|_{L^3(S^2)}^3\,d\sigma.
\]

## 2. Log-periodic tail theorem

**Theorem.** Under the hypotheses above, for every fixed \(R_0>0\)
large enough that the expansion holds,
\[
\boxed{
\lim_{R\to\infty}
\frac{\|W\|_{L^3(\{R_0<|y|<R\})}^3}{\log(R/R_0)}
=M_A.
}
\]
Consequently, if \(M_A>0\), then \(W\notin L^3(\mathbb R^3)\) and
\[
\|W\|_{L^3(B_R)}
=M_A^{1/3}(\log R)^{1/3}(1+o(1)).
\]

**Proof.** Put \(\sigma=\log r\). Polar coordinates give
\[
\|W\|_{L^3(R_0<|y|<R)}^3
=\int_{\log R_0}^{\log R}
\|A(\sigma,\cdot)+E(e^\sigma,\cdot)\|_{L^3(S^2)}^3\,d\sigma.
\]
Write \(L=\log(R/R_0)\). Periodicity implies
\[
\frac1L\int_{\log R_0}^{\log R}
\|A(\sigma,\cdot)\|_3^3\,d\sigma\longrightarrow M_A.
\]
For any \(\epsilon>0\), choose \(S_\epsilon\) so that
\(\|E(e^\sigma,\cdot)\|_3\leq\epsilon\) for almost every
\(\sigma\geq S_\epsilon\). The initial interval before \(S_\epsilon\)
has fixed finite length and is negligible after division by \(L\).
On the remaining interval, Minkowski's inequality in
\(L^3(d\sigma\,d\omega)\) gives
\[
\left|
\left(\frac1L\int\|A+E\|_3^3d\sigma\right)^{1/3}
-
\left(\frac1L\int\|A\|_3^3d\sigma\right)^{1/3}
\right|
\leq \epsilon+o(1).
\]
Let \(R\to\infty\), then \(\epsilon\downarrow0\). This proves the
limit. If \(M_A>0\), the annular \(L^3\) norm diverges logarithmically,
so the global profile is not in strong \(L^3\). \(\square\)

The stationary-tail result is the special case \(A(\sigma,\omega)=a(\omega)\),
for which \(M_A=\|a\|_{L^3(S^2)}^3\).

## 3. A finite-radius lower bound

Let \(S\) be large enough that
\(\operatorname*{ess\,sup}_{r\ge e^S}\|E(r)\|_3\le\epsilon\).
For \(b>S\), Minkowski gives
\[
\|W\|_{L^3(e^S<|y|<e^b)}
\ge
\left(\int_S^b\|A(\sigma)\|_3^3d\sigma\right)^{1/3}
-\epsilon(b-S)^{1/3}.
\]
Since \(A\) is periodic and bounded in \(L^3(S^2)\),
\[
\int_S^b\|A(\sigma)\|_3^3d\sigma
=M_A(b-S)+O(P\|A\|_{L^\infty_\sigma L^3_\omega}^3).
\]
Thus every \(\epsilon<M_A^{1/3}\) yields, for sufficiently large \(b-S\),
\[
\|W\|_{L^3(e^S<|y|<e^b)}
\ge
\big(M_A^{1/3}-\epsilon-o(1)\big)(b-S)^{1/3}.
\]
This is directly certificate-oriented: one need only certify a positive
lower bound for the mean angular cubic mass \(M_A\), a period \(P\), and
an angular remainder bound beyond a radius.

## 4. DSS phase dependence

If the coefficient also depends on similarity time \(s\), write
\(A=A(s,\sigma,\omega)\), periodic in \(\sigma\) with period \(P\).
For endpoint transfer on a positive-measure phase interval \(I\), a
sufficient uniform hypothesis is
\[
\inf_{s\in I}\frac1P\int_0^P
\|A(s,\sigma,\cdot)\|_3^3\,d\sigma\ge M_*>0,
\]
together with
\[
\operatorname*{ess\,sup}_{s\in I,\ r\ge R_*}
\|rR(s,r,\cdot)\|_3\le\epsilon<M_*^{1/3}.
\]
The same argument gives a uniform logarithmic lower bound for every
\(s\in I\). This can feed the existing positive-measure physical-time
transfer lemma, provided its separate field-reading, continuity, and
error-decay hypotheses are verified.

A nonzero coefficient at a single isolated pair \((s,\sigma)\) is not
enough. The positive mean \(M_*\) and phase-uniform remainder control
are essential.

## 5. What this does and does not establish

- It proves that a nonzero log-periodic inverse-radius leading tail
  excludes global strong \(L^3\) membership of the profile.
- It does not infer a lower tail from an upper decay estimate
  \(W=O(r^{-1})\).
- It does not prove that the Alpöge--Buckmaster certificate has
  \(M_A>0\), nor that its remainder obeys the required uniform bound.
- It does not by itself establish physical \(L^\infty_tL^3_x\)
  divergence; the separate profile-to-physical transfer lemma still
  requires its hypotheses.
- It is not a blow-up proof and does not verify the missing numerical
  certificate.

**Next falsifiable check:** extract the large-radius coefficient of each
Appendix B basis field as a function of the radial phase, then determine
whether the certified parameter vector forces \(M_A>0\). If the released
certificate lacks enough data to enclose this mean, specify the missing
angular-phase coefficients and remainder bounds.
