# Cesàro moment criterion for DSS/recurrent critical-L3 transfer

**Date:** 2026-12-05  
**Parent:** \`DSS_L3_GLOBAL_DENSITY_TRANSFER.md\`  
**Branch:** \`research/dss-l3-moment-tracking-transfer-20261205\`  
**Status:** proved conditional measure-theoretic criterion; PDE moment bound unestablished.

## 1. Question

Can the global bad-time density hypothesis be replaced by a more directly estimable time-average bound on the tracking error? Yes: a Cesàro \(L^q\) bound implies the needed upper-density estimate by Markov's inequality.

## 2. Setup

Let \(E_M\subset[0,\infty)\) be a measurable profile high-norm set with
\[
\|W(s)\|_{L^3(B_{R_M})}>\tfrac32M
\quad\text{for a.e. }s\in E_M,
\]
and define
\[
e_M(s)=\|U(s)-W(s)\|_{L^3(B_{R_M})},\qquad
B_M=\{s:e_M(s)>M/2\}.
\]
Assume \(e_M^q\) is measurable and locally integrable for some \(q>0\). Let
\[
\rho_M=\liminf_{S\to\infty}\frac{|E_M\cap[0,S]|}{S}.
\]

## 3. Moment-to-density theorem

**Theorem.** If
\[
\boxed{\quad
L_M:=\limsup_{S\to\infty}
\frac1S\int_0^S e_M(s)^q\,ds
<\left(\frac M2\right)^q\rho_M,
\quad}\tag{CM}
\]
then
\[
\liminf_{S\to\infty}
\frac{|(E_M\setminus B_M)\cap[0,S]|}{S}
\ge \rho_M-\left(\frac2M\right)^qL_M>0.
\]
In particular, there are arbitrarily late similarity times on which
\[
\|U(s)\|_{L^3(B_{R_M})}>M.
\]

**Proof.** Chebyshev–Markov gives
\[
|B_M\cap[0,S]|
\le \left(\frac2M\right)^q\int_0^S e_M(s)^q\,ds.
\]
Divide by \(S\) and take the upper limit:
\[
d_+(B_M)\le (2/M)^qL_M<\rho_M=d_-(E_M).
\]
Apply the general profile-set minus bad-set density lemma. On the surviving good set, the triangle inequality gives the strict \(L^3\) lower bound. The physical similarity-time map preserves positive measure on each finite interval, and critical \(L^3\) scaling preserves the norm.

## 4. Consequences

- For DSS profiles, \(\rho_M=|I_M|/P\) when the high-norm phase set is the periodic repetition of \(I_M\).
- For nonperiodic recurrent profiles, any positive lower density \(\rho_M\) works.
- The criterion allows tracking errors that do not converge pointwise to zero. It requires only that their long-run \(q\)-moment be sufficiently small compared with the profile's high-norm density and threshold.
- The result is threshold-dependent: \(R_M\), \(E_M\), and the moment bound may all depend on \(M\).

## 5. Sharpness and limitation

Markov's inequality is sharp at the level of moment information: take \(e_M=M/2+\epsilon\) on a set of density \(\rho_M\) and zero elsewhere. Its moment can approach \((M/2)^q\rho_M\) from above while the entire profile high-norm set is bad. At equality, no positive good-time density follows from this information alone.

The PDE problem is now concentrated in proving (CM), or a better structural estimate, for a candidate profile/solution pair. This note does not prove that such a pair exists and does not prove Navier–Stokes blow-up.

## 6. Reproduction

Run:
\`\`\`sh
python3 research/check_dss_l3_moment_tracking_transfer.py
\`\`\`
The checker uses exact rational arithmetic for the density margin and the Markov threshold. It does not validate PDE hypotheses.
