# Global-density weakening for DSS critical-L3 transfer

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_TRANSFER_MINIMAL_CONTAMINATION_THRESHOLD.md\`  
**Branch:** \`research/dss-l3-global-density-transfer-20261205\`  
**Status:** proved measure-theoretic lemma; conditional PDE transfer only.

## 1. Purpose

The parent result imposes a uniform late-window contamination bound: every sufficiently late period window must have bad-time measure strictly below the length of the profile's high-L3 phase interval. This note weakens that requirement to a single global upper-density bound. Individual periods may be completely contaminated.

## 2. Setup

Let \(P>0\) be the DSS period and let \(I\subset[0,P)\) be measurable with \(|I|=\ell>0\). Define
\[
E_I=\bigcup_{k\ge0}(I+kP).
\]
For a fixed threshold \(M>0\), suppose there are a finite radius \(R_M\) and phase interval \(I_M\subset[0,P)\), of measure \(\ell_M>0\), such that
\[
\|W(s)\|_{L^3(B_{R_M})}>\tfrac32 M
\quad\text{for a.e. }s\in I_M+kP,\ k\ge0.
\]
Let
\[
e_M(s)=\|U(s)-W(s)\|_{L^3(B_{R_M})},\qquad
B_M=\{s\ge0:e_M(s)>M/2\}.
\]
Assume the relevant maps are measurable.

## 3. Global-density transfer lemma

**Theorem.** If
\[
\boxed{\quad
\limsup_{S\to\infty}\frac{|B_M\cap[0,S]|}{S}
<\frac{\ell_M}{P},
\quad}\tag{GD}
\]
then the good phase set \(E_{I_M}\setminus B_M\) has positive lower asymptotic density along period endpoints:
\[
\liminf_{N\to\infty}
\frac{|(E_{I_M}\setminus B_M)\cap[0,NP]|}{NP}
\ge
\frac{\ell_M}{P}
-\limsup_{S\to\infty}\frac{|B_M\cap[0,S]|}{S}
>0.
\]
Consequently there are arbitrarily large similarity times \(s\) (indeed a set of unbounded measure) for which
\[
\|U(s)\|_{L^3(B_{R_M})}>M.
\]

**Proof.** Periodicity gives \(|E_{I_M}\cap[0,NP]|=N\ell_M\). Since
\[
|(E_{I_M}\setminus B_M)\cap[0,NP]|
\ge N\ell_M-|B_M\cap[0,NP]|,
\]
divide by \(NP\) and take the lower limit. Condition (GD) gives the strict positive lower bound. On the good set, the triangle inequality yields
\[
\|U(s)\|_{L^3(B_{R_M})}
\ge \|W(s)\|_{L^3(B_{R_M})}-e_M(s)>3M/2-M/2=M.
\]
This proves the similarity-time assertion.

For the physical similarity map \(t=T-e^{-s}\), the derivative \(dt/ds=e^{-s}\) is strictly positive and bounded below on every finite period interval. Thus any positive-measure good subset of a finite interval maps to a positive-measure physical-time subset. Since the good set has unbounded measure, it meets arbitrarily late finite intervals in positive measure. Critical \(L^3\) scaling preserves the \(L^3\) norm, so the physical solution has arbitrarily large essential \(L^3\) norm on time sets of positive measure approaching \(T\). If (GD) is available for every \(M\), this yields unbounded \(L^\infty_tL^3_x\) norm as \(t\uparrow T\).

## 4. Nonperiodic recurrence corollary

The counting argument does not require exact periodicity. Let \(E_M\subset[0,\infty)\) be any measurable set on which the profile satisfies the same lower bound \(\|W(s)\|_{L^3(B_{R_M})}>3M/2\). Define its lower asymptotic density
\[
d_-(E_M)=\liminf_{S\to\infty}|E_M\cap[0,S]|/S
\]
and the bad-set upper density
\[
d_+(B_M)=\limsup_{S\to\infty}|B_M\cap[0,S]|/S.
\]
If \(d_-(E_M)>d_+(B_M)\), then
\[
\liminf_{S\to\infty}|(E_M\setminus B_M)\cap[0,S]|/S
\ge d_-(E_M)-d_+(B_M)>0.
\]
This follows directly from \(|E_M\setminus B_M|\ge |E_M|-|B_M|\). Thus the transfer applies to any recurrent or almost-periodic profile high-norm set with a positive lower density, not only discretely self-similar profiles. The periodic theorem is the special case \(d_-(E_M)=\ell_M/P\).

This corollary still requires that the physical similarity transformation and critical norm scaling are valid for the candidate profile class. It is a measure-theoretic transfer principle, not a profile existence theorem.

## 5. Why this is weaker than uniform-window contamination

The previous condition controls
\[
\limsup_{S\to\infty}\sup_{a\ge S}|B_M\cap[a,a+P]|<\ell_M.
\]
Condition (GD) only controls the long-run average bad-time density. It permits isolated windows, or even long blocks of windows, to be fully bad, as long as their cumulative upper density remains strictly below \(\ell_M/P\). It therefore avoids requiring every late period to contain a good phase point.

The condition is still an analytic hypothesis about the tracking error; it has not been established for any constructed Navier–Stokes solution.

## 5. Measure-only sharpness

The threshold \(\ell_M/P\) is sharp if only the global upper density of \(B_M\) is known. Take \(B_M=E_{I_M}\). Then
\[
\lim_{S\to\infty}|B_M\cap[0,S]|/S=\ell_M/P,
\]
and \(E_{I_M}\setminus B_M\) is empty. Thus allowing density equal to, or greater than, \(\ell_M/P\) cannot guarantee a good phase time from density information alone.

## 6. Scope and non-claims

This result:
- weakens the measure-theoretic tracking assumption in the conditional DSS-profile-to-physical-\(L^3\) transfer and extends the set argument to nonperiodic recurrent profiles;
- does not construct a DSS or recurrent profile or prove the density hypothesis for a Navier–Stokes solution;
- does not prove blow-up or contradict global regularity;
- does not address the existence, stability, pressure matching, or admissibility of a candidate profile.

The decisive remaining problem is to derive (GD), for each \(M\), from PDE estimates or from a validated construction.

## 7. Reproduction

Run:
\`\`\`sh
python3 research/check_dss_l3_global_density_transfer.py
\`\`\`
The exact-rational checker validates the finite-period counting inequality and the equality counterexample. The theorem itself is the elementary measurable-set argument above; the checker is not a substitute for its hypotheses.
