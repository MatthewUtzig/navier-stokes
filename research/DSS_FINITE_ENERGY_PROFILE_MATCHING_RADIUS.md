# Finite-energy obstruction to matching the DSS 1/r tail in L2

**Date:** 2026-12-05  
**Status:** conditional energy lemma; not an L3 no-go theorem.  
**Purpose:** identify the finite-energy scale underlying the annular transfer exponent.

## 1. Similarity rescaling of the physical energy

Let \(T\) be the candidate singular time and set
\[
s=\log\frac1{T-t},\qquad
y=\frac{x}{\sqrt{T-t}},\qquad
U(s,y)=\sqrt{T-t}\,u(t,\sqrt{T-t}\,y).
\]
Then
\[
\|U(s)\|_2^2=(T-t)^{-1/2}\|u(t)\|_2^2
\le E_0 e^{s/2},
\tag{1.1}
\]
where \(E_0=\|u_0\|_2^2\), by the unforced energy inequality.

Thus the rescaled solution's available \(L^2\) energy grows like \(e^{s/2}\).

## 2. Profile mass on a dyadic shell

Suppose the DSS profile has a phasewise radial \(L^2\)-trace lower bound
\[
S(s,r)=\int_{\mathbb S^2}|rW(s,r\omega)|^2d\omega\ge c_0>0
\]
for phases in a set \(F\) and all sufficiently large \(r\).

For a dyadic shell \(D_R=\{R<|y|<2R\}\),
\[
\begin{aligned}
\|W(s)\|_{L^2(D_R)}^2
&=\int_R^{2R}S(s,r)\,dr\\
&\ge c_0R.
\end{aligned}
\]
Therefore
\[
\|W(s)\|_{L^2(D_R)}\ge\sqrt{c_0R}.
\tag{2.1}
\]

## 3. Maximum L2 matching radius

Suppose, in addition, that the rescaled solution tracks the profile on this shell in the sense
\[
\|U(s)-W(s)\|_{L^2(D_R)}
\le\varepsilon R^{1/2},
\qquad 0<\varepsilon<\sqrt{c_0}.
\]
The reverse triangle inequality and (1.1)–(2.1) imply
\[
(\sqrt{c_0}-\varepsilon)R^{1/2}
\le\|U(s)\|_2
\le E_0^{1/2}e^{s/4}.
\]
Hence
\[
\boxed{
R\le
\frac{E_0}{(\sqrt{c_0}-\varepsilon)^2}e^{s/2}.
}
\tag{3.1}
\]
Equivalently, the largest dyadic radius on which finite-energy \(U\) can remain L2-close to a profile with a nonzero 1/r trace grows at most like \(e^{s/2}\).

Writing \(R\sim e^n\), this is
\[
n\le\frac{s}{2}+O(1),
\qquad s\ge2n-O(1).
\tag{3.2}
\]
This is the same similarity-scale relation that appears in the global \(\dot H^1\)-to-local-\(L^3\) transfer and leads to the \(b_3/2\) benchmark.

## 4. What this does and does not prove

This is an L2 matching obstruction. It does **not** by itself prove that an L3 tracking estimate with \(\eta<2\kappa\) is impossible:

- L3 closeness does not imply L2 closeness without additional uniform integrability or pointwise control.
- The current finite-codimension stability theorem supplies a homogeneous \(\dot H^1\) estimate, not the L2 shell estimate assumed above.
- The phasewise radial trace lower bound must be verified from the exact profile theorem.
- A perturbation could in principle concentrate in a way that defeats the L2 comparison while preserving an L3 lower bound.

The lemma therefore constrains any proposed improvement but is not a no-go theorem for the local L3 target.

## 5. Research use

If a new local stability argument claims \(\eta<2\kappa\), test whether its stronger norm also implies L2 closeness on dyadic shells beyond the radius (3.1). If it does, the claim conflicts with finite energy. If it controls only L3, a separate analysis is required.

This gives a concrete consistency check for the non-homogeneous local tracking programme.
