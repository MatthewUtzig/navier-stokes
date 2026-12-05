# Minimal contamination threshold for DSS critical-L3 transfer

**Date:** 2026-12-05
**Parent:** `DSS_L3_TRANSFER_SLIDING_WINDOW_MEASURE.md`
**Status:** conditional sharpening of the transfer hypothesis.

## Statement

The sliding-window convergence-in-measure hypothesis is sufficient but stronger than the proof needs. Fix M>0. Choose a finite radius R_M and a profile phase interval I_M of length ell_M>0 such that
\[
\|W(s)\|_{L^3(B_{R_M})}>3M/2\quad(s\in I_M).
\]
Set e_M(s)=||U(s)-W(s)||_{L3(B_{R_M})}. It is sufficient that
\[
\boxed{
\limsup_{S\to\infty}\sup_{a\ge S}
|\{s\in[a,a+P]:e_M(s)>M/2\}|<\ell_M.
}
\tag{MC}
\]
No convergence to zero is required. The bad-time set may retain a nonzero asymptotic measure, provided it occupies strictly less than the length of the profile's high-norm phase interval.

## Proof

By (MC), there exist eta>0 and S_0 such that every period window [a,a+P], a>=S_0, has bad-set measure at most ell_M-eta. Choose a late period translate I_M+nP contained in such a window. Its good subset has measure at least eta. On that subset, the triangle inequality gives
\[
||U(s)||_{L^3(B_{R_M})}>3M/2-M/2=M.
\]
The physical similarity-time map t=T-exp(-s) is bi-Lipschitz on each finite translated interval, so this good subset maps to a positive-measure physical-time set. Critical L3 scaling preserves the norm. Since this condition can be imposed for every M, the physical solution has unbounded essential-supremum L3 norm.

## Comparison

- Pointwise vanishing global L6 tracking implies local pointwise L3 convergence on each finite ball.
- Local pointwise L3 convergence implies sliding-window convergence in measure (SW).
- (SW) implies (MC).
- (MC) is the proof-minimal contamination condition for the selected radius and selected high-norm phase interval. It allows persistent tracking error on a nonzero fraction of every late period.

The dependency chain is strict at the level of hypotheses; none of these conditions has been established for a constructed Navier–Stokes solution.

## Limitation

The interval I_M and radius R_M depend on M. Thus (MC) is not one fixed global rate or a uniform-in-R estimate. It is a family of finite-radius, finite-tolerance requirements. This is exactly what the fixed-radius quantifier order permits.
