# Explicit two-sided physical gradient blow-up rate from a DSS profile witness

**Date:** 2026-12-05  
**Status:** conditional quantitative consequence of the profile enstrophy floor and exact similarity scaling. It does not establish profile existence, stability, or the unforced blow-up construction.

## 1. Profile assumptions

Let W(s,y) be a smooth divergence-free DSS profile on R³, relative-periodic with period P>0 up to a fixed orthogonal map. Suppose:
\[
|W(s_*,y_*)|\ge a>0,\qquad
|\nabla W(s,y)|\le L(1+|y|)^{-2}
\]
uniformly in s, with L>0. Assume the enstrophy identity and decay justify
\[
B'(s)\le2LB(s),\qquad B(s+P)=B(s),
\]
where \(B(s)=\|\Omega(s)\|_2^2\), Ω=curl W. Also assume the divergence-free homogeneous identity
\[
\|\nabla W(s)\|_2=\|\Omega(s)\|_2.
\]

## 2. Explicit profile gradient lower bound

The witness and gradient bound imply \(|W(s_*,y)|\ge a/2\) on the ball of radius \(a/(2L)\). Therefore
\[
\|W(s_*)\|_6^2\ge
\frac{a^3}{8L}\left(\frac{4\pi}{3}\right)^{1/3}.
\]
The conservative Sobolev inequality \(\|W\|_6\le4\|\nabla W\|_2\), together with the divergence-free curl identity, yields
\[
B(s_*)\ge\frac{3a^3}{256L}.
\]
Relative-periodic enstrophy and Gronwall over at most one period give
\[
\boxed{
\inf_s\|\nabla W(s)\|_2
=\inf_s\|\Omega(s)\|_2
\ge
c_-:=
\sqrt{\frac{3a^3}{256L(1+2LP)}}.
}
\]
This is a global lower bound; it is stronger than the local-ball gradient lower bound obtained after discarding the exterior vorticity tail.

## 3. Explicit profile gradient upper bound

The assumed derivative envelope gives
\[
\|\nabla W(s)\|_2^2
\le4\pi L^2\int_0^\infty\frac{r^2}{(1+r)^4}\,dr
=\frac{4\pi}{3}L^2
<\frac{88}{21}L^2.
\]
Thus
\[
\boxed{
\sup_s\|\nabla W(s)\|_2
\le c_+:=L\sqrt{\frac{88}{21}}.
}
\]

## 4. Transfer to physical variables

For T>t, set \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt\tau\), and
\[
u(t,x)=\tau^{-1/2}W(s,y).
\]
Then
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yW(s,y),\qquad dx=\tau^{3/2}dy,
\]
so exactly
\[
\|\nabla_xu(t)\|_2
=\tau^{-1/4}\|\nabla_yW(s)\|_2.
\]
Combining the two profile bounds gives
\[
\boxed{
c_-(T-t)^{-1/4}
\le\|\nabla u(t)\|_2
\le c_+(T-t)^{-1/4}.
}
\]
In particular, if such a profile generates an exact physical Navier–Stokes solution up to T, the gradient norm diverges at least at the stated rate as t approaches T.

## 5. What remains outside this calculation

This estimate is conditional. It does not prove:
- existence of a nontrivial DSS profile satisfying the envelopes;
- validity of the missing numerical certificate or the profile's derivative bounds;
- the full nonlinear stability/finite-codimensional correction argument;
- localization to smooth finite-energy initial data;
- existence of the exact physical solution u from such initial data.

The lower constant a and the upper constant L are mathematically positive/finite under the qualitative profile assumptions, but a numerical proof requires certified enclosures. The similarity identity alone does not establish the profile.

**Classification:** conditional two-sided blow-up-rate corollary; no independent blow-up theorem claimed.
