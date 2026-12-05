# Positive-measure-time transfer of critical-L3 blowup

**Date:** 2026-12-05  
**Status:** conditional analytic corollary; strengthens a sequence-only transfer to essential unboundedness on every terminal time interval.  
**Depends on:** `DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md`, `DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md`, and the finite-codimension stability estimate in Alpöge–Buckmaster, Theorem 1.1.

## 1. Why a second transfer statement is needed

A sequence (t_j\uparrow T) with \(\|u(t_j)\|_3\to\infty\) does not, by itself, prove that \(\|u(t)\|_3\) is essentially unbounded in time: a sequence can have measure zero.

The Escauriaza–Seregin–Šverák continuation criterion is an \(L^\infty_tL^3_x\) criterion. To use it directly, the transfer should produce arbitrarily large \(L^3_x\) values on positive-measure time sets arbitrarily close to \(T\).

The positive-measure phase-tail theorem supplies exactly the input needed for a finite-block selection argument.

## 2. Hypotheses and notation

Normalize the terminal time to \(T=1\), and use
\[
s=\log\frac1{1-t},\qquad
y=\frac{x}{\sqrt{1-t}},\qquad
u(t,x)=(1-t)^{-1/2}U(s,y).
\]
Then
\[
\|u(t)\|_{L^3_x}=\|U(s)\|_{L^3_y}.
\]

Let \(W\) be a backward DSS profile of period \(P>0\), with
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad Q\in O(3).
\]
For fixed \(R_*>0\), set
\[
A_n=\{R_*<|y|<R_*e^n\},\qquad
g_n(\theta)=\frac1n\int_{A_n}|W(\theta,y)|^3\,dy.
\]

Fix \(0<\alpha<b_3\). The positive-measure phase theorem gives
\[
E_\alpha=\left\{\theta\in[0,P):
\limsup_{n\to\infty}g_n(\theta)>\alpha\right\},
\qquad
|E_\alpha|=\delta_\alpha P>0,
\]
with the quantitative lower bound
\[
\delta_\alpha\ge
\frac{b_3-\alpha}{C_U-\alpha}.
\tag{2.1}
\]
For every \(\theta\in E_\alpha\), infinitely many integers \(n\) satisfy
\[
\int_{A_n}|W(\theta,y)|^3\,dy>\alpha n.
\tag{2.2}
\]

Assume the finite-energy solution satisfies, for some fixed \(0<\kappa<1/4\),
\[
\|\nabla_y(U(s)-W(s))\|_2
\le C_{\rm stab}e^{-\kappa s},
\qquad s\ge s_0.
\]
As in the annular transfer estimate,
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s}.
\tag{2.3}
\]
Fix \(m_\kappa>0\) with
\[
C_{\rm ann}e^{-m_\kappa}\le e^{-1}.
\tag{2.4}
\]

## 3. Finite-block phase selection

For each integer \(n\ge1\), define the measurable set
\[
G_n=\{\theta\in[0,P):g_n(\theta)>\alpha\}.
\]
Since every \(\theta\in E_\alpha\) belongs to infinitely many \(G_n\), for every integer \(N\ge1\),
\[
E_\alpha\subseteq\bigcup_{n\ge N}G_n.
\tag{3.1}
\]
The finite unions \(F_{N,M}=\bigcup_{n=N}^{M}G_n\) increase to the right-hand side as \(M\to\infty\). Continuity of measure from below therefore gives a finite integer \(M_N\ge N\) such that
\[
F_N:=F_{N,M_N},\qquad
|F_N|\ge\frac12|E_\alpha|
=\frac12\delta_\alpha P.
\tag{3.2}
\]

For every \(\theta\in F_N\), choose one index \(n_N(\theta)\in[N,M_N]\) with \(\theta\in G_{n_N(\theta)}\). No uniform bound on \(M_N/N\) is asserted or needed.

Choose one integer period shift for the entire block:
\[
k_N=
\left\lceil
\frac{(M_N/2+m_\kappa)/\kappa}{P}
\right\rceil.
\tag{3.3}
\]
For \(\theta\in F_N\), put \(s=\theta+k_NP\). Since \(0\le\theta<P\),
\[
\kappa s\ge\kappa k_NP
\ge M_N/2+m_\kappa.
\tag{3.4}
\]
Also \(s\in[k_NP,(k_N+1)P)\).

## 4. Transfer on the whole positive-measure phase block

