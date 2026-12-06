# Dyadic-shell phase persistence from a positive DSS energy tail

**Date:** 2026-12-06  
**Status:** conditional quantitative lemma for the strong relative-periodic profile class.  
**Parent:** `DSS_ZERO_TRACE_GLOBAL_ENERGY_ODE.md` and `DSS_PROFILE_NONFINITE_ENERGY_TRACKING_OBSTRUCTION_20261206.md`.

## 1. Hypotheses

Assume relative periodicity
[
W(s+P,y)=QW(s,Q^Ty),qquad Qin O(3),quad P>0,
]
the pointwise velocity tail
[
|W(s,y)|le C_0(1+|y|)^{-1},
	ag{1}
]
and the corrected radial finite-part law
[
E(R):=int_0^Pint_{B_R}|W(s,y)|^2,dy,ds
=LR+4
u G_infty+O(R^{-1}),qquad L>0.
	ag{2}
]
The constants (P,L,C_0) are fixed.

## 2. Dyadic shell energy

For (Rge1), let
[
A_R={y:R<|y|<2R},qquad
m_R(s)=int_{A_R}|W(s,y)|^2,dy.
]
Subtracting (2) at (2R) and (R), the constant finite-part term cancels:
[
int_0^P m_R(s),ds
=E(2R)-E(R)
=LR+O(R^{-1}).
	ag{3}
]
Hence there exists (R_0) such that
[
int_0^P m_R(s),dsge rac L2R
qquad(Rge R_0).
	ag{4}
]

The pointwise envelope (1) gives a phase-uniform shell upper bound:
[
egin{aligned}
m_R(s)
&le4pi C_0^2int_R^{2R}rac{r^2}{(1+r)^2},dr\
&le4pi C_0^2R=:C_2R.
end{aligned}
	ag{5}
]

## 3. Uniform positive-measure phase set

Define
[
mathcal E_R=
left{sin[0,P):
m_R(s)>rac{L}{4P}Right}.
	ag{6}
]
Splitting the integral in (4) over (mathcal E_R) and its complement yields
[
rac L2R
le rac L4R+C_2R|mathcal E_R|.
]
Therefore
[
oxed{
|mathcal E_R|ge
delta_2:=rac{L}{16pi C_0^2}>0
qquad(Rge R_0).
}
	ag{7}
]
The lower bound is independent of the dyadic radius. Since the annulus is rotation-invariant and (W) is relative-periodic, the same phase set recurs in every period.

Thus a positive (L) tail is not merely an averaged radial divergence: at every sufficiently large dyadic scale, a phase set of uniformly positive measure carries at least (LR/(4P)) of shell (L^2) energy.

## 4. Consequence for finite-energy tracking

The exact profile has persistent energy on arbitrarily remote dyadic shells. Consequently no argument may replace the physical finite-energy solution by the profile globally or assume that the far-field discrepancy is negligible uniformly over all scales.

This is compatible with fixed-ball local tracking: for each fixed (R), the profile can be approximated on (B_R) while the finite-energy physical solution departs from it farther out. The estimate (7) identifies a quantitative scale-by-scale constraint on that transition region.

The lemma does not by itself contradict local tracking or a stable-manifold construction. A useful next step is to combine (7) with any proposed moving-radius estimate for the physical-profile error and determine whether the transition radius can outrun the dyadic energy shells.

## 5. Scope

This result assumes (2); it does not prove the radial finite-part identity, construct a profile, or establish finite-energy stable-manifold tracking. It is an exact consequence of the positive linear energy coefficient, the (r^{-1}) envelope, and relative periodicity.
