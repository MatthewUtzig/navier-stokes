# Finite-radius enclosure for the DSS critical-tail coefficient — corrected sign

**Date:** 2026-12-05
**Status:** rigorous algebraic corollary of the corrected finite-part identity, conditional on independently valid profile/tail bounds; not a numerical profile certificate or blow-up theorem.

## 1. Purpose

Let
\[
L=\lim_{R\to\infty}\frac{E(R)}R,\quad
E(R)=\int_0^P\int_{B_R}|W|^2,\quad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2.
\]
A direct fit of E(R)/R is not a rigorous way to certify L. This note gives a two-sided finite-radius enclosure from interval bounds for E(R), G(R), and the analytic tail constants.

## 2. Correct finite-part estimates

The corrected profile identity is
\[
E(R)-4\nu G(R)=R E'(R)+\mathcal R(R).
\]
Assume for R>=1
\[
0\le G_\infty-G(R)\le C_G/R,\qquad
|\mathcal R(R)|\le C_R/R.
\]
Then
\[
\left|E(R)-LR-4\nu G_\infty\right|
\le C_{\rm FP}/R,\qquad
C_{\rm FP}=2\nu C_G+C_R/2.
\]
The sign in the finite part is positive: E(R)=LR+4 nu G_infty+O(R^-1).

## 3. Finite-radius theorem

For every R>=1,
\[
\boxed{
L_-(R)=
\max\left\{0,
\frac{E(R)-4\nu G(R)-(4\nu C_G+C_{\rm FP})/R}{R}
\right\}\le L
}
\]
and
\[
\boxed{
L\le
L_+(R)=
\frac{E(R)-4\nu G(R)+C_{\rm FP}/R}{R}.
}
\]

**Proof.** Write
\[
E(R)-LR-4\nu G_\infty=\varepsilon_R,\qquad
|\varepsilon_R|\le C_{\rm FP}/R.
\]
Then
\[
LR=E(R)-4\nu G_\infty-\varepsilon_R.
\]
For the lower bound, use \(\varepsilon_R\le C_{\rm FP}/R\) and
\(G_\infty\le G(R)+C_G/R\):
\[
LR\ge E(R)-4\nu G(R)-(4\nu C_G+C_{\rm FP})/R.
\]
Also L>=0. For the upper bound, use
\(-\varepsilon_R\le C_{\rm FP}/R\) and \(G_\infty\ge G(R)\):
\[
LR\le E(R)-4\nu G(R)+C_{\rm FP}/R.
\]
Divide by R. QED.

## 4. Certified interval-input form

Suppose rigorous enclosures at a common radius interval are available:
\[
E_-\le E(R)\le E_+,\quad G_-\le G(R)\le G_+,
\]
\[
0<\nu_-\le\nu\le\nu_+,\quad
1\le R_-\le R\le R_+,\quad C_G\le C_G^+,\quad C_R\le C_R^+.
\]
Set
\[
C_{\rm FP}^+=2\nu_+C_G^++C_R^+/2.
\]
A conservative rational enclosure is
\[
\boxed{
L_-^{\rm cert}=
\max\left\{0,
\frac{E_- -4\nu_+G_+-(4\nu_+C_G^++C_{\rm FP}^+)/R_-}{R_+}
\right\}
}
\]
and
\[
\boxed{
L_+^{\rm cert}=
\frac{E_+-4\nu_-G_-+C_{\rm FP}^+/R_-}{R_-}.
}
\]
Provided the interval inputs are valid and the computed interval is consistent,
\(L_-^{\rm cert}\le L\le L_+^{\rm cert}\). A positive lower endpoint certifies L>0. A zero lower endpoint leaves the zero-trace branch unresolved; it must not be replaced by a positive numerical fit.

The profile and pressure tail constants must themselves be certified. This arithmetic reduction does not certify quadrature or the profile approximation.

## 5. Propagation to critical-L3 and phase-measure constants

If \(L_-^{\rm cert}>0\), \(P\le P_+\), and \(C_W\le C_W^+\), then
\[
K=\frac{L^{3/2}}{4\sqrt{2\pi P}}
\ge \frac{(L_-^{\rm cert})^{3/2}}{4\sqrt{(44/7)P_+}},
\]
using pi<22/7 and outward rational square-root bounds. The phase-set estimate gives
\[
\delta_0\ge\frac{3K}{16\pi C_W^3}
\ge\frac{21K_-}{352(C_W^+)^3}.
\]
These consequences are conditional on a strictly positive certified L.

## 6. Exact rational example

Take
\[
R=2,\quad \nu=1,\quad C_G=1/10,\quad C_R=1/5,
\quad G(R)=3/4,\quad G_\infty=4/5,\quad L=2,
\quad E(R)=36/5.
\]
Then C_FP=3/10, the finite-part residual is zero, and
\[
L_-(2)=77/40=1.925,\qquad
L_+(2)=87/40=2.175.
\]
Thus 77/40<=2<=87/40. These are synthetic algebra data, not values from a Navier–Stokes profile.

## 7. Scope

This gives a finite-radius two-sided enclosure and exact propagation rules for K and the phase-measure lower bound. It does not provide a numerical profile certificate, establish profile existence, or prove finite-time blow-up.
