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

The identity proves \(L\ge0\), not \(L>0\). Nonnegativity of \(E(R)\) does not establish strict positivity with the corrected sign. A positive finite-radius lower bound or a separate mathematical argument is required before using a critical \(L^3\) lower bound.

If an independent certificate establishes \(L>0\), then the period-integrated spherical \(L^2\) trace has a positive \(R^{-2}\) scale, and Hölder on \([0,P]\times\mathbb S^2\) yields the corresponding logarithmic lower bound for the spacetime \(L^3\) integral. This note alone does not prove that \(L>0\).

The result is conditional on a smooth relative-periodic profile, (3), and canonical Leray pressure normalization. It does not construct the profile, verify a numerical certificate, or prove finite-time blow-up.


## 6. Compatibility with a two-term far-field expansion

Suppose, in addition, that a sufficiently differentiated expansion is available:
\[
W(s,r\theta)=r^{-1}A(s,\theta)
+r^{-1-\delta}B(s,\theta)+o(r^{-1-\delta}).
\]
Then the leading coefficient is
\[
L=\int_0^P\int_{S^2}|A|^2.
\]
The cross term in \(E(R)\) has radial size proportional to
\[
\int_1^R r^{-\delta}\,dr.
\]
Thus, if \(0<\delta<1\), its coefficient must vanish for the finite part \(E(R)-LR\) to converge. At \(\delta=1\), the logarithmic coefficient must vanish. For \(\delta>1\), the cross term is integrable and contributes to the finite constant, which must be consistent with \(+4\nu G_\infty\). If \(\delta\le1/2\), the \(B^2\) term may itself be nonintegrable and must also be included in the compatibility calculation.

These are conditional asymptotic compatibility tests; the first-order profile bounds alone do not provide the two-term expansion.

## 7. Cutoff-independent renormalized energy

For a smooth radial cutoff \(\chi\) equal to one near zero and compactly supported, define the standard scaled cutoff energy and drift correction as in the companion weak radial-flux closure. Its period-averaged sum has the cutoff-independent limit
\[
\lim_{R\to\infty}(E_R+D_R)
=\lim_{R\to\infty}\bigl(E(R)-R\,N(\log R)\bigr)
=4\nu G_\infty,
\]
where \(N(\tau)\) is the period-averaged spherical trace. The sign agrees with
\[
E(R)=LR+4\nu G_\infty+O(R^{-1}).
\]
See WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md for the shell identity and dominated-convergence argument.

## 8. Audit boundary

The sign-corrected finite-part identity and the weak radial-flux closure establish \(L\ge0\) and quantitative trace control. They do not alone exclude \(L=0\). A strict-positivity claim must supply an independent zero-trace exclusion argument; it cannot use nonnegativity of \(E\) against a negative limiting constant.


## 9. Strict positivity under annular time regularity

The finite-part identity alone yields \(L\ge0\). Under the canonical-pressure annular time-modulus estimate and the weak radial shell-average rate, the zero-trace case is excluded for a nonzero profile: the cap-time argument gives \(W=O(r^{-11/9})\), hence a bounded \(L^3\) mild solution, contradicting the nonzero DSS blow-up sequence by the \(L^3\) continuation criterion. See DSS_ZERO_TRACE_EXCLUSION_FROM_SHELL_AVERAGE_AND_TIME_REGULARITY.md.

Accordingly \(L>0\) for profiles satisfying all of those additional hypotheses. This is a conditional property of a profile; it does not construct one.
