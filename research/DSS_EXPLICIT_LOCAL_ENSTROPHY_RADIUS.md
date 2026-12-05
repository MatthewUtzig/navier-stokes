# Explicit local-enstrophy radius from a certified vorticity tail

**Date:** 2026-12-05
**Status:** conditional quantitative corollary; not a profile-existence or blow-up theorem.

## 1. Purpose

The nontrivial-DSS-profile lemma gives an existential ball on which the profile gradient has a uniform positive lower bound. This note makes the radius explicit when a positive lower bound for the period-minimum enstrophy and a uniform vorticity tail constant are supplied by independent certificates.

Let
\[
B_*:=\inf_s\|\Omega(s)\|_2^2>0,
\qquad \Omega=\nabla\times W,
\]
and assume, for all similarity times and all \(|y|\ge R_0\),
\[
|\Omega(s,y)|\le C_\Omega |y|^{-2}.
\tag{1}
\]
The inputs to the checker are certified rational bounds
\[
0<B_0\le B_*,\qquad 0\le C_\Omega\le C_0,
\qquad 0<R_0\le R_{0,+}.
\]

## 2. Explicit radius

For every \(R\ge R_0\), spherical integration gives
\[
\int_{|y|>R}|\Omega(s,y)|^2\,dy
\le 4\pi C_0^2\int_R^\infty r^{-2}\,dr
=\frac{4\pi C_0^2}{R}.
\]
Using \(\pi<22/7\), it is sufficient to choose
\[
R\ge \frac{176}{7}\frac{C_0^2}{B_0}.
\tag{2}
\]
Then the exterior enstrophy is at most \(B_0/2\), uniformly in \(s\), and hence
\[
\int_{B_R}|\Omega(s,y)|^2\,dy\ge \frac{B_0}{2}.
\]
Since \(|\nabla\times W|^2\le2|\nabla W|^2\),
\[
\boxed{
\|\nabla W(s)\|_{L^2(B_R)}
\ge \frac{\sqrt{B_0}}{2}
\quad\text{for every }s.
}
\tag{3}
\]
The checker rounds the right side of (2) upward to an integer radius and computes a downward dyadic rational enclosure of \(\sqrt{B_0}/2\).

## 3. Scope and proof obligations

This converts the compactness-based local lower bound into a certificate-ready finite radius **only if** the supplied bounds are valid for the actual profile. It does not derive \(B_0\), certify the vorticity tail, or prove relative periodicity, profile existence, or stability. The original enstrophy non-extinction lemma remains responsible for deriving positivity of \(B_*\) from its stated PDE and compactness hypotheses.

A certificate must separately justify:
- the uniform-in-s lower bound \(B_0\le B_*\);
- the pointwise tail bound (1), including its onset radius;
- the same profile, normalization, and similarity-time interval in both bounds.

The exact-rational checker validates only the arithmetic implication from those inputs to (2)–(3).
