# From a DSS profile witness to an explicit local gradient lower bound

**Date:** 2026-12-05  
**Status:** conditional composition of the explicit profile enstrophy floor and the existing vorticity-tail radius estimate. This is not a profile construction or a blow-up theorem.

## 1. Inputs

Assume a smooth divergence-free relative-periodic profile with period P and a justified enstrophy identity. Suppose:
\[
|W(s_*,y_*)|\ge a>0,\qquad
\|\nabla W(s)\|_\infty\le L,
\]
\[
\|W\|_6\le C_S\|\nabla W\|_2,\qquad
|\Omega(s,y)|\le C_\Omega |y|^{-2}\quad(|y|\ge R_0),
\]
where Ω=curl W, and all constants are uniform in similarity time. The enstrophy evolution satisfies \(B'\le2LB\), and relative periodicity gives \(B(s+P)=B(s)\).

## 2. Global enstrophy floor

The pointwise witness and gradient bound give
\[
\|W(s_*)\|_6^2\ge\frac{a^3}{8L}\left(\frac{4\pi}{3}\right)^{1/3}.
\]
Sobolev and \(\|\nabla W\|_2=\|\Omega\|_2\) yield
\[
B(s_*)\ge\frac{3a^3}{16LC_S^2}.
\]
Propagating to any phase by choosing a representative of s_* modulo P in [s,s+P], then using Gronwall and \(e^{-x}\ge(1+x)^{-1}\), gives
\[
\boxed{B_*:=\inf_s B(s)\ge
B_0:=\frac{3a^3}{16LC_S^2(1+2LP)}.}
\]

## 3. Explicit radius and local gradient bound

For R≥R0, the vorticity tail gives
\[
\int_{|y|>R}|\Omega(s,y)|^2dy
\le\frac{4\pi C_\Omega^2}{R}.
\]
Using π<22/7, it suffices to take
\[
R\ge\frac{176}{7}\frac{C_\Omega^2}{B_0}.
\]
Choose the integer radius
\[
\boxed{
R_{\rm int}=
\left\lceil\max\left\{R_0,
\frac{176C_\Omega^2}{7B_0}\right\}\right\rceil.
}
\]
Then the exterior enstrophy is at most B0/2, so
\[
\int_{B_{R_{\rm int}}}|\Omega(s,y)|^2dy\ge B_0/2.
\]
Since \(|\operatorname{curl}W|^2\le2|\nabla W|^2\),
\[
\boxed{
\|\nabla W(s)\|_{L^2(B_{R_{\rm int}})}
\ge\frac{\sqrt{B_0}}{2}
\quad\text{for every }s.
}
\]
A checker can compute a downward dyadic rational lower enclosure of the right-hand side using integer square root.

## 4. What this closes

The previous radius certificate required an externally supplied positive period-minimum enstrophy bound. The composition replaces that input with a pointwise nontriviality witness, a uniform gradient bound, a Sobolev constant, and the profile period. The only remaining independent tail input is CΩ and its onset radius R0.

This is a quantitative local nontriviality statement for the assumed profile. It does not imply finite-time blow-up unless the existence, localization, and stability portions of the full construction are separately proved.

## 5. Evidence boundary

The Lean profile interface supplies qualitative nontriviality, not a certified numerical a. Its derivative-decay constant can bound L only after exact norm conventions are reconciled. The actual profile certificate must supply or justify a, CΩ, and R0, and the Sobolev constant must be a valid upper enclosure. The checker verifies only rational propagation from those inputs; it does not validate the profile, tail, PDE, or certificate.

**Classification:** conditional quantitative corollary; no blow-up theorem claimed.
