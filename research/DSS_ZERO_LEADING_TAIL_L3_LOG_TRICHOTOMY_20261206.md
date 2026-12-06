# Strong-L3 tail trichotomy when the inverse-radius coefficient vanishes

**Date:** 2026-12-06. **Status:** conditional profile-tail lemma; not a blow-up theorem.

Suppose for r>R0>1,
\[
W(r\omega)=r^{-1}a(\omega)+R(r,\omega),\qquad E(r,\omega)=rR(r,\omega),
\]
with angular L3 measurability. Polar coordinates give the exact identity
\[
\|W\|_{L^3(|y|>R_0)}^3
=\int_{R_0}^{\infty}\|a+E(r,\cdot)\|_{L^3(S^2)}^3\,\frac{dr}{r}.
\]

If a is nonzero and ||E(r)||_3 tends to zero, the integrand tends to ||a||_3^3>0, giving logarithmic divergence. This is the previous inverse-radius result.

If a=0, however,
\[
W\in L^3(|y|>R_0)\iff
\int_{R_0}^{\infty}\|E(r)\|_{L^3(S^2)}^3\,\frac{dr}{r}<\infty.
\]
Thus rR→0 alone is inconclusive.

**Sharp logarithmic threshold.** Suppose b∈L3(S2), b≠0, and
\[
E(r,\cdot)=(\log r)^{-\beta}b+o_{L^3(S^2)}((\log r)^{-\beta}),\quad \beta>0.
\]
Then ||E(r)||_3^3=||b||_3^3(log r)^(-3β)(1+o(1)). With x=log r, the radial integral is asymptotic to ||b||_3^3∫x^(-3β)dx. Therefore
\[
\boxed{W\in L^3(|y|>R_0)\iff \beta>1/3.}
\]
At β=1/3 the divergence is logarithmic in log R. For β<1/3 it grows like (log R)^(1-3β). For β>1/3 it converges.

A power remainder ||E(r)||_3≤Cr^-ε for any ε>0 is sufficient for L3-tail integrability. In contrast E=(log r)^(-1/4)b tends to zero but is not L3-integrable.

**Phase-uniform version.** If a(s)=0 and ||rW(s,r·)||_3≤C(log r)^(-β) uniformly on a phase interval, β>1/3 gives a uniform L3 tail bound. If on a positive-measure phase subset the reverse lower bound c(log r)^(-β) holds with 0<β≤1/3, the profile is not in L3 at those phases. A single isolated phase does not supply the positive-measure input needed for endpoint transfer.

**Research consequence.** The DSS endpoint obstruction has two distinct tail routes: a nonzero inverse-radius coefficient, or a slower zero-leading-coefficient logarithmic tail. An audit finding a=0 must continue by estimating the remainder rate; neither a=0 nor rR→0 settles strong-L3 membership. The Alpöge–Buckmaster certificate has not been shown to satisfy either tail condition. This is only a conditional profile-tail statement, not profile existence or blow-up.

Proof: polar coordinates, continuity of the angular L3 norm, and the integral test for x^(-3β).
