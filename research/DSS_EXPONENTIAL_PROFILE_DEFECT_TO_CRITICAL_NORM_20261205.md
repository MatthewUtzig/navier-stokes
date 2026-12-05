# Exponential profile convergence gives an integrable critical-observable defect

**Date:** 2026-12-05
**Status:** conditional quantitative lemma; it supplies a sufficient hypothesis for the asymptotically periodic accumulation theorem, not a PDE stability theorem or blow-up construction.

## Theorem

Let (X,||.||) be a normed space, let a>=1, and let W_per(s), W(s) be strongly measurable X-valued functions on [s0,infinity). Suppose
||W_per(s)|| <= K and ||W(s)|| <= K
for almost every s, and
||W(s)-W_per(s)|| <= C exp(-delta s)
for constants C>=0 and delta>0.

Then the scalar observables
f(s)=||W(s)||^a,  g(s)=||W_per(s)||^a
satisfy
|f(s)-g(s)| <= a K^(a-1) C exp(-delta s)
almost everywhere (with the evident interpretation when K=0), and hence
integral_{s0}^infinity |f(s)-g(s)| ds
<= (a K^(a-1) C/delta) exp(-delta s0).

If g is P-periodic with positive period mass M, the previous asymptotically periodic accumulation theorem therefore gives
integral_{s0}^{s0+NP} f(s) ds = N M + O(1),
with the explicit error bound
(a K^(a-1) C/delta) exp(-delta s0).

## Proof

The reverse triangle inequality gives
| ||W(s)|| - ||W_per(s)|| | <= ||W(s)-W_per(s)||.
For x,y in [0,K], the mean-value theorem gives
|x^a-y^a| <= a K^(a-1)|x-y|.
Combining these estimates yields the pointwise bound. Integrating exp(-delta s) from s0 to infinity gives the stated L1 defect estimate. Apply the preceding theorem.

## Navier–Stokes use

Take X=L^m_y for a velocity or derivative profile, for finite m>=1. For the k-th derivative critical line 2/a_time + d/m = k+1, the physical terminal mixed-norm integral is the unweighted similarity-time integral of ||D_y^k W(s)||_m^a_time. Thus exponential convergence in L^m of D^k W to a nonzero periodic reference profile is a sufficient condition for the physical critical norm to accumulate linearly.

This is a one-way implication. It does not show that the Navier–Stokes PDE supplies exponential convergence, nor that a candidate profile exists. The stability estimate must be proved in the correct derivative norm, uniformly for all sufficiently large similarity times.

## Sharp logical boundary

- Boundedness of both profiles is used to convert norm error to power-observable error.
- Exponential decay is sufficient, not necessary; the prior theorem only requires an L1 observable defect.
- Mere convergence to zero of the profile error is insufficient without an integrable rate.
- A nonzero periodic reference mass is essential for the divergence conclusion.
- This does not contradict a regularity criterion: it proves failure of the finite critical norm for the candidate, not existence of a singular solution.

**Classification:** quantitative profile-error-to-observable lemma; no independent PDE blow-up result.
