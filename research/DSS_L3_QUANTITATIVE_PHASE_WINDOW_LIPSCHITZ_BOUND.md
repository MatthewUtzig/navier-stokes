# Quantitative DSS phase-window bound from a similarity-time derivative estimate

**Date:** 2026-12-05  
**Parent:** `DSS_L3_QUANTITATIVE_RADIUS_PHASE_GAP.md`  
**Status:** conditional analytic lemma; no profile or Navier–Stokes solution constructed.

## 1. Hypotheses

Fix a period P>0, a radius R, and M>0. Suppose the profile is relative-periodic up to an orthogonal map, so that its centered-ball L3 norm is P-periodic. Assume

\[
\frac1P\int_0^P\|W(s)\|_{L^3(B_R)}^3\,ds>(2M)^3.
\]

Then some phase s0 has \(\|W(s_0)\|_{L^3(B_R)}>2M\). In addition, assume the local profile is absolutely continuous as an L3(B_R)-valued map and

\[
\operatorname*{ess\,sup}_{s\in\mathbb R}
\|\partial_s W(s)\|_{L^3(B_R)}\le L_R<\infty.
\]

The derivative bound is a separate hypothesis; it must not be inferred from spatial smoothness alone without checking the profile equation and the required local norms.

## 2. Explicit phase-window estimate

The norm map is Lipschitz because

\[
\left|\|W(s)\|_{L^3(B_R)}-\|W(s_0)\|_{L^3(B_R)}\right|
\le \|W(s)-W(s_0)\|_{L^3(B_R)}
\le L_R|s-s_0|.
\]

Set

\[
\delta_M(R)=
\begin{cases}
P/4,&L_R=0,\\
\min\{P/4,\ M/(4L_R)\},&L_R>0.
\end{cases}
\]

For every \(|s-s_0|\le\delta_M(R)\), the norm variation is at most M/4, and hence

\[
\|W(s)\|_{L^3(B_R)}>7M/4>3M/2.
\]

Thus the high-profile phase set contains an interval of length at least

\[
\boxed{\ell_M(R)=2\delta_M(R)
=2\min\{P/4,\ M/(4L_R)\}}
\]

with the convention \(M/(4L_R)=+\infty\) when \(L_R=0\). This is a quantitative replacement for the merely qualitative continuity interval in the parent note.

## 3. Tracking-error measure budget

Let \(e_R(s)=\|U(s)-W(s)\|_{L^3(B_R)}\). On a profile interval I of length \(\ell_M(R)\), Chebyshev gives

\[
|\{s\in I:e_R(s)\ge M/2\}|
\le \left(\frac2M\right)^3\int_I e_R(s)^3\,ds.
\]

Therefore the strict condition

\[
\boxed{
\int_I e_R(s)^3\,ds
<\frac{M^3}{8}\ell_M(R)
}
\]

ensures that the good set where \(e_R<M/2\) has positive measure. On that set,

\[
\|U(s)\|_{L^3(B_R)}
\ge\|W(s)\|_{L^3(B_R)}-e_R(s)>M.
\]

Combined with critical L3 similarity scaling and a positive-Jacobian time change on each finite window, this gives the same conditional physical-time essential-unboundedness conclusion as the parent transfer theorem.

## 4. Dependency exposed, not eliminated

The logarithmic profile lower bound selects a radius that can be taken as

\[
R(M)>R_*\exp\left(\frac{8P}{K}M^3\right).
\]

The new estimate makes the required tracking budget explicit at that radius:

\[
\int_I e_{R(M)}^3
<\frac{M^3}{4}
\min\left\{\frac P4,\frac{M}{4L_{R(M)}}\right\}.
\]

It does **not** prove that this budget is achieved. In particular, the profile PDE has not yet supplied a usable bound on \(L_{R(M)}\), and the actual solution has not been shown to track the profile at this rate. Since R(M) grows exponentially in M^3, the local derivative bound may deteriorate rapidly.

## 5. What remains open

1. Derive \(L_R\) from a rigorously stated profile regularity class and the rescaled PDE.
2. Quantify the growth of \(L_R\) as R increases.
3. Prove a matching moving-window tracking-error estimate for an actual solution.
4. Verify the pressure, energy, initial-data, and endpoint-regularity obligations independently.

This is a conditional transfer refinement, not a profile construction or blow-up theorem.
