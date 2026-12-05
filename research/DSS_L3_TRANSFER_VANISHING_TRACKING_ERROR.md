# DSS profile-to-physical L3 transfer with merely vanishing tracking error

**Date:** 2026-12-05  
**Status:** conditional transfer theorem; a weakening of the exponential tracking hypothesis in \`DSS_L3_PROFILE_TO_PHYSICAL_TRANSFER.md\`. This is not a profile construction or a blow-up theorem.

## 1. Improvement

The previous transfer lemma assumes
\[
\|U(s)-W(s)\|_{L^6(\mathbb R^3)}\le C e^{-\kappa s},
\qquad \kappa>0.
\]
Inspection of its proof shows that no exponential rate is used. The proof first fixes a finite radius \(R\), and only afterwards shifts the corresponding similarity-time interval to late times. Therefore the exact needed hypothesis is simply
\[
\lim_{s\to\infty}\|U(s)-W(s)\|_{L^6(\mathbb R^3)}=0.
\]
This includes exponential, algebraic, logarithmic, and other rates of convergence, without selecting any particular modulus.

## 2. Theorem

Assume the profile hypotheses of the previous transfer lemma:

1. \(W(s+P,y)=QW(s,Q^{-1}y)\) for a fixed orthogonal \(Q\) and \(P>0\).
2. For all \(R\ge R_*\),
   \[
   \int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds
   \ge K\log(R/R_*),\qquad K>0.
   \]
3. For every finite \(R\), \(s\mapsto W(s)|_{B_R}\) is continuous into \(L^3(B_R)\).
4. \(U\) is defined for all sufficiently large similarity times and
   \[
   \|U(s)-W(s)\|_{L^6(\mathbb R^3)}\longrightarrow0
   \quad(s\to\infty).
   \]
5. \(u\) is related to \(U\) by the Navier--Stokes similarity scaling
   \[
   u(t,x)=(T-t)^{-1/2}U\left(-\log(T-t),
       \frac{x-x_0}{\sqrt{T-t}}\right).
   \]

Then
\[
\operatorname*{ess\,sup}_{t<T}\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
\]

### Proof

Fix \(M>0\). Choose \(R\ge R_*\) with
\[
\frac KP\log(R/R_*)>(2M)^3.
\]
Averaging over one profile period gives a phase \(s_R\in[0,P]\) for which
\[
\|W(s_R)\|_{L^3(B_R)}>2M.
\]
By local \(L^3\)-continuity, choose \(0<\delta\le P/4\) such that
\[
\|W(s)\|_{L^3(B_R)}>3M/2
\quad\text{whenever }|s-s_R|\le\delta.
\]
Orthogonal relative periodicity preserves centered-ball norms, so this lower bound holds on
\[
I_n=[s_R+nP-\delta,\ s_R+nP+\delta]
\]
for every integer \(n\).

Finite-ball Hölder gives
\[
\|U(s)-W(s)\|_{L^3(B_R)}
\le |B_R|^{1/6}\|U(s)-W(s)\|_{L^6(\mathbb R^3)}
= c_3R^{1/2}e(s),
\]
where \(c_3=(4\pi/3)^{1/6}\) and
\(e(s)=\|U(s)-W(s)\|_6\).

Since \(R\) is now fixed and \(e(s)\to0\), there exists \(S\) such that
\[
s\ge S\implies c_3R^{1/2}e(s)<M/2.
\]
Choose \(n\) sufficiently large that \(s_R+nP-\delta\ge S\), and that \(I_n\) lies in the domain of \(U\). Then for every \(s\in I_n\),
\[
\|U(s)\|_{L^3(B_R)}
\ge \|W(s)\|_{L^3(B_R)}
 -\|U(s)-W(s)\|_{L^3(B_R)}
>M.
\]
The critical similarity scaling gives
\[
\|u(t)\|_{L^3(B_{R\sqrt{T-t}}(x_0))}
=\|U(-\log(T-t))\|_{L^3(B_R)}.
\]
The interval \(I_n=[a_n,b_n]\) maps to the physical-time interval
\[
J_n=[T-e^{-a_n},\ T-e^{-b_n}],
\]
whose length is
\[
|J_n|=e^{-a_n}(1-e^{-2\delta})>0.
\]
These intervals are pairwise disjoint, have positive measure, and approach \(T\) as \(n\to\infty\). On each sufficiently late \(J_n\), the global \(L^3\) norm exceeds \(M\) almost everywhere. Since \(M\) was arbitrary, the essential-supremum divergence follows. \(\square\)

## 3. Quantifier order and why no rate is needed

The choices are
\[
M\longrightarrow R(M)\longrightarrow\delta(R,M)
\longrightarrow S(R,M)\longrightarrow n(R,M).
\]
The convergence assumption supplies \(S\) only after \(R\) is fixed. No uniformity in \(R\) is required. This is why an arbitrary rate tending to zero suffices, while a simultaneous limit \(R=R(n)\to\infty\) would require a quantitative rate and a new estimate.

Equivalently, the exact abstract tracking requirement is
\[
\lim_{s\to\infty}|B_R|^{1/6}
\|U(s)-W(s)\|_{L^6}=0
\quad\text{for each fixed finite }R.
\]
The global \(L^6\)-convergence is a convenient sufficient condition, not a logically minimal one.

## 4. Scope and remaining gaps

This result weakens one perturbative hypothesis in the previous conditional implication. It does not establish:

- existence of a nonzero profile with the logarithmic local \(L^3\) lower bound;
- existence of a physical Navier--Stokes solution tracking that profile;
- convergence of the tracking error for any constructed solution;
- smooth finite-energy initial data producing such a solution;
- compatibility with pressure, energy, interface, or certificate constraints.

In particular, it does not prove unforced Navier--Stokes blow-up. It says that if a proposed construction supplies the stated profile and merely vanishing global \(L^6\) tracking error, then the physical solution has unbounded essential-supremum \(L^3\) norm.

## 5. Reproducibility

Run:
\`\`\`sh
python3 research/check_dss_l3_transfer_vanishing_error.py
\`\`\`

The checker validates exact rational exponents, the fixed-radius/late-shift quantifier order, integer period-shift selection from an abstract convergence threshold, and the positive physical-time interval formula's algebraic factors. It does not certify the analytic convergence hypothesis, profile, or PDE solution.
