# Exponential physical-time measure floor for DSS L3 blow-up windows

**Date:** 2026-12-05  
**Status:** corrected quantitative addendum to `DSS_POINTWISE_L3_LOG_SEQUENCE_20261205.md`. It gives an exponential physical-time lower bound and an exact-rational enclosure.

For every \(n\ge n_0\), the similarity phase set \(F_n\subset[nP,(n+1)P]\) has measure at least
\[
\delta_{\rm lo}=\frac{21K}{352C_W^3}.
\]

The physical-time map is \(t=T-e^{-s}\), with \(dt=e^{-s}\,ds\). Since \(s\le(n+1)P\) on \(F_n\),
\[
|G_n|=\int_{F_n}e^{-s}\,ds
\ge \delta_{\rm lo}e^{-(n+1)P}.
\]

## Correction of the earlier rational estimate

The inequality \(e^x\ge1+x\) implies
\[
e^{-x}\le\frac1{1+x},\qquad x\ge0,
\]
not the reverse. Therefore \((1+x)^{-1}\) is an upper bound, and the previously claimed polynomial \(1/n\) lower bound on \(|G_n|\) is invalid.

A valid exact-rational lower enclosure is available when \(x_{\rm hi}\) is a positive rational upper bound for \((n+1)P\). Set
\[
m=10\lceil x_{\rm hi}\rceil.
\]
Then \(0<x_{\rm hi}/m\le1/10\). The elementary inequality \(\log(1-z)\le-z\) for \(0\le z<1\) gives
\[
\left(1-\frac{x_{\rm hi}}m\right)^m
\le e^{-x_{\rm hi}}
\le e^{-(n+1)P}.
\]
Consequently,
\[
\boxed{
|G_n|\ge
\delta_{\rm lo}\left(1-\frac{x_{\rm hi}}{10\lceil x_{\rm hi}\rceil}\right)^{10\lceil x_{\rm hi}\rceil}.
}
\]
For rational \(P\), one may take \(x_{\rm hi}=(n+1)P\); a certified rational upper enclosure can be used when \(P\) is not itself rational. This lower bound is positive and exponentially small in \(nP\); no polynomial-duration lower bound is asserted.

The pointwise critical-norm conclusion remains
\[
\|u(t)\|_3^3\ge\frac{K\alpha n}{32}
\qquad(t\in G_n).
\]
Thus the result quantifies the height and a valid duration floor of the near-singular L3 windows, while correctly allowing their physical-time measure to shrink exponentially.

The result is conditional on the profile phase-set theorem and stability estimate. It does not verify the numerical profile or establish unforced Navier–Stokes blow-up.
