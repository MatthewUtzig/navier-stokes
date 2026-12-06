# DSS log-radial leading tails: shellwise L3 obstruction with an orthogonal cocycle

**Date:** 2026-12-06  
**Status:** conditional analytic lemma. This generalizes the radius-independent angular leading coefficient to a coefficient periodic in log-radius, up to an orthogonal action. It does not establish that a particular certificate profile has this expansion.

## Setup

Let \(L>0\), \(Q\in O(3)\), and let \(A:\mathbb R\times S^2\to\mathbb R^3\) be measurable with
\[
A(\rho+L,\omega)=Q A(\rho,Q^{-1}\omega)
\]
for almost every \((\rho,\omega)\). Define the leading homogeneous field
\[
V(r\omega)=r^{-1}A(\log r,\omega),\qquad r>0.
\]
Let
\[
S_k=\{x\in\mathbb R^3:e^{kL}<|x|<e^{(k+1)L}\},\qquad k\in\mathbb Z,
\]
and set
\[
M=\int_0^L\int_{S^2}|A(\rho,\omega)|^3\,d\omega\,d\rho.
\]
Assume \(0<M<\infty\).

## Theorem: constant L3 mass on every geometric shell

For every integer \(k\),
\[
\boxed{\int_{S_k}|V(x)|^3\,dx=M.}
\]

**Proof.** In polar coordinates \(x=r\omega\), \(dx=r^2\,dr\,d\omega\). With \(\rho=\log r\), \(dr=r\,d\rho\), and hence
\[
|V(r\omega)|^3r^2\,dr
=r^{-3}|A(\log r,\omega)|^3r^3\,d\rho
=|A(\rho,\omega)|^3\,d\rho.
\]
Therefore
\[
\int_{S_k}|V|^3
=\int_{kL}^{(k+1)L}\int_{S^2}|A(\rho,\omega)|^3\,d\omega\,d\rho.
\]
Iterating the cocycle gives \(A(\rho+kL,\omega)=Q^kA(\rho,Q^{-k}\omega)\). Orthogonality preserves vector norm and spherical measure, so the last integral equals \(M\). \(\square\)

## Corollary: shellwise-small remainders still force global non-\(L^3\)

Let \(W=V+E\) outside a fixed ball, with
\[
e_k:=\|E\|_{L^3(S_k)}\longrightarrow0
\quad\text{as }k\to\infty.
\]
Then reverse Minkowski gives
\[
\|W\|_{L^3(S_k)}
\ge M^{1/3}-e_k,
\]
and consequently
\[
\boxed{\liminf_{k\to\infty}\int_{S_k}|W|^3\,dx\ge M>0.}
\]
The shells are disjoint, so \(W\notin L^3(\mathbb R^3)\).

This is stronger than merely knowing that the full \(L^3\) integral diverges: it gives a uniform positive lower bound on the mass of every sufficiently distant geometric shell. It also permits radial log-periodicity and a nontrivial orthogonal cocycle, rather than requiring a leading coefficient independent of \(\log r\).

## Connection with the DSS profile equation

For a profile satisfying
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\]
suppose an asymptotic expansion has the form
\[
W(s,r\omega)=r^{-1}U(s,\log r,\omega)+E(s,r,\omega).
\]
If the leading-order transport equation is justified, then
\[
\partial_sU+\tfrac12\partial_\rho U=0,
\qquad \rho=\log r,
\]
so \(U(s,\rho,\omega)=A(\rho-s/2,\omega)\).

If the profile has DSS recurrence
\[
W(s+S,y)=R\,W(s,R^{-1}y),
\]
then the leading coefficient obeys
\[
A(\eta-S/2,\omega)=R A(\eta,R^{-1}\omega),
\]
or equivalently
\[
A(\eta+S/2,\omega)=R^{-1}A(\eta,R\omega).
\]
This is precisely the cocycle above with \(L=S/2\) and \(Q=R^{-1}\). In particular, if \(R=I\), the leading coefficient is periodic in log-radius with period \(S/2\).

The formal derivation requires a remainder whose derivatives are small enough that the Laplacian, nonlinear term, and pressure gradient are lower order than \(r^{-1}\). The no-log pressure-gradient estimate recorded separately is one of the needed inputs; it does not by itself supply the asymptotic expansion.

## Why this matters for the Alpöge–Buckmaster candidate

The paper gives the upper decay bound \(|W(s,y)|\lesssim(1+|y|)^{-1}\) and notes that the resulting physical DSS field is bounded in weak \(L^3\), not in strong \(L^3\). The certificate's published Lean data structure records upper decay bounds, not a nonzero log-radial leading coefficient or a shellwise remainder estimate.

Therefore this theorem supplies a sharper **conditional test** for the candidate:
- if a nonzero cocycle leading tail and shellwise-small \(L^3\) remainder can be proved, strong \(L^3\) exclusion follows quantitatively;
- the certificate's current upper bounds alone do not establish either condition;
- no claim is made that the candidate has already passed this test.

## Proof audit

- [x] Polar-coordinate Jacobian and logarithmic radial substitution are explicit.
- [x] Orthogonal cocycle preserves both vector magnitude and spherical measure.
- [x] The lower bound uses only reverse Minkowski and shellwise \(L^3\) smallness.
- [x] The transport/DSS calculation gives the exact cocycle and identifies its period.
- [ ] Derive the leading expansion and shellwise remainder bounds from the actual certificate profile.
- [ ] Verify uniformity in similarity time and the pressure normalization for that profile.

**Conclusion:** the shellwise \(L^3\) obstruction extends to log-periodic radial tails with rotation/reflection cocycles. Its applicability to the claimed profile remains a separate analytical question.