Fix \(\theta\in F_N\) and abbreviate \(n=n_N(\theta)\). By construction,
\[
N\le n\le M_N,
\qquad
\|W(\theta)\|_{L^3(A_n)}>(\alpha n)^{1/3}.
\]
DSS recurrence up to the orthogonal map \(Q^{k_N}\) preserves the radial annulus and its \(L^3\) norm:
\[
\|W(\theta+k_NP)\|_{L^3(A_n)}
=\|W(\theta)\|_{L^3(A_n)}.
\]
Using (2.3), (3.4), and (2.4),
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_n)}
&\le C_{\rm ann}e^{n/2-\kappa s}\\
&\le C_{\rm ann}e^{M_N/2-\kappa k_NP}\\
&\le C_{\rm ann}e^{-m_\kappa}\\
&\le e^{-1}.
\end{aligned}
\]
The reverse triangle inequality and critical scaling now give
\[
\boxed{
\|u(1-e^{-s})\|_{L^3_x}
\ge (\alpha n)^{1/3}-e^{-1}
\ge (\alpha N)^{1/3}-e^{-1}.
}
\tag{4.1}
\]
This holds for every \(\theta\in F_N\), at its translated similarity time \(s=\theta+k_NP\).

## 5. Positive physical-time measure and essential unboundedness

Define
\[
\Theta_N=F_N+k_NP,
\qquad
\mathcal T_N=\{1-e^{-s}:s\in\Theta_N\}.
\]
Translation preserves measure, so
\[
|\Theta_N|=|F_N|\ge\frac12\delta_\alpha P.
\]
On \([k_NP,(k_N+1)P)\), the derivative of \(t(s)=1-e^{-s}\) is \(e^{-s}\ge e^{-(k_N+1)P}\). Change of variables therefore gives
\[
\boxed{
|\mathcal T_N|
=\int_{\Theta_N}e^{-s}\,ds
\ge\frac12\delta_\alpha P e^{-(k_N+1)P}>0.
}
\tag{5.1}
\]
The set \(\mathcal T_N\) lies in the physical-time period
\[
[1-e^{-k_NP},\ 1-e^{-(k_N+1)P}).
\]
Since \(M_N\ge N\), equation (3.3) implies \(k_N\to\infty\). Thus these positive-measure sets approach \(t=1\).

Meanwhile, the lower bound in (4.1) tends to infinity as \(N\to\infty\). For any \(t_0<1\), choose \(N\) large enough that \(1-e^{-k_NP}>t_0\). Then \(\mathcal T_N\subset(t_0,1)\), it has positive measure, and
\[
\|u(t)\|_{L^3_x}
\ge (\alpha N)^{1/3}-e^{-1}
\qquad\text{for every }t\in\mathcal T_N.
\]
Letting \(N\to\infty\) proves
\[
\boxed{
\operatorname*{ess\,sup}_{t\in(t_0,1)}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty
\qquad\text{for every }t_0<1.
}
\tag{5.2}
\]

Consequently, under the suitable finite-energy solution hypotheses needed for the endpoint continuation criterion, this conditional construction cannot have a smooth continuation through \(t=1\).

## 6. Scope and quantitative limitation

This strengthens the fixed-phase sequence result: the localized finite-energy solution has arbitrarily large critical \(L^3\) norm on positive-measure time sets in every terminal time neighborhood, not merely at a null sequence of times.

The argument does **not** give a universal logarithmic coefficient for these positive-measure time sets. The finite-block endpoint \(M_N\) may grow much faster than \(N\). The separate fixed-phase argument in `DSS_PROFILE_TO_LOCALIZED_L3_OPTIMAL_LOG_COEFFICIENT.md` still gives the conditional sequence coefficient \(b_3/2\).

This theorem remains conditional on:

1. Existence of the exact DSS profile and its positive phase-tail theorem.
2. The finite-codimension global \(\dot H^1\) tracking estimate.
3. The profile regularity and suitability hypotheses needed to apply the endpoint criterion.

It does not verify the missing numerical certificate, the claimed profile, or the stability theorem. It is a transfer improvement, not an independent Navier–Stokes blowup construction.

## 7. Reproducibility

`check_dss_profile_to_localized_l3_essential_unboundedness.py` checks the exact period-ceiling inequalities, the uniform annular error exponent, positive finite-block measure algebra, growth of the lower bound, and the fact that no fixed logarithmic coefficient follows without control of \(M_N/N\). It does not verify the measurable-set selection or any PDE hypothesis.
