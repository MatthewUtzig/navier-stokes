# Independent exact-rational audit: positive-trace time-set transfer

**Date:** 2026-12-05
**Parent:** master Navier–Stokes research branch; weak-DSS positive-trace refinement.
**Status:** conditional measure estimate; this note verifies the phase-to-physical-time bookkeeping, not the profile existence or certificate.

## Setup

Assume a weak discretely self-similar profile (W(s,y)), period (P>0), and a positive-trace estimate
[
\int_0^P\int_{B_R}|W(s,y)|^3\,dy\,ds\ge c_1\log R
]
for sufficiently large (R), with (c_1>0). Assume also
[
\sup_{s\in[0,P]}\|W(s)\|_{L^6(\mathbb R^3)}\le M_6.
]
Writing (h_R(s)=\int_{B_R}|W(s)|^3), Hölder gives
[
h_R(s)\le |B_R|^{1/2}M_6^3=C_6R^{3/2},\qquad C_6=|B_1|^{1/2}M_6^3.
]
Set (\alpha_R=(c_1/(2P))\log R) and (E_R=\{s:h_R(s)>\alpha_R\}). Then
[
c_1\log R\le \alpha_RP+C_6R^{3/2}|E_R|
]
and therefore
[
|E_R|\ge \frac{c_1}{2C_6}\frac{\log R}{R^{3/2}}.
]
No continuity of (h_R) is needed for this measure estimate; measurability suffices.

## Physical-time map and exact bounds

For fixed (A,T>0), define
[
n_R=\left\lceil\frac2P\log\frac{R\sqrt T}{A}\right\rceil,
\qquad t_R(s)=T-Te^{-(s+n_RP)}.
]
Take (R\sqrt T>A), so (n_R\ge0). Put (q=A^2/(TR^2)\in(0,1)) and (\rho=e^{-P}\in(0,1)). The ceiling property gives
[
\rho q<e^{-n_RP}\le q.
]
For (s\in[0,P]), (\rho\le e^{-s}\le1). Hence
[
\rho^2\frac{A^2}{R^2}
\le t_R'(s)=Te^{-(s+n_RP)}
\le\frac{A^2}{R^2}.
]
Also
[
\rho^2\frac{A^2}{R^2}
\le T-t_R(s)\le\frac{A^2}{R^2}.
]
Thus (F_R=t_R(E_R)) lies in the terminal parabolic time annulus
[
[T-A^2/R^2,\ T-\rho^2A^2/R^2]
]
(the order of endpoints is increasing), and monotonicity plus change of variables gives
[
|F_R|=\int_{E_R}t_R'(s)\,ds
\ge \rho^2A^2\frac{c_1}{2C_6}\frac{\log R}{R^{7/2}}.
]

Under the exact DSS reconstruction
[
u(t,x)=(T-t)^{-1/2}W\!\left(-\log\frac{T-t}{T},\frac{x}{\sqrt{T-t}}\right)
]
with the corresponding period convention, the physical ball (B_A) maps to a profile ball of radius (A/\sqrt{T-t_R(s)}\ge R). The cubic velocity integral is scale invariant in dimension three:
[
\int_{B_A}|u(t_R(s),x)|^3dx
=\int_{B_{A/\sqrt{T-t_R(s)}}}|W(s+n_RP,y)|^3dy
\ge h_R(s)>\alpha_R.
]
Consequently, for every sufficiently large (R), the conditional conclusion is a measurable time set (F_R) with
[
|F_R|\ge c_A\frac{\log R}{R^{7/2}},
\qquad
\int_{B_A}|u(t,x)|^3dx>\frac{c_1}{2P}\log R
\quad(t\in F_R),
]
where (c_A=\rho^2A^2c_1/(2C_6)).

## Audit findings and limitations

1. The phase-set exponent (R^{-3/2}\log R) follows from the (L^6) slice cap and the (L^3) trace lower bound.
2. The physical-time Jacobian contributes a further (R^{-2}), giving (R^{-7/2}\log R).
3. The factor (e^{-2P}) in the Jacobian lower bound is required: one factor comes from the ceiling slack in (n_R), and one from (s\in[0,P]).
4. The image time annulus is ([T-A^2/R^2,T-e^{-2P}A^2/R^2]). This is a terminal window of thickness (A^2(1-e^{-2P})R^{-2}).
5. This is a distribution-in-time lower bound, not a pointwise blow-up rate and not a proof that the positive-trace profile exists.
6. The result remains conditional on the weak-DSS profile predicate, positive trace, exact DSS reconstruction, and the assumed uniform (L^6) slice bound. It does not verify the Alpöge–Buckmaster numerical certificate, pressure conditions, Lean correspondence, or smooth-data transfer.

## Reproduction

Run:
`python3 research/check_dss_positive_trace_time_measure.py`

The companion uses exact rational arithmetic for all algebraic inequalities after treating (\rho=e^{-P}\) as a symbolic rational parameter in ((0,1)). It is an exponent/constant regression only, not a PDE proof.
