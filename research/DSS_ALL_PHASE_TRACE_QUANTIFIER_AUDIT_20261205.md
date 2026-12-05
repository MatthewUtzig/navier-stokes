# Audit: phase-averaged DSS trace does not imply an all-phase annulus bound

**Date:** 2026-12-05
**Status:** quantifier correction / proof-obligation isolation
**Scope:** profile-level critical L3 tail arguments.

## 1. Valid averaged estimate

Suppose a smooth DSS profile satisfies, for all sufficiently large radii,
[
int_0^Pint_{partial B_R}|W(s,y)|^2,dS,dsge L_0>0,
]
and
[
|W(s,y)|le C_W(1+|y|)^{-1}
]
uniformly in phase. Hölder on ([0,P]	imes S^2), followed by radial integration, gives
[
int_0^Pint_{R_*<|y|<R}|W(s,y)|^3,dy,ds
ge clog(R/R_*).
]
The Type-I bound gives the phasewise upper estimate
[
int_{R_*<|y|<R}|W(s,y)|^3,dy
le Clog(R/R_*).
]
For (R_n=R_*e^n), set (g_n(s)=n^{-1}int_{R_*<|y|<R_n}|W(s,y)|^3dy). Then (0le g_nle C) and the phase mean of (g_n) is bounded below. Reverse Fatou implies that a positive-measure set of phases has positive limsup logarithmic tail growth. This is a valid positive-measure phase conclusion.

## 2. Why the stronger all-phase claim needs a new premise

The averaged trace estimate controls
[
int_0^P(cdots),ds
]
at each radius. After integrating in radius it still controls a product-space integral in ((s,log R,	heta)). It does not control the radial/log-radius integral for each fixed (s).

In particular, DSS periodicity
[
W(s+P,y)=QW(s,Q^{-1}y)
]
shifts the similarity phase and rotates the angular variable, but it does not dilate (y). It therefore does not, by itself, identify a similarity-phase shift with a log-radius shift.

Thus a step asserting, for every fixed phase (s),
[
int_{eta_0}^{eta_0+P}int_{S^2}
|e^eta W(s,e^eta	heta)|^2,d	heta,deta
ge c_0>0
]
cannot be obtained from the period-averaged spherical trace without an additional identity or estimate. Such a fixed-phase log-shell bound is a separate hypothesis.

## 3. Correct conditional implication

If a separate argument establishes for every phase (s) and all sufficiently large shell indices (n)
[
int_{eta_0+nP}^{eta_0+(n+1)P}int_{S^2}
|e^eta W(s,e^eta	heta)|^2,d	heta,deta
ge c_0,
]
then Hölder on the finite-measure log-shell product gives a uniform positive lower bound on its (L^3) mass. Summing disjoint shells yields logarithmic divergence of the profile's (L^3) norm at every phase. This conditional implication is sound; deriving its premise is the unresolved part.

## 4. Physical-solution transfer remains separate

The positive-measure phase theorem can support a sequential physical (L^3)-unboundedness result if the claimed finite-codimension stability estimate and its profile hypotheses are verified. One selects a good phase and repeats it at later similarity times so the (H^1)-to-(L^3) annular error decays. This does not establish a pointwise-in-time lower bound or all-phase divergence.

## 5. Research action

- Keep the positive-measure phase theorem as the supported unconditional-in-phase conclusion under its stated profile assumptions.
- Mark any all-phase natural-annulus estimate as conditional on a fixed-phase log-shell trace bound.
- Search the primary profile equations for a genuine phase/radius covariance before using that stronger premise.
- Do not use an all-phase transfer lemma to claim a stronger physical blow-up rate until the missing identity is proved.

**Conclusion:** the phase-average-to-positive-measure argument is established at the stated conditional profile level. All-phase divergence is not established by that argument. This audit is not a disproof of the claimed construction and is not a Navier–Stokes blow-up proof.
