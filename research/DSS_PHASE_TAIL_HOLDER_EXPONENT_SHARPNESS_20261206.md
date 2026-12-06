# Sharpness of the Hilbert-valued Hölder phase-tail exponent

Date: 2026-12-06

Status: sharpness construction for a functional-analytic lemma; not a Navier--Stokes solution or blow-up construction.

## The bound being tested

Let H be a Hilbert space, Q_R contractions, and
\[
\|G(t)-G(s)\|_H\le L|t-s|^\alpha,\quad 0<\alpha\le1.
\]
For p>=1, set
\[
E_{R,p}=\int_0^P\|Q_RG(t)\|_H^pdt,\qquad
B_R=\sup_t\|Q_RG(t)\|_H.
\]
The phase-tail estimate gives
\[
B_R^p\lesssim E_{R,p}^{p\alpha/(p\alpha+1)}
\]
in the small-tail regime, with constants depending on p, alpha, L and P.

## Sharpness theorem

The exponent p alpha/(p alpha+1) cannot be increased using only a uniform C^alpha([0,P];H) bound and the integrated tail E_{R,p}->0. This remains true when H=L^2(R^3;R^3), every spatial time-slice is smooth and divergence-free, and the Q_R are ordinary spatial-tail projections.

## Construction

Choose a nonzero compactly supported smooth divergence-free vector field psi on R^3, normalized by ||psi||_2=1. Let x_n=4^n e_1 and b_n=epsilon 2^{-n}. Choose disjoint time intervals I_n=(s_n,s_n+delta_n) accumulating only at P, where
\[
\delta_n=c (b_n/L)^{1/\alpha}
\]
and c>0 is fixed sufficiently small that the intervals fit in [0,P]. Let phi be a nonzero C_c^infinity(0,1) scalar bump. Define
\[
G(t,y)=b_n\,\phi((t-s_n)/\delta_n)\,\psi(y-x_n)
\quad(t\in I_n),
\]
and G=0 outside the union of the intervals.

Each spatial slice is smooth, compactly supported and divergence-free. At most one pulse is active. The scaling of the time bump gives a uniform C^alpha time modulus. More explicitly, within one interval the seminorm is bounded by
\[
b_n\delta_n^{-\alpha}[\phi]_{C^\alpha}
=c^{-\alpha}L[\phi]_{C^\alpha};
\]
for points in different intervals, use the vanishing of phi near each interval endpoint and the distance to the nearest endpoint. The same estimate holds at the accumulation time P because b_n is proportional to delta_n^alpha.

For R_n chosen between the supports centered at x_{n-1} and x_n, Q_{R_n} retains precisely the pulses with index k>=n (up to the fixed support radius). Thus
\[
B_{R_n}=b_n\|\phi\|_\infty,
\]
and
\[
E_{R_n,p}
=\|\phi\|_p^p\sum_{k\ge n}b_k^p\delta_k
=C_{p,\alpha,L,\phi}\sum_{k\ge n}b_k^{p+1/\alpha}
\asymp b_n^{p+1/\alpha}.
\]
Consequently
\[
B_{R_n}^p\asymp E_{R_n,p}^{p\alpha/(p\alpha+1)}.
\]
This saturates the exponent in the general estimate.

## Interpretation

The quantitative phase-tail exponent is optimal at the level of the stated function-space hypotheses. A stronger exponent requires additional PDE information or stronger temporal/spatial hypotheses; it cannot follow from Hilbert-valued C^alpha continuity and integrated tail decay alone.

This example is not a Navier--Stokes solution: the pulses are prescribed kinematically and do not satisfy the momentum equation. It therefore neither constructs blow-up nor obstructs a profile-specific estimate that uses the full Navier--Stokes dynamics.

## Verification classification

- SHARPNESS: established by the scaling construction above.
- DIVERGENCE-FREE: inherited from the translated compactly supported field psi.
- NAVIER--STOKES: not claimed; the momentum equation is not imposed.
- DSS APPLICATION: warns that the exponent in the conditional tail lemma cannot be improved without additional PDE structure.
