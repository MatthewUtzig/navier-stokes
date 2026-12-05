# Radial L2 trace implies a positive mean annular L3 lower bound

**Date:** 2026-12-05  
**Status:** conditional bridge lemma; verify the radial trace estimate against the exact DSS profile argument.  
**Purpose:** supply the mean-annulus hypothesis required by the direct positive-measure-time transfer.

## 1. Radial trace hypothesis

Define the phase-averaged spherical trace
\[
L(r)=\frac1P\int_0^P\int_{\mathbb S^2}
|rW(s,r\omega)|^2\,d\omega\,ds.
\]
Assume that for some \(L_0>0\), \(K<\infty\), and \(R_0>0\),
\[
\boxed{
L(r)\ge L_0-Kr^{-2}
\qquad(r\ge R_0).
}
\tag{1.1}
\]
This is the quantitative form of a nonzero phase-averaged radial \(L^2\)-trace with an \(O(r^{-2})\) tail error.

## 2. Hölder converts the L2 trace into an L3 trace

On the finite measure space \([0,P]\times\mathbb S^2\), whose measure is \(4\pi P\), Hölder gives
\[
\int_0^P\int_{\mathbb S^2}|rW|^3\,d\omega\,ds
\ge
\frac{
\left(\int_0^P\int_{\mathbb S^2}|rW|^2\,d\omega\,ds\right)^{3/2}
}{(4\pi P)^{1/2}}.
\]
Dividing by \(P\) yields
\[
m_3(r):=
\frac1P\int_0^P\int_{\mathbb S^2}|rW(s,r\omega)|^3\,d\omega\,ds
\ge\frac{L(r)^{3/2}}{\sqrt{4\pi}}.
\tag{2.1}
\]
Using the elementary concavity bound
\[
(x-z)_+^{3/2}\ge x^{3/2}-\frac32\sqrt{x}\,z
\qquad(x,z\ge0),
\]
we obtain
\[
\boxed{
m_3(r)\ge c_3-C_3r^{-2},
\qquad
c_3=\frac{L_0^{3/2}}{\sqrt{4\pi}},
\quad
C_3=\frac{3\sqrt{L_0}K}{2\sqrt{4\pi}}.
}
\tag{2.2}
\]

## 3. Logarithmic radial averaging

In polar coordinates,
\[
\begin{aligned}
\bar g_n
&:=\frac1P\int_0^P g_n(s)\,ds\\
&=\frac1n\int_{\log R_*}^{\log R_*+n}
m_3(e^\ell)\,d\ell.
\end{aligned}
\tag{3.1}
\]
Set \(R_1=\max\{R_0,R_*\}\). Since \(g_n\ge0\), discard the fixed initial interval below \(\log R_1\). For sufficiently large \(n\),
\[
\begin{aligned}
\bar g_n
&\ge\frac1n\int_{\log R_1}^{\log R_*+n}
(c_3-C_3e^{-2\ell})\,d\ell\\
&\ge c_3-
\frac{c_3\log(R_1/R_*)+C_3/(2R_1^2)}{n}.
\end{aligned}
\tag{3.2}
\]
Consequently,
\[
\boxed{
\liminf_{n\to\infty}\frac1P\int_0^P g_n(s)\,ds
\ge c_3>0.
}
\tag{3.3}
\]
In particular, for every \(b_3<c_3\), the mean-annulus hypothesis
\[
\frac1P\int_0^P g_n(s)\,ds\ge b_3
\]
holds for all sufficiently large \(n\).

## 4. Consequence

Combining (3.3) with
`DSS_MEAN_ANNULAR_MASS_TO_POSITIVE_MEASURE_BLOWUP_RATE.md` gives positive-measure physical-time sets in every sufficiently late logarithmic shell, with a uniform positive relative density and a logarithmic coefficient approaching
\[
\frac{b_3}{2}
\quad\text{and hence any value below}\quad
\frac{L_0^{3/2}}{2\sqrt{4\pi}}.
\]

This route needs no phasewise radial trace limit. It only needs the phase-averaged trace lower bound (1.1).

## 5. Verification boundary

The derivation above is elementary once (1.1) is available. The remaining PDE task is to verify that the DSS profile flux identity actually proves (1.1) with constants uniform over the full phase period and with the stated \(O(r^{-2})\) error. A positive integral of the pointwise phase \(\limsup\) is not a substitute for (1.1).
