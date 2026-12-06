# Fixed-phase subsequence growth from period-averaged critical L3 tails

**Date:** 2026-12-06  
**Status:** conditional strengthening of the period-averaged DSS tail estimate; not a profile-existence or blow-up theorem.

## Setting and hypotheses

Let W(s,y) be smooth and periodic in similarity time with period P>0 up to a fixed orthogonal isometry. For R>=R_*, define
[
f_R(s)^3=int_{R_*<|y|<R}|W(s,y)|^3,dy.
]
Assume the period-averaged lower bound and pointwise critical upper tail
[
int_0^P f_R(s)^3,dsge Klog(R/R_*),
qquad
|W(s,y)|le C_W|y|^{-1}quad (|y|ge R_*),
]
where K>0. The upper tail implies
[
0le f_R(s)^3le Mlog(R/R_*),qquad M=4pi C_W^3.
]

Fix any 0<a<2kappa, where kappa>0 is a similarity-variable stability exponent, and take
[
R_n=R_*e^{a nP},qquad
g_n(s)=rac{f_{R_n}(s)^3}{a nP}.
]
Then 0<=g_n<=M and int_0^P g_n(s)ds>=K for every n.

## Fixed-phase limsup theorem

There exists a measurable set S subset [0,P] satisfying
[
|S|ge rac{K}{2M}>0
]
such that
[
limsup_{n	oinfty}g_n(s)gerac{K}{2P}
qquad(sin S).
]
Equivalently, for every s in one fixed positive-measure phase set, there are infinitely many n=n_j(s) for which
[
|W(s+nP)|_{L^3(A_n)}^3
=|W(s)|_{L^3(A_n)}^3
ge rac{Ka n}{2},
qquad A_n={R_*<|y|<R_n}.
]

### Proof

Since 0<=g_n<=M on the finite-measure interval [0,P], reverse Fatou applies:
[
int_0^Plimsup_{n	oinfty}g_n(s),ds
gelimsup_{n	oinfty}int_0^P g_n(s),ds
ge K.
]
Put h(s)=limsup_n g_n(s) and S={s:h(s)>=K/(2P)}. Since h<=M,
[
Kleint_0^P h(s)ds
le rac K{2P}P+M|S|.
]
Thus |S|>=K/(2M). For s in S, the defining limsup supplies infinitely many indices with g_n(s)>=K/(2P). Multiplying by log(R_n/R_*)=anP gives the stated profile lower bound. Orthogonal DSS recurrence preserves the centered annulus A_n.

## Transfer to a localized physical solution

Suppose the physical solution in similarity variables U obeys
[
|U(sigma)-W(sigma)|_{L^6(mathbb R^3)}
le C_e e^{-kappasigma},qquad sigmagesigma_0.
]
Hölder on A_n and |A_n|<=4pi R_n^3/3 yield
[
|U(s+nP)-W(s+nP)|_{L^3(A_n)}
le C_e(4pi/3)^{1/6}R_*^{1/2}
 e^{-(kappa-a/2)nP}e^{-kappa s}.
]
Because a<2kappa, this error tends to zero uniformly for s in [0,P]. Along the infinitely many indices n_j(s) from the fixed-phase theorem, the profile L3 norm grows like n_j(s)^(1/3), while the comparison error vanishes. Hence, for every s in S,
[
limsup_{n	oinfty}
|U(s+nP)|_{L^3(A_n)}=infty.
]
The physical Navier-Stokes scaling preserves L3, so the corresponding physical solution has unbounded critical L3 norm along a phase-dependent sequence of times approaching T.

## What this strengthens

A period-by-period phase-set argument gives a positive-measure set S_n for each n, but those sets may vary with n. Reverse Fatou upgrades this to one fixed positive-measure set S on which logarithmic profile mass recurs along infinitely many expanding radii. With the exponential L6 tracking hypothesis, the same fixed phases carry physical L3 growth along subsequences.

This does not prove growth at every phase, at every sufficiently late time, or a pointwise-in-time L3 lower bound. It also does not construct W or verify the Alpöge–Buckmaster certificate. The profile tail estimate, DSS recurrence, and physical L6 tracking remain hypotheses to be established from the candidate construction.

## Exact constant checker

Run:
`python3 research/check_dss_fixed_phase_subsequence_l3_growth_20261206.py`

The checker validates the rational phase threshold, positive-measure lower bound, compatibility condition MP>=K, and the strict stability gap 2kappa-a>0. Reverse Fatou and the PDE tracking argument are proved analytically above; finite checks are regression only.
