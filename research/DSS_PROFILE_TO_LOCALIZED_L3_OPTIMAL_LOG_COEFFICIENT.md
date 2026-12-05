# Optimized phase-aligned annular delay for the critical-L3 blow-up transfer

**Date:** 2026-12-05
**Status:** conditional analytic improvement; no new profile-existence or certificate result.
**Depends on:** DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md and DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md.

## 1. Result

The finite-codimension stability estimate in Alpöge–Buckmaster Theorem 1.1 gives, for each fixed
\(0<\kappa<1/4\),
\[
\|\nabla_y(U(s)-W(s))\|_{L^2(\mathbb R^3)}
\le C_{\rm stab}e^{-\kappa s}.
\]
Sobolev and Hölder on the expanding annulus
\[
A_n=\{y:R_*<|y|<R_*e^n\}
\]
give
\[
\|U(s)-W(s)\|_{L^3(A_n)}
\le C_{\rm ann}e^{n/2-\kappa s},
\]
where \(C_{\rm ann}\) is fixed once \(\kappa\), the stability constant, and \(R_*\) are fixed.

The earlier transfer selected \(s_j\) of order \(n_j/\kappa\). That is sufficient, but stronger than necessary. To make the annular error bounded, it is enough to impose
\[
\kappa s_j\ge \frac{n_j}{2}+O(1).
\]
Phase-aligning at this earliest asymptotic time improves the conditional logarithmic coefficient by a factor of two:

\[
\boxed{
\limsup_{t\uparrow1}
\frac{\|u(t)\|_{L^3(\mathbb R^3)}^3}
{\log(1/(1-t))}
\ge \frac{b_3}{2}
=
\frac{L_{\rm trace}^{3/2}}
{8\sqrt{2\pi}\,P^{3/2}}.
}
\]

This is a sharper conditional consequence of the proposed DSS profile and stability theorem. It does not establish either hypothesis.

## 2. Hypotheses

Assume:

1. A smooth backward discretely self-similar profile \(W\) has period \(P>0\), with
   \(W(s+P,y)=QW(s,Q^{-1}y)\) for a fixed \(Q\in O(3)\).
2. The positive-measure phase-tail theorem supplies \(b_3>0\), and for every
   \(0<\alpha<b_3\) there is a phase \(s_*\) and an increasing sequence of integers
   \(n_j\to\infty\) such that
   \[
   \int_{A_{n_j}}|W(s_*,y)|^3\,dy\ge\alpha n_j.
   \]
3. The finite-energy solution \(u\) from the claimed stability construction satisfies
   \[
   \|\nabla_y(U(s)-W(s))\|_2\le C_{\rm stab}e^{-\kappa s}
   \quad\text{for every }s\ge s_0,
   \qquad 0<\kappa<1/4.
   \]
4. The similarity variables are normalized by
   \(s=\log(1/(1-t))\), \(t=1-e^{-s}\), and
   \(\|u(t)\|_{L^3_x}=\|U(s)\|_{L^3_y}\).

The phase-tail hypothesis is supplied conditionally by
DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md; it is not a consequence of the stability estimate.

## 3. Annular error and the optimal delay

Homogeneous Sobolev gives
\[
\|U(s)-W(s)\|_6
\le C_{\rm Sob}C_{\rm stab}e^{-\kappa s}.
\]
Since
\[
|A_n|\le \frac{4\pi}{3}R_*^3e^{3n},
\]
Hölder yields
\[
\begin{aligned}
\|U(s)-W(s)\|_{L^3(A_n)}
&\le |A_n|^{1/6}\|U(s)-W(s)\|_6\\
&\le C_{\rm ann}e^{n/2-\kappa s},
\end{aligned}
\]
with
\[
C_{\rm ann}
=C_{\rm Sob}C_{\rm stab}
\left(\frac{4\pi}{3}\right)^{1/6}R_*^{1/2}.
\]

For fixed \(\kappa\), \(C_{\rm ann}\) is independent of \(n\). Choose a constant
\(m_\kappa>0\) such that
\[
C_{\rm ann}e^{-m_\kappa}\le e^{-1}.
\]
For example, if \(C_{\rm ann}>0\), take
\[
m_\kappa=1+\max(0,\log C_{\rm ann}).
\]
If \(C_{\rm ann}=0\), take \(m_\kappa=1\).

It is therefore sufficient to choose similarity times satisfying
\[
\kappa s\ge \frac n2+m_\kappa.
\]
The annular error is then at most \(e^{-1}\), which is \(o(n^{1/3})\) relative to the profile's \(L^3\)-norm lower bound.

