# Minimal time-integrability envelope for DSS pressure-gauge Liouville normalization

**Date:** 2026-12-06  
**Status:** Conditional analytic weakening of the time-integrated pressure-gauge lemma. Scratch derivation and exact exponent checks; not a blow-up theorem.

## 1. Weaker hypothesis

Use the notation of the time-integrated DSS pressure-gauge lemma. Let
\[
A_0(s)=\sup_y\langle y\rangle^\alpha|W(s,y)|,
\quad
A_1(s)=\sup_y\langle y\rangle^{\alpha+1}|\nabla W(s,y)|,
\]
and let \(A_\gamma(s)\) control the local and scale-weighted spatial \(C^\gamma\) seminorm of \(\nabla W\), including the compact core. Assume the profile equation holds distributionally, \(W\) is divergence-free, and for a.e. s the stated local regularity is available.

The previous sufficient condition required all three envelopes in L2(I). It is enough instead to require only
\[
\boxed{
\mathcal K(s):=A_0(s)^2+A_1(s)^2+A_0(s)A_\gamma(s)
\in L^1(I).
}
\tag{1}
\]
No separate L2 or L1 assumption on \(A_\gamma\) is needed. Since I is bounded, (1) implies \(A_0,A_1\in L^2(I)\subset L^1(I)\), and Cauchy--Schwarz gives \(A_0A_1\in L^1(I)\).

## 2. Why the pressure estimate still closes

For \(F=W\otimes W\), the pointwise product bounds are
\[
|F|\le A_0^2\langle y\rangle^{-2\alpha},\qquad
|\nabla F|\le 2A_0A_1\langle y\rangle^{-2\alpha-1},
\]
and the local Hölder estimate is
\[
[\nabla F]_{C^\gamma}
\le C(A_0A_\gamma+A_1^2)
\langle y\rangle^{-2\alpha-1-\gamma}.
\]
Thus the local/far-field Calderón--Zygmund decomposition for
\(\nabla q_0=R_iR_j\nabla F_{ij}\) has a time-dependent coefficient bounded by C\(\mathcal K(s)\), because
\(2A_0A_1\le A_0^2+A_1^2\). The same three spatial decay regimes follow:
\[
|\nabla q_0(s,x)|\le C\mathcal K(s)
\begin{cases}
|x|^{-2\alpha-1},&2\alpha<n,\\
|x|^{-n-1}\log(2+|x|),&2\alpha=n,\\
|x|^{-n-1},&2\alpha>n.
\end{cases}
\]
The compact-core contribution is also bounded by C\(\mathcal K(s)\), using the compact-core part of \(A_\gamma\) and the weighted pointwise envelopes.

## 3. Remaining radial-average terms

The time derivative and similarity-drift terms require only time integrability of A0 and A1. Condition (1) supplies this automatically. The viscosity term is bounded by a deterministic factor tending to zero times A0(s); the nonlinear term by a deterministic factor tending to zero times A0(s)^2; and the canonical pressure term by a deterministic factor tending to zero times \(\mathcal K(s)\). All coefficients are integrable by (1), so dominated convergence closes the same radial-average Liouville argument.

Consequently, under the unchanged spatial decay, local Hölder, divergence-free and distributional profile-equation hypotheses, the conclusion remains
\[
\nabla_y(q-q_0)=0
\]
in distributions on I×R^n. This only fixes the pressure gauge; it does not establish a nontrivial profile.

## 4. Strict weakening example

Near s=0 on I=(0,1), take envelope rates
\[
A_0(s)\asymp s^{-1/4},\quad
A_1(s)\asymp s^{-1/4},\quad
A_\gamma(s)\asymp s^{-2/3}.
\]
Then A0² and A1² behave like s^-1/2, and A0 Aγ behaves like s^-11/12; all are integrable. But Aγ² behaves like s^-4/3 and is not integrable. Hence the new condition admits a genuine case excluded by the earlier all-three-in-L2 hypothesis.

More generally, for power rates A0~s^-a, A1~s^-b, Aγ~s^-g, the sufficient endpoint conditions are 2a<1, 2b<1, and a+g<1. These are exactly the three terms in (1).

## 5. Claim boundary

The weakening is only in time integrability. It does not weaken the local spatial regularity needed to define and estimate the canonical pressure, and it does not remove the need for the actual weak profile equation. The pressure-kernel split and distributional testing still require independent review before integration into the parent proof. No numerical PDE, profile existence, stability, smooth-data transfer, or finite-time blow-up is established.

The P=NP work has no demonstrated bearing on this analytic integrability step.
