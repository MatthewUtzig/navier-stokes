# Conditional phase-modulus upgrade for weak-DSS positive-trace estimates

**Date:** 2026-12-05  
**Status:** elementary conditional lemma; PDE regularity hypothesis not yet proved.

## Purpose

The positive-trace argument gives a lower bound on the measure of phases where
\[
h_R(s)=\int_{B_R}|W(s,y)|^3\,dy
\]
is large. Under only a uniform (L^6) slice cap, the resulting scale is
(R^{-3/2}\log R). This note isolates exactly how a quantitative phase-time modulus could improve that estimate.

## Lemma

Let (h:[0,P]\to[0,\infty)) be continuous and periodic, absolutely continuous on the circle, and satisfy
\[
\frac1P\int_0^P h(s)\,ds\ge m>0,
\qquad |h'(s)|\le K\quad\text{a.e.}
\]
For (K>0), set (E=\{s:h(s)>m/2\}). Then
\[
\boxed{|E|\ge \min\left(P,\frac{m}{K}\right).}
\]
For (K=0), the same hypotheses imply (h(s)\ge m) everywhere and (|E|=P).

### Proof

Continuity and the average lower bound imply that some (s_0) satisfies (h(s_0)\ge m). Let (d_P) denote circular distance on the phase circle of circumference (P). Absolute continuity and the derivative bound imply
\[
h(s)\ge h(s_0)-K d_P(s,s_0)
\ge m-Kd_P(s,s_0).
\]
Thus every phase with (d_P(s,s_0)<m/(2K)) belongs to (E). The circular ball of radius (m/(2K)) has measure (min(P,m/K)), proving the claim (endpoints do not affect measure). \(\square\)

## Application to the positive-trace DSS route

If
\[
\int_0^P h_R(s)\,ds\ge c_1\log R,
\]
then (m_R=(c_1/P)\log R). If a new PDE estimate proves a periodic Lipschitz bound
\[
\|h_R'\|_{L^\infty(0,P)}\le K_R,
\]
the phase set above the half-mean has measure
\[
\boxed{|E_R|\ge
\min\left(P,\frac{c_1\log R}{P K_R}\right).}
\]
This improves the (L^6)-cap-only estimate of order (R^{-3/2}\log R) whenever the derived (K_R) grows strictly slower than (R^{3/2}), up to fixed constants. More precisely, if (K_R\le C R^\beta) for some (\beta<3/2), then the lower bound is of order (R^{-\beta}\log R), until it reaches the trivial ceiling (P).

Under the same DSS physical-time change of variables, (t_R'(s)\gtrsim_A R^{-2}), so the corresponding physical-time set has measure at least
\[
|F_R|\gtrsim_A R^{-2}
\min\left(P,\frac{c_1\log R}{P K_R}\right).
\]

## Critical limitation: deriving (K_R)

The weak-profile predicate used in the existing conditional theorem supplies local distributional time regularity, but it does not automatically supply the (L^\infty_s) derivative bound above for the sharp-ball functional (h_R). Formally differentiating gives
\[
h_R'(s)=3\int_{B_R}|W|W\cdot\partial_sW,
\]
which requires a justified dual pairing, boundary treatment, and quantitative control uniform in phase. The indicator of (B_R) is not an admissible smooth test by itself.

A legitimate PDE route should first replace the sharp ball by a smooth radial cutoff (\chi_R), establish absolute continuity of
\[
h_{R,\chi}(s)=\int \chi_R(y)|W(s,y)|^3\,dy,
\]
and derive an explicit bound for its derivative from the weak similarity equation, pressure gauge, and available slice norms. The cutoff transition error must then be quantified before passing to a sharp-ball statement.

No phase-modulus estimate is asserted here. In particular, this lemma does not close the weak-DSS existence gap or prove blowup.

## Research decision

The next decisive task is to derive the best available (K_R) (or a weaker (W^{1,q}) phase-modulus estimate) from the literal weak-profile hypotheses, without silently upgrading weak regularity to smoothness. If the resulting exponent is (\beta\ge3/2), this route does not improve the existing phase-measure power; document that obstruction and move to an evolution inequality or a different concentration functional.
