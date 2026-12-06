# Quantitative phase-measure versus L3-growth frontier for DSS tails

**Date:** 2026-12-06  
**Status:** conditional sharpening of the fixed-phase subsequence theorem; not a profile construction or blow-up theorem.

## Hypotheses

Assume the period-averaged tail lower bound, pointwise critical upper tail, DSS recurrence and exponential L6 tracking used in `DSS_FIXED_PHASE_SUBSEQUENCE_L3_GROWTH_20261206.md`. Thus for
[
R_n=R_*e^{anP},quad 0<a<2kappa,quad
g_n(s)=rac{1}{anP}int_{R_*<|y|<R_n}|W(s,y)|^3dy,
]
we have (0le g_nle M=4pi C_W^3) and (int_0^P g_n(s)dsge K).

Set (h(s)=limsup_n g_n(s)). Reverse Fatou gives (int_0^P h(s)dsge K).

## Theorem: full phase-growth frontier

For every threshold parameter (0<	heta<1), define
[
S_	heta={sin[0,P]:h(s)ge 	heta K/P}.
]
Then
[
oxed{|S_	heta|ge (1-	heta)K/M.}
]
For every (sin S_	heta), there are infinitely many n=n_j(s) such that, after transfer to the physical solution under the stated exponential L6 tracking,
[
oxed{
limsup_{n	oinfty}n^{-1/3}
|U(s+nP)|_{L^3(A_n)}
ge (	heta K a)^{1/3}.
}
]
Here (A_n={R_*<|y|<R_n}). The same lower bound holds for the corresponding physical L3 norm because Navier-Stokes scaling preserves L3.

### Proof

On the complement of S_theta, h<theta K/P, and everywhere h<=M. Hence
[
Kleint_0^P h(s)ds
le 	heta K+M|S_	heta|,
]
which proves the measure bound.

For s in S_theta, the limsup definition supplies infinitely many n with
[
g_n(s)ge 	heta K/P.
]
Since (log(R_n/R_*)=anP), this gives
[
|W(s+nP)|_{L^3(A_n)}^3
ge 	heta K a n
]
along that subsequence. The profile-to-solution L3 error is bounded by
(C e^{-(kappa-a/2)nP}), uniformly for s in [0,P], and therefore vanishes after division by (n^{1/3}). Taking the limsup proves the physical lower bound.

## Optimal balanced threshold

The product of the guaranteed phase measure and the cube of the guaranteed normalized L3 growth is bounded below by
[
|S_	heta|
left((	heta K a)^{1/3}ight)^3
ge rac{	heta(1-	heta)K^2a}{M}.
]
The right-hand side is maximized uniquely at (	heta=1/2), giving
[
oxed{max_{	hetain(0,1)}
rac{	heta(1-	heta)K^2a}{M}
=rac{K^2a}{4M}.}
]
Thus the half-threshold in the preceding fixed-phase theorem is the optimal balanced choice for this measure-times-growth objective. Other theta values trade a larger phase set against a larger subsequential growth coefficient.

## Limitations

The result is conditional on the profile tail, period-averaged L3 lower bound, DSS recurrence and exponential L6 tracking. It proves a positive-measure set of phases with subsequential growth, not growth at every phase or at every sufficiently late time. It does not validate a numerical profile certificate or establish blow-up independently.

## Exact checker

Run:
`python3 research/check_dss_phase_growth_tradeoff_20261206.py`

The checker uses exact Fraction arithmetic for the threshold, phase-measure and growth constants, and verifies the unique balanced optimum. It is a constant regression test; the measure argument and PDE transfer are proved analytically above.
