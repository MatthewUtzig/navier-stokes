# Rigidity of time-independent profiles on a continuously expanding lattice

**Date:** 2026-12-05
**Status:** exact conditional rigidity lemma; not a no-blow-up theorem.
**Parent:** `FIXED_TORUS_SELF_SIMILAR_DOMAIN_AUDIT.md`.

## Proposition

Let (I\subset\mathbb R) be a nonempty open interval and let
\[
\ell(s)=a e^{s/2},\qquad a>0.
\]
Suppose (F:\mathbb R^3\to\mathbb R^m) is continuous and, for every
(s\in I) and each coordinate vector (e_j),
\[
F(y+\ell(s)e_j)=F(y)\quad\text{for all }y\in\mathbb R^3.
\]
Then (F) is constant. If, in addition, (F(y)\to0) as
(|y|\to\infty), or (F) has zero spatial mean on any compatible
fundamental cell, then (F\equiv0).

## Proof

The image (J=\ell(I)) is a nonempty open interval in ((0,\infty)),
because (\ell) is continuous and strictly increasing. For any
(a_1,a_2\in J), both (a_1e_j) and (a_2e_j) are periods of (F).
The period group is closed under subtraction: if (h_1,h_2) are periods,
then
\[
F(y+(h_1-h_2))=F((y-h_2)+h_1)=F(y-h_2)=F(y).
\]
Thus every ((a_1-a_2)e_j) is a period. Since (J-J) contains an open
neighborhood of zero, all sufficiently small translations (he_j) are
periods. Integer sums of these translations show that every real
translation (he_j) is a period. Applying this for (j=1,2,3), (F)
is invariant under every translation in (mathbb R^3), hence constant.
The additional normalizations force that constant to vanish.

## Scope and non-implications

1. The proposition applies to a **single spatial profile independent of
   similarity time** that is required to obey the physical torus
   periodicity for every time in an interval.
2. It does not apply to (W(s,y)) with genuine similarity-time dependence.
   Such a field can be periodic on the expanding lattice
   (ell(s)\mathbb Z^3) at each (s), and must be studied using the
   moving-lattice PDE and its derivative correction.
3. It does not exclude blow-up on the physical torus. It only rules out
   importing a time-independent Euclidean spatial profile while imposing
   all continuously varying physical periods.
4. No assumption about the Navier–Stokes equation is used: this is a
   geometric/functional compatibility lemma. It is a guardrail against
   confusing the fixed physical torus with a fixed rescaled torus.

## Consequence for the research programme

A periodic-domain blow-up proposal based on a stationary spatial DSS profile
must either (i) supply a genuinely time-dependent moving-lattice profile,
(ii) use a different formulation compatible with the fixed physical lattice,
or (iii) establish that its profile is not required to satisfy the continuum
of physical periods. The lemma cannot be bypassed by a fixed-cell Fourier
calculation alone.
