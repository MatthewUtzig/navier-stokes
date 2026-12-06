# Physical-time logarithmic L3 lower rate along DSS phase subsequences

**Date:** 2026-12-06  
**Status:** conditional corollary of the fixed-phase DSS theorem and phase-growth frontier.

## Statement

Assume the hypotheses of `DSS_PHASE_GROWTH_TRADEOFF_20261206.md`. For any (0<	heta<1), there is a phase set (S_	heta) with
[
|S_	heta|ge (1-	heta)K/M.
]
For every (sin S_	heta), there is an infinite subsequence (n_j(s)) such that the physical solution at
[
t_n(s)=T-e^{-(s+nP)}
]
satisfies
[
oxed{
limsup_{j	oinfty}
rac{|u(t_{n_j(s)})|_{L^3(mathbb R^3)}^3}
{log(1/(T-t_{n_j(s)}))}
ge rac{	heta K a}{P}.
}
]

## Derivation

The profile and physical-solution comparison gives, along the subsequence,
[
|u(t_n(s))|_{L^3} ge
(	heta K a n)^{1/3}-C e^{-(kappa-a/2)nP}.
]
The error tends to zero, whereas the leading term grows like (n^{1/3}). Therefore
[
limsup_{j	oinfty}rac{|u(t_{n_j(s)})|_{L^3}^3}{n_j}
ge 	heta K a.
]
Since
[
lograc1{T-t_n(s)}=s+nP,qquad
rac{n}{s+nP}longrightarrowrac1P,
]
the stated physical-time logarithmic rate follows.

The result is a lower bound along a phase-dependent sequence of times, not a pointwise lower bound for all times. It does not establish the profile, the stability estimate, or finite-time blow-up independently.

## Exact checker

Run:
`python3 research/check_dss_physical_time_l3_rate_20261206.py`

The checker verifies the rational time-change factor, the (	heta)-dependent coefficient, and the asymptotic (n/(s+nP)	o1/P) for representative exact rational periods and phases. The limiting statement is elementary and is proved above.