## 4. Period-aligned sequence

For each \(n_j\), define
\[
k_j=
\left\lceil
\frac{(n_j/2+m_\kappa)/\kappa-s_*}{P}
\right\rceil,
\qquad
s_j=s_*+k_jP.
\]
For all sufficiently large \(j\), \(k_j\ge0\), and the ceiling property gives
\[
\frac{n_j/2+m_\kappa}{\kappa}
\le s_j
<
\frac{n_j/2+m_\kappa}{\kappa}+P.
\tag{4.1}
\]
In particular,
\[
C_{\rm ann}e^{n_j/2-\kappa s_j}
\le C_{\rm ann}e^{-m_\kappa}
\le e^{-1}.
\tag{4.2}
\]

Because \(Q\) is orthogonal and \(A_{n_j}\) is radial,
\[
\|W(s_j)\|_{L^3(A_{n_j})}
=\|W(s_*)\|_{L^3(A_{n_j})}
\ge(\alpha n_j)^{1/3}.
\]
The reverse triangle inequality and (4.2) imply
\[
\|U(s_j)\|_{L^3(A_{n_j})}
\ge(\alpha n_j)^{1/3}-e^{-1}.
\]
After passing to a subsequence, the \(s_j\) are strictly increasing and tend to infinity. Set \(t_j=1-e^{-s_j}\). Critical scaling and monotonicity of the spatial norm give
\[
\|u(t_j)\|_{L^3(\mathbb R^3)}
\ge(\alpha n_j)^{1/3}-e^{-1}.
\tag{4.3}
\]

## 5. Logarithmic coefficient

By (4.1),
\[
s_j<
\frac{n_j/2+m_\kappa}{\kappa}+P.
\]
Since \(\log(1/(1-t_j))=s_j\), (4.3) yields
\[
\frac{\|u(t_j)\|_3^3}{\log(1/(1-t_j))}
\ge
\frac{\big((\alpha n_j)^{1/3}-e^{-1}\big)_+^3}
{(n_j/2+m_\kappa)/\kappa+P}.
\]
The numerator divided by \(n_j\) tends to \(\alpha\), while the denominator divided by \(n_j\) tends to \(1/(2\kappa)\). Therefore
\[
\boxed{
\limsup_{t\uparrow1}
\frac{\|u(t)\|_3^3}{\log(1/(1-t))}
\ge 2\alpha\kappa.
}
\tag{5.1}
\]

The constant \(m_\kappa\) may depend on \(\kappa\); it is fixed before \(n_j\to\infty\), so it disappears after division by \(n_j\). The left side of (5.1) is a single extended-real number, independent of \(\alpha\) and \(\kappa\). Taking the supremum over the open ranges
\(0<\alpha<b_3\) and \(0<\kappa<1/4\) gives
\[
\sup_{0<\alpha<b_3,\ 0<\kappa<1/4}2\alpha\kappa
=\frac{b_3}{2}.
\]
No endpoint value of \(\alpha\) or \(\kappa\) is used.

From the trace-to-tail constants,
\[
b_3=\frac{L_{\rm trace}^{3/2}}
{4\sqrt{2\pi}\,P^{3/2}},
\]
which gives the displayed coefficient \(L_{\rm trace}^{3/2}/(8\sqrt{2\pi}P^{3/2})\).

## 6. What this improves — and what it does not

- The annular Hölder loss is \(e^{n/2}\), not \(e^n\). Matching that loss requires \(s\sim n/(2\kappa)\), not \(n/\kappa\).
- The earlier \(b_3/4\) coefficient is valid but non-optimal for this stated estimate; the optimized phase-aligned delay gives \(b_3/2\).
- The improvement uses only the existing \(\dot H^1\)-to-\(L^6\) stability estimate, finite-annulus Hölder, DSS phase recurrence, and the profile's logarithmic \(L^3\) annular mass.
- It does not improve the stability exponent \(\kappa<1/4\), construct the profile, verify the missing numerical certificate, or prove the profile-to-smooth-data stability theorem independently.
- The conclusion remains conditional on the exact paper hypotheses, the positive phase-tail theorem, and the validity of the finite-codimension stability construction.
- This is a quantitative critical-norm consequence, not a new proof of the Clay problem.

## 7. Reproducibility

check_dss_profile_to_localized_l3_optimal_log_coefficient.py checks the period-ceiling inequalities, the annular error exponent, the limiting factor \(2\kappa\), the open-parameter supremum \(b_3/2\), and the explicit trace-constant algebra. It does not check the PDE stability estimate or the numerical profile certificate.
