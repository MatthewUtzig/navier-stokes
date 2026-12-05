# Transfer the DSS gradient blow-up rate through exponential stability

**Date:** 2026-12-05  
**Status:** conditional stability corollary. It combines the profile's explicit two-sided gradient rate with an assumed profile-to-solution stability estimate. It does not independently establish that stability theorem or profile existence.

## 1. Assumptions

Let W(s,y) be a nontrivial relative-periodic profile with period P and suppose the explicit profile bounds give
\[
c_-\le\|\nabla W(s)\|_2\le c_+
\]
for every s, with c_->0. The previous exact profile calculation supplies
\[
c_-=\sqrt{\frac{3a^3}{256L(1+2LP)}},
\qquad
c_+=L\sqrt{\frac{88}{21}},
\]
or certified rational/dyadic enclosures \(0<c_-^{\rm lo}\le c_-\) and \(c_+\le c_+^{\rm hi}\).

Let U be the similarity rescaling of an actual unforced solution u near W, and assume the stability estimate
\[
\|\nabla_y(U(s)-W(s))\|_2
\le C_g e^{-\kappa s},\qquad s\ge s_0,
\]
with C_g≥0, κ>0. This is the similarity-variable form of a physical estimate
\[
\|\nabla_x(u-u^*)\|_2\le C_g(T-t)^{\kappa-1/4}.
\]
The estimate is an independent hypothesis here; it must be proved from the actual finite-codimensional stability construction.

## 2. An explicit time after which the perturbation is harmless

For x≥0, \(e^{-x}\le(1+x)^{-1}\). Hence
\[
C_g e^{-\kappa s}\le\frac{C_g}{1+\kappa s}.
\]
Choose
\[
\boxed{
s_1=\max\left\{
s_0,\ 0,\
\frac{2C_g/c_-^{\rm lo}-1}{\kappa}
\right\}.
}
\]
For every s≥s1,
\[
\|\nabla_y(U-W)\|_2\le c_-^{\rm lo}/2.
\]
The triangle inequality therefore gives
\[
\frac{c_-^{\rm lo}}2
\le\|\nabla_yU(s)\|_2
\le c_+^{\rm hi}+C_g.
\]

## 3. Physical blow-up rate

With \(\tau=T-t=e^{-s}\), the similarity change of variables gives
\[
\|\nabla_xu(t)\|_2=\tau^{-1/4}\|\nabla_yU(s)\|_2.
\]
Consequently, for all s≥s1, equivalently for \(T-e^{-s_1}\le t<T\),
\[
\boxed{
\frac{c_-^{\rm lo}}2(T-t)^{-1/4}
\le\|\nabla_xu(t)\|_2
\le(c_+^{\rm hi}+C_g)(T-t)^{-1/4}.
}
\]
Thus the actual solution inherits the profile's two-sided gradient blow-up rate once the exponentially decaying perturbation is smaller than half the certified profile lower bound.

## 4. What this closes and what it does not

This removes a qualitative “sufficiently close near blow-up” phrase: the onset similarity time s1 is explicit in terms of certified profile constants and the stability constants. It is a useful bridge from the DSS profile theorem to the physical blow-up norm.

It does not prove the profile exists, verify the numerical certificate, construct the finite-codimensional correction, or establish the stability estimate. If the actual theorem supplies only a homogeneous-H1 estimate with a different norm convention, the Sobolev conversion and constants must be reconciled before using C_g.

**Classification:** conditional quantitative perturbation corollary; no independent blow-up theorem.
