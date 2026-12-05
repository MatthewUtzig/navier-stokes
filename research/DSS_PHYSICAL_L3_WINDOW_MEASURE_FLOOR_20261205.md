# Rational physical-time measure floor for DSS L3 blow-up windows

**Date:** 2026-12-05  
**Status:** quantitative addendum to DSS_POINTWISE_L3_LOG_SEQUENCE_20261205.md. It gives a rational lower bound for the physical-time measure of each geometric window.

For every n≥n0, the similarity phase set F_n lies in [nP,(n+1)P] and has measure at least
\[
\delta_{\rm lo}=\frac{21K}{352C_W^3}.
\]
The physical-time map is t=T-e^{-s}, with dt=e^{-s}ds. Therefore the corresponding physical-time set has measure at least
\[
|G_n|\ge e^{-(n+1)P}\delta_{\rm lo}.
\]
Using \(e^{-x}\ge(1+x)^{-1}\), this gives the exact-rational lower bound
\[
\boxed{
|G_n|\ge
\frac{21K}{352C_W^3[1+(n+1)P]}.
}
\]
Together with the pointwise L3 lower bound
\[
\|u(t)\|_3^3\ge\frac{K\alpha n}{32}
\quad(t\in G_n),
\]
this quantifies both the height and the duration of each near-singular L3 growth window. The time-window measure decays at worst like 1/n under this conservative rational estimate, while the L3 norm grows like n^(1/3).

The result is conditional on the profile phase-set theorem and stability estimate. It does not verify the numerical profile or establish blow-up.
