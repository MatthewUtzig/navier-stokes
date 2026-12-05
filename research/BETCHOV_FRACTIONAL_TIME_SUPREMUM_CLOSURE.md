# Fractional Betchov bound: time-supremum closure

**Date:** 2026-12-05  
**Status:** conditional necessary profile obstruction; exact scalar optimization recorded.  
**Parent:** BETCHOV_FRACTIONAL_SOBOLEV_ENSTROPHY_FLOOR_20261205.md  
**Scope:** smooth, decaying, unforced similarity-periodic profiles on R^3 satisfying the period-averaged vorticity-enstrophy identity. This is not a profile construction or blow-up theorem.

## 1. Improved nonlinear estimate
The parent note establishes, at every similarity time s,
[
|N_{m adv}(W(s))|
le C_f X(s)^{3/2}Y(s)^{3/2},quad
C_f=rac{1}{3sqrt6pi},
]
where X=||grad W||_2 and Y=||Delta W||_2. This improves the previous explicit coefficient C_old=2/(3^(9/4) pi).

Assume the period-averaged enstrophy identity
[

u A+rac14B
=overline{int Omegacdot SOmega}
=-overline{N_{m adv}(W)},
quad
A=overline{Y^2}>0,quad B=overline{X^2}>0.
]
Then
[

u A+rac14B
le C_f,overline{X^{3/2}Y^{3/2}}.
]

## 2. Asymmetric time-supremum closure
Let X_* = ess sup_s X(s), Y_* = ess sup_s Y(s). Hölder gives both
[
overline{X^{3/2}Y^{3/2}}
le X_* B^{1/4}A^{3/4},
qquad
overline{X^{3/2}Y^{3/2}}
le Y_* A^{1/4}B^{3/4}.
]
Writing r=A/B, we obtain
[
X_*ge C_f^{-1}left(
u r^{1/4}+rac14r^{-3/4}ight),
quad
Y_*ge C_f^{-1}left(
u r^{3/4}+rac14r^{-1/4}ight).
]

The first scalar expression is minimized at r=3/(4 nu); the second at r=1/(12 nu). Therefore
[
oxed{X_*ge rac{12}{3^{1/4}}pi
u^{3/4}},
qquad
oxed{Y_*ge rac{6}{3^{1/4}}pi
u^{1/4}}.
]
These are full-period essential-supremum bounds, not sampled-time estimates.

Multiplying the two inequalities before optimizing gives
[
X_*Y_*
ge C_f^{-2}left(
u^2r+rac
u2+rac1{16r}ight)
ge oxed{54pi^2
u}.
]
The last inequality uses AM-GM: nu^2 r + 1/(16r) >= nu/2. Equality in the scalar AM-GM step is at r=1/(4nu); this is not a claim of equality for a Navier–Stokes profile.

## 3. Exact improvement over prior closure
The prior Betchov strain-only time-supremum closure used C_old=2/(3^(9/4)pi), giving:
- X_* >= 3 sqrt(6) pi nu^(3/4);
- Y_* >= (3 sqrt(6)/2) pi nu^(1/4);
- X_*Y_* >= (81 sqrt(3)/4) pi^2 nu.

Replacing C_old by C_f sharpens each individual floor by the amplitude factor
[
rac{C_{m old}}{C_f}=rac{2sqrt2}{3^{3/4}},
]
whose square is 8/(3sqrt(3)). The joint product floor improves by the factor 8/(3sqrt(3)) as well:
[
rac{54}{81sqrt3/4}=rac{8}{3sqrt3}.
]
This time-averaged closure uses the same whole-space smoothness/decay and period-identity assumptions as the parent result. It is not an independent PDE identity; it is a stronger consequence of the parent fractional-Sobolev nonlinear estimate.

## 4. Reproducibility and limitations
Run:
    python3 -B -W error research/check_betchov_fractional_time_supremum.py
The checker verifies exact rational coefficient ratios, the two optimizer locations, and the product AM-GM identity. It does not prove the analytic Betchov identity, fractional Sobolev inequality, or profile hypotheses.

The result only excludes a proposed profile if certified upper bounds contradict one of these necessary lower bounds. It does not establish profile existence, perturbative stability, smooth finite-energy initial data, or finite-time blow-up.
