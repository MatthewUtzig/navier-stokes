# Physical-time measure: correction to the exponential-window lower bound

**Date:** 2026-12-05  
**Status:** exact mathematical correction; conditional on the parent phase-set estimate.  
**Scope:** converting a positive-measure similarity-time set into physical time near a finite terminal time.

## Setup

Let the similarity variable be
\[
s=\log\frac{T}{T-t},\qquad t=T(1-e^{-s}),\qquad \frac{dt}{ds}=T e^{-s}.
\]
Suppose a measurable phase set \(F_n\subset[nP,(n+1)P]\) satisfies
\[
|F_n|\ge\delta>0.
\]
Then the corresponding physical-time set \(G_n=t(F_n)\) obeys
\[
|G_n|=T\int_{F_n}e^{-s}\,ds
\ge T\delta e^{-(n+1)P}.
\]
This is the correct geometric lower bound.

## Invalid polynomial upgrade

The inequality
\[
e^{-x}\ge\frac{1}{1+x}\quad(x>0)
\]
is false: convexity gives \(e^x>1+x\), hence \(e^{-x}<1/(1+x)\). In particular, the physical-window estimate cannot be upgraded to a reciprocal-polynomial lower bound in \(n\) by this argument. For fixed \(P>0\), \((n+1)e^{-(n+1)P}\to0\).

## Exact-rational positive enclosure

Let \(\bar P\ge P\) be rational, set \(x_n=(n+1)\bar P\), and choose the integer \(m_n=\lceil2x_n\rceil\). Then \(0<x_n/m_n\le1/2\). The elementary inequality \(e^{-y}\ge1-y\) for \(y\ge0\) gives
\[
e^{-x_n}=\left(e^{-x_n/m_n}\right)^{m_n}
\ge\left(1-\frac{x_n}{m_n}\right)^{m_n}>0.
\]
Since \(P\le\bar P\), it follows that
\[
\boxed{|G_n|\ge T\delta\left(1-\frac{x_n}{m_n}\right)^{m_n}.}
\]
The right-hand side is a strictly positive rational multiple of \(T\delta\), suitable for exact machine checking. It remains exponentially small in the window index; this construction does not imply a polynomial-in-\(n\) physical-time measure.

## Consequence for blow-up statements

A positive-measure phase set in each late similarity window gives positive physical-time measure in each corresponding window, but these physical measures can decay exponentially as the windows approach \(T\). This supports essential unboundedness/threshold recurrence when the pointwise norm lower bounds are established, but does not provide a uniform physical-time density, a polynomial duration bound, or a pointwise blow-up rate.

## Verification boundary

The checker validates integer ceiling selection, rational positivity, and the exact algebraic enclosure factor. It does not verify the PDE phase-set estimate, the profile theorem, the similarity-variable change of variables, or any blow-up construction.
