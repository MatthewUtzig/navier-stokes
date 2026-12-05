# DSS critical-norm transfer: final nonextendibility gate

**Date:** 2026-12-05  
**Status:** conditional theorem closing the last logical implication from critical-norm growth to failure of regular continuation. It does not construct a DSS profile or establish its hypotheses.

## 1. Purpose

The repository's measurable-phase and growing-annulus arguments aim to prove
\[
\operatorname*{ess\,sup}_{t\in(T-\varepsilon,T)}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty
\quad\text{for every }\varepsilon>0.
\tag{1}
\]
This note records exactly what (1) implies, and which solution-class hypotheses must accompany it. The conclusion is nonextendibility of a suitable finite-energy solution, not merely a large numerical norm.

## 2. Conditional theorem

Let \(u\) be a divergence-free suitable weak solution of the unforced three-dimensional Navier–Stokes equations on \(\mathbb R^3\times(0,T)\), with finite-energy initial data. Suppose \(u\) is smooth on every compact subinterval of \([0,T)\), and satisfies (1).

Then \(u\) cannot be regular at \((x,T)\) for every \(x\in\mathbb R^3\). In particular, it has no smooth finite-energy continuation across time \(T\).

### Proof

Assume, for contradiction, that the solution is regular through time \(T\). The endpoint regularity theorem of Escauriaza–Seregin–Šverák states that a suitable weak solution with
\[
u\in L^\infty((T-\varepsilon,T);L^3(\mathbb R^3))
\]
is regular at time \(T\). Equivalently, if the solution is singular at \(T\), the critical norm cannot remain essentially bounded on any terminal time interval.

Under the assumed regular continuation, smoothness and finite-energy continuation give the local-in-time critical-norm bound required by the continuation criterion. This contradicts (1). Therefore no such regular continuation exists. \(\square\)

The theorem uses the endpoint criterion only in its appropriate suitable-weak-solution setting; a classical solution on \([0,T)\) must first be shown to belong to that class.

## 3. How the DSS transfer supplies (1)

Suppose the similarity variables are
\[
s=-\log(T-t),\qquad
u(t,x)=(T-t)^{-1/2}
U\!\left(s,\frac{x-x_0}{\sqrt{T-t}}\right).
\]
The critical scaling identity is
\[
\|u(t)\|_{L^3(\mathbb R^3)}
=\|U(s)\|_{L^3(\mathbb R^3)}.
\]
Thus it is enough to prove that for every \(M>0\) and every sufficiently large \(S\), the set
\[
\{s>S:\|U(s)\|_3>M\}
\]
has positive measure. A lower bound on a positive-measure subset of each sufficiently late similarity period is more than sufficient. Since \(t=T-e^{-s}\) is a smooth increasing bijection, these sets map to positive-measure physical-time sets accumulating at \(T\).

The measurable-phase transfer lemma already supplies this conclusion conditionally from:
- a positive-measure phase set with large profile \(L^3(B_R)\) norm;
- exact discrete similarity recurrence (orthogonal recurrence is sufficient);
- local \(L^3(B_R)\) tracking error tending to zero.

The growing-annulus variant can use an exponentially decaying global \(L^6\) tracking error, provided its radius-growth exponent is strictly smaller than twice the stability exponent.

## 4. Mandatory hypotheses checklist

Before applying this gate to any proposed profile construction, verify all of the following:

1. **PDE:** the reconstructed physical velocity solves the original unforced equations, not a forced or modified system.
2. **Initial data:** at some finite similarity time \(s_0\), the reconstructed velocity is divergence-free and belongs to the required smooth finite-energy initial-data class.
3. **Existence interval:** the solution is defined and classical for every \(t<T\).
4. **Suitable weak solution:** the classical solution satisfies the local energy inequality and belongs to the suitable weak class on \((0,T)\).
5. **Tracking:** the profile-to-solution error estimate is proved for the actual solution, not only for a formal ansatz or approximate solution.
6. **Critical growth:** the phase/annulus argument proves essential unboundedness on every terminal interval, not just growth at a sequence of isolated similarity times.
7. **No hidden forcing:** all pressure and correction terms are exactly those of the unforced Navier–Stokes system.

Failure of any item blocks the conclusion.

## 5. Interpretation

The critical-norm conclusion is a valid singularity detector when paired with the solution-class hypotheses above. It is not a pointwise-in-time lower bound, does not imply monotone growth, and does not by itself construct the solution.

In particular, a profile-level logarithmic tail, a formal similarity solution, or a numerical certificate does not establish finite-time blow-up until the profile-to-solution existence and tracking steps are independently proved.

## 6. Research consequence

This isolates the remaining work cleanly:

- Profile construction and certificate verification;
- unforced finite-energy initial-data realization;
- actual-solution stability/tracking;
- suitable-weak-solution membership;
- critical-norm divergence transfer.

Once these are established, the endpoint criterion converts critical-norm divergence into nonextendibility. Until then, the result remains conditional.

**Reference:** L. Escauriaza, G. Seregin and V. Šverák, “L_{3,\infty}-solutions of Navier–Stokes equations and backward uniqueness,” Russian Mathematical Surveys 58 (2003), 211–250.
