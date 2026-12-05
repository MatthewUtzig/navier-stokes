# Critical-tail energy-flux identity for relative-periodic DSS profiles

**Date:** 2026-12-05

**Status:** conditional analytic identity. This note fixes the finite-part dissipation sign and makes the period integration explicit. The pressure-value tail follows from the \(C^1\) velocity bounds; no pointwise pressure-gradient or Hessian bound is assumed.

## 1. Profile class and period-integrated quantities

Let \(W(s,y)\) be a smooth divergence-free solution of
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\tag{1}
\]
with relative periodicity
\[
W(s+P,y)=QW(s,Q^Ty),\qquad Q\in O(3).
\tag{2}
\]
Assume, uniformly in \(s\),
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_\nabla(1+|y|)^{-2}.
\tag{3}
\]
Take the canonical Leray pressure, up to an additive function \(c(s)\). The \(C^1\)-tail pressure lemma gives
\[
|q(s,y)-c(s)|\le C_{q,*}|y|^{-2},\qquad |y|\ge1,
\quad
C_{q,*}=C_W^2+\frac{41}{2}C_WC_\nabla.
\tag{4}
\]
No bound on \(\nabla q\) is required.

All quantities below are integrated over one relative period:
\[
\begin{aligned}
E(R)&=\int_0^P\int_{B_R}|W(s,y)|^2\,dy\,ds,\\
G(R)&=\int_0^P\int_{B_R}|\nabla W(s,y)|^2\,dy\,ds,\\
M(R)&=\int_0^P R^2\int_{\mathbb S^2}|W(s,R\theta)|^2\,d\theta\,ds,\\
K(R)&=\int_0^P R^2\int_{\mathbb S^2}
\left(\frac12|W|^2W\cdot\theta
+(q-c(s))W\cdot\theta
-\nu W\cdot\partial_rW\right)_{y=R\theta}
\,d\theta\,ds.
\end{aligned}
\tag{5}
\]
In particular, \(E'(R)=M(R)\). Write
\[
G_\infty=\int_0^P\|\nabla W(s)\|_2^2\,ds.
\tag{6}
\]

## 2. Spherical local-energy identity

Dotting (1) with \(W\) gives
\[
\frac12\partial_s|W|^2+
\nabla\cdot\left(
\frac12|W|^2W+(q-c(s))W
-\nu(\nabla W)^TW+\frac14y|W|^2
\right)
+\nu|\nabla W|^2-\frac14|W|^2=0.
\tag{7}
\]
Integrate over \(B_R\) and then over \(s\in[0,P]\). The time derivative integrates to zero by relative periodicity and rotational invariance of the ball. The radial drift flux is \(\frac14 R M(R)\). Therefore
\[
K(R)+\frac14 R M(R)+\nu G(R)-\frac14 E(R)=0,
\]
or equivalently
\[
\boxed{E(R)=R M(R)+4\nu G(R)+4K(R).}
\tag{8}
\]
This identity fixes the sign of the dissipation term.

## 3. Explicit tail constants

For \(R\ge1\), the pressure estimate (4) and (3) imply
\[
|4K(R)|\le \frac{C_R}{R},
\qquad
C_R=8\pi P C_W^3
+16\pi P C_W C_{q,*}
+16\pi\nu P C_WC_\nabla.
\tag{9}
\]
The three terms are respectively the convective, pressure and viscous spherical fluxes. Also,
\[
0\le G_\infty-G(R)\le\frac{C_G}{R},
\qquad C_G=4\pi P C_\nabla^2.
\tag{10}
\]
Set \(\mathcal R(R)=4K(R)\), so \(|\mathcal R(R)|\le C_R/R\).

## 4. Finite-part identity and its sign

Let \(F(R)=E(R)/R\). From (8) and \(E'(R)=M(R)\),
\[
F'(R)=\frac{RE'(R)-E(R)}{R^2}
=-\frac{4\nu G(R)+\mathcal R(R)}{R^2}.
\tag{11}
\]
Since \(G(R)\) is bounded and \(\mathcal R(R)=O(R^{-1})\), \(F'\) is integrable at infinity. Thus
\[
L=\lim_{R\to\infty}\frac{E(R)}R
\tag{12}
\]
exists and \(L\ge0\).

Integrating (11) from \(R\) to infinity gives
\[
F(R)-L
=4\nu\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
+\int_R^\infty\frac{\mathcal R(\rho)}{\rho^2}\,d\rho.
\tag{13}
\]
Using \(G_\infty-G(\rho)\le C_G/\rho\) and
\[
R\int_R^\infty\rho^{-3}\,d\rho=\frac1{2R},
\]
we obtain the corrected finite-part formula
\[
\boxed{
E(R)-LR-4\nu G_\infty=\varepsilon_R,\qquad
|\varepsilon_R|\le\frac{C_{\rm FP}}R,\qquad
C_{\rm FP}=2\nu C_G+\frac12C_R.
}
\tag{14}
\]
The sign is **minus** in the expression \(E-LR-4\nu G_\infty\), equivalently the finite part of \(E-LR\) is \(+4\nu G_\infty\).

## 5. Positivity and blow-up implications

The corrected finite-part identity proves \(L\ge0\), not \(L>0\). Nonnegativity of \(E(R)\) does not establish strict positivity with the corrected sign. Strict positivity is instead supplied, under the same uniform velocity tails and canonical pressure gauge, by the anisotropic phase-interpolation and local ESS argument in ANISOTROPIC_PHASE_INTERPOLATION_ZERO_TRACE.md.

Once that separate lemma is verified against the profile hypotheses, the period-integrated spherical \(L^2\) trace has a positive \(R^{-2}\) scale, and Hölder on \([0,P]\times\mathbb S^2\) yields the logarithmic lower bound for the spacetime \(L^3\) integral. This energy-flux identity by itself still does not prove \(L>0\).

The result is conditional on a smooth relative-periodic profile, (3), and canonical Leray pressure normalization. It does not construct the profile, verify a numerical certificate, or prove finite-time blow-up.
