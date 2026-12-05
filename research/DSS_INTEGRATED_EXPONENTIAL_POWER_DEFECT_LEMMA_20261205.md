# Integrated exponential defect lemma for power observables

**Date:** 2026-12-05  
**Parent branch:** `research/dss-exponential-profile-defect-20261205`  
**Status:** elementary quantitative transfer lemma; not a Navier–Stokes blow-up construction.

## Proposition

Let (X) be a normed space, (u,v:[s_0,\infty)\to X), and suppose
\[
\|u(s)-v(s)\|_X\le C e^{-\delta(s-s_0)},\qquad
\max\{\|u(s)\|_X,\|v(s)\|_X\}\le K
\]
for all (s\ge s_0), where (C,K\ge0) and (\delta>0). For every real (a\ge1),
\[
\left|\|u(s)\|_X^a-\|v(s)\|_X^a\right|
\le aK^{a-1}C e^{-\delta(s-s_0)}.
\]
Consequently,
\[
\boxed{\int_{s_0}^{\infty}
\left|\|u(s)\|_X^a-\|v(s)\|_X^a\right|\,ds
\le \frac{aK^{a-1}C}{\delta}.}
\]

## Proof

The reverse triangle inequality gives
\[
|\|u(s)\|_X-\|v(s)\|_X|\le\|u(s)-v(s)\|_X.
\]
For (x,y\in[0,K]), the mean value theorem applied to (t\mapsto t^a) gives
\[
|x^a-y^a|\le aK^{a-1}|x-y|,
\]
because the derivative (at^{a-1}) is bounded above by (aK^{a-1}) on that interval. Combining these inequalities proves the pointwise estimate. Integration uses
\[
\int_{s_0}^{\infty}e^{-\delta(s-s_0)}\,ds=\delta^{-1}.
\]
All assumptions are explicit; no interchange of limits or integration is needed beyond the stated nonnegative majorant. \(\square\)

## Relevance to similarity-profile work

If (u) is an exact similarity profile and (v) is an approximate/profile reconstruction in a normed space (X), this lemma controls the total log-time discrepancy of the scalar power observable (\|u(s)\|_X^a). It is useful when a profile-to-physical transfer argument needs an integrable error rather than only pointwise convergence.

The bound requires a uniform (X)-norm cap (K). It does not provide that cap, establish the exponential tracking estimate, or show that the observable grows. For a critical Navier–Stokes norm, obtaining the hypotheses from the PDE remains the substantive analytic problem.

## Verification boundary

The companion checker uses exact rational arithmetic for integer powers and rational half-integer powers on inputs whose required roots are rational. It checks the bounded-interval power inequality, the exact prefactor, and the algebraic integration factor (1/\delta). The exponential integral itself is evaluated analytically in the proof above; the rational checker does not numerically certify a transcendental integral.

Run:
```sh
python3 -B research/check_dss_exponential_profile_defect.py
```

**Classification:** proved conditional scalar estimate plus exact-rational regression; not a profile existence result or blow-up theorem.
