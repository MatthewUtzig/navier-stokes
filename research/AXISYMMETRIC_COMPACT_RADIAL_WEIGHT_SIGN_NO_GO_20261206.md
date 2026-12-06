# No-go theorem: compact radial localization cannot preserve the swirl-flux sign

Date: 2026-12-06 UTC
Status: rigorous one-dimensional structural obstruction; not a Navier–Stokes blow-up or regularity theorem.

## Statement

Let \(\phi\in C_c^1((0,\infty))\). If
\[
\phi(r)+r\phi'(r)\geq 0\qquad\text{for every }r>0,
\]
then \(\phi\equiv0\).

The same conclusion holds for \(\phi\in C^1([0,\infty))\) with compact support, provided \(\phi\) is finite at the axis.

## Proof

Set \(g(r)=r\phi(r)\). Then
\[
g'(r)=\phi(r)+r\phi'(r).
\]
The assumed inequality says \(g'\geq0\), so \(g\) is nondecreasing.

Because \(\phi\) has compact support, there are \(0<a<b<\infty\) such that \(g(r)=0\) for \(r\leq a\) and \(r\geq b\). Monotonicity therefore gives, for every \(r\in[a,b]\),
\[
0=g(a)\leq g(r)\leq g(b)=0.
\]
Thus \(g\equiv0\), and since \(r>0\), \(\phi\equiv0\).

For compact support reaching the axis, continuity and finiteness give \(g(0)=0\); the same monotonicity argument, together with \(g=0\) beyond the support, again forces \(g\equiv0\).

## Consequence for the axisymmetric swirl estimate

The exact cylindrical commutator identity is
\[
I_\phi=\int_0^\infty(\phi+r\phi')\,r\,\xi^2\,dr.
\]
A nontrivial compactly supported radial weight can therefore never make this integrand coefficient nonnegative everywhere. This is stronger than the observation that a generic decreasing cutoff may produce a negative region: **there is no nonzero compact radial cutoff that preserves the full-radial pointwise positivity condition globally.**

Any successful localization must consequently retain and estimate the negative commutator, use a non-pointwise cancellation with other terms in the coupled PDE, or abandon compact radial localization for a noncompact weight with separately controlled tails. Merely searching for a better nonnegative compact cutoff cannot close this estimate.

## Scope

This theorem concerns the scalar weight coefficient only. It does not rule out a localized estimate in which the commutator is compensated by transport, pressure, diffusion, or a structural constraint on \(\xi\). It gives no Navier–Stokes solution and no blow-up conclusion.

## Verification

The proof is a direct application of the fundamental theorem of calculus and monotonicity. It is exact and requires no numerical approximation, profile assumption, or unverified external certificate.


## Decaying-weight corollary

Suppose additionally that \(\phi\geq0\), \(g(r)=r\phi(r)\) is nondecreasing, and \(g(r)\to0\) as \(r\to\infty\). Then \(g\equiv0\): for each \(r\), monotonicity gives \(g(r)\leq\lim_{R\to\infty}g(R)=0\), while nonnegativity gives \(g(r)\geq0\). Hence \(\phi\equiv0\).

More generally, if \(\phi(r_0)>0\) at some \(r_0>0\), monotonicity forces
\[
\phi(r)\geq\frac{r_0\phi(r_0)}{r},\qquad r\geq r_0.
\]
Thus any nontrivial nonnegative weight satisfying the pointwise sign condition has a \(1/r\) lower tail and
\[
\int_{r_0}^\infty \phi(r)\,r\,dr=\infty.
\]
So the obstruction is not limited to compact support: no nonzero nonnegative weight can simultaneously satisfy global pointwise sign preservation and finite cylindrical radial mass.
