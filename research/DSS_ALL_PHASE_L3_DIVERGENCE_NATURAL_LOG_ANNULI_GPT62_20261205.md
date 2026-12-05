# Audit and scope correction: all-phase DSS annulus lower bound

**Date:** 2026-12-05  
**Status:** conditional lemma only; the unconditional all-phase claim is not established by the period-averaged trace hypothesis.  
**Parent:** `DSS_POSITIVE_MEASURE_L3_PHASE_DIVERGENCE.md`.

## 1. What the established trace hypothesis gives

The parent argument assumes
[
S(R)=int_0^Pint_{partial B_R}|W(s,y)|^2,dS,dsge L/2
]
for all sufficiently large (R), together with a uniform Type-I bound
[
|W(s,y)|le C_W(1+|y|)^{-1}.
]
Hölder on the phase-sphere product and radial integration give
[
int_0^Pint_{R_*<|y|<R}|W(s,y)|^3,dy,ds
ge c_3log(R/R_*).
]
The upper bound is phasewise. Reverse Fatou therefore yields a positive-measure set of phases with logarithmically divergent (L^3) tails. This is the conclusion proved in the parent document.

## 2. The missing quantifier in the proposed all-phase strengthening

The stronger statement
[
int_{R_ne^0<|y|<R_ne^{S/2}}|W(s,y)|^3,dyge m_*
quad	ext{for every phase }s	ext{ and every }n
]
does **not** follow from the displayed period-averaged trace bound alone.

The issue is a quantifier/interchange error. The trace hypothesis controls an integral over (s) at each fixed radius. After radial integration it controls an integral over the product of phase and log-radius. It does not give a lower bound on the log-radius integral for each fixed phase. DSS periodicity in (s), by itself, does not identify a shift in (s) with a shift in (log |y|): the relation
[
W(s+P,y)=QW(s,Q^{-1}y)
]
changes the phase but preserves the radius. A separate radial-phase covariance identity would be needed to make that reduction.

Consequently the proposed all-phase annulus note's step asserting a fixed-phase identity such as
[
int_{[0,S/2]	imesmathbb S^2}|F_s(eta,	heta)|^2,deta,d	heta=L/2
]
must be treated as an additional hypothesis unless it is derived from an explicit, correctly stated identity in the profile construction.

## 3. Correct conditional lemma

Let (F_s(eta,	heta)=e^eta W(s,e^eta	heta)). Suppose, in addition to the parent hypotheses, that there are (S>0), (L_{m ann}>0), and (eta_*) such that the **fixed-phase log-shell trace bound**
[
int_{eta_*+nS/2}^{eta_*+(n+1)S/2}
int_{mathbb S^2}|F_s(eta,	heta)|^2,d	heta,deta
ge L_{m ann}
]
holds for every phase (s) and every integer (n) sufficiently large. Then Hölder on the product shell, whose measure is (2pi S), gives
[
int_{eta_*+nS/2}^{eta_*+(n+1)S/2}
int_{mathbb S^2}|F_s|^3,d	heta,deta
ge rac{L_{m ann}^{3/2}}{sqrt{2pi S}}.
]
Because (dy=r^2dr,d	heta) and (F_s=rW), this is exactly a positive lower bound for the physical (L^3) mass of each corresponding annulus, for every phase. Summing disjoint annuli then gives logarithmic growth of the profile's (L^3) norm at every phase.

This conditional implication is valid. The additional fixed-phase trace hypothesis is the key unresolved premise.

## 4. Consequences for the profile-to-physical transfer

The companion file `DSS_ALL_PHASE_LOCALIZED_L3_TRANSFER_GPT62_20261205.md` is a valid conditional transfer argument **if** its all-phase profile lower bound is supplied independently. It is not currently a consequence of the parent positive-measure phase theorem.

The older transfer theorem `DSS_PROFILE_TO_LOCALIZED_L3_BLOWUP_TRANSFER.md` remains the supported route from the parent result: choose one good phase and recur to it at a sequence of later similarity times, using the stated ẋH1 convergence and finite-annulus Hölder estimate. That yields a sequential (L^3)-unboundedness conclusion under the cited construction hypotheses; it does not yield an all-time lower bound.

## 5. Required next step

Search the primary profile equations and DSS covariance definitions for a genuine identity linking log-radius translation to similarity-phase translation. If none exists, retain the positive-measure/sequence theorem and do not promote the all-phase statement. Any such identity must be written with its exact period, orthogonal action, and variables, then checked against the PDE and profile convention.

**Conclusion:** positive-measure phase divergence is supported by the period-averaged trace argument. All-phase annular divergence remains conditional on an additional fixed-phase log-shell trace estimate. Neither statement independently verifies the numerical certificate or proves the announced blow-up construction.
