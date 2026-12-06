# Corrected weighted energy pairing and DSS spectral gap

**Task:** NS-07-S16
**Base:** 7ae7da645631ff9a86cde653dc61474c9a94863c
**Evidence:** R1 — analytic identity and coercivity under the stated weighted form-domain hypotheses.
**Purpose:** Correct the diffusion-weight cross-term in the period-averaged DSS energy identity and replace the previously used PDE energy gap by an exact rational gap.

## 1. Profile equation and hypotheses

Let \(W(s,y)\) be a smooth divergence-free backward DSS profile in \(\mathbb R^3\) satisfying
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]
Assume the orthogonal DSS return \(W(s+P,y)=QW(s,Q^{-1}y)\), with \(Q\in O(3)\), and enough decay and regularity to justify weighted integrations by parts. In particular, assume
\[
E(s)=\int_{\mathbb R^3}\rho |W|^2<\infty,\qquad
\int_{\mathbb R^3}\rho|\nabla W|^2<\infty,
\qquad \rho(y)=(1+|y|^2)^{-1}.
\]
The identities below can first be proved for smooth compactly supported fields and extended to the weighted form domain by cutoff and density.

## 2. The missing diffusion-weight term

The backward similarity drift contributes
\[
\int \rho W\cdot\left(\frac12W+\frac12y\cdot\nabla W\right)
=\int \rho\,a(r)|W|^2,\qquad
a(r)=\frac{r^2-1}{4(1+r^2)}.
\]
However, the diffusion pairing is
\[
\begin{aligned}
\int \rho W\cdot(-\Delta W)
&=\int \nabla W:\nabla(\rho W)\\
&=\int \rho|\nabla W|^2
+\frac12\int \nabla\rho\cdot\nabla|W|^2\\
&=\int \rho|\nabla W|^2-\frac12\int \Delta\rho\,|W|^2.
\end{aligned}
\]
In three dimensions,
\[
\Delta\rho=\frac{2(r^2-3)}{(1+r^2)^3}.
\]
Thus the full linear form in the PDE energy identity is
\[
\mathcal Q_\rho[W]
=\int \rho|\nabla W|^2
+\int \rho\,b(r)|W|^2,
\]
where
\[
b(r)=a(r)-\frac{r^2-3}{(1+r^2)^2}
=\frac{r^4-4r^2+11}{4(1+r^2)^2}.
\]
The form \(Q\) in NS07-S7 contains the drift potential \(a(r)\) but not the additional diffusion-weight contribution. Its \(11/144\) bound remains a valid bound for that auxiliary form; it is not the complete weak pairing of \(-\Delta W\) with \(\rho W\).

## 3. Ground-state transform for the complete form

Set
\[
\phi=\sqrt{\rho}\,W=(1+r^2)^{-1/2}W.
\]
Then
\[
\int \rho|\nabla W|^2
=\int\left(|\nabla\phi|^2-\frac{3}{(1+r^2)^2}|\phi|^2\right).
\]
Consequently
\[
\mathcal Q_\rho[W]
=\int\left(|\nabla\phi|^2+V(r)|\phi|^2\right),
\qquad
V(r)=\frac{r^4-4r^2-1}{4(1+r^2)^2}.
\]
Choose the positive comparison function
\[
\phi_0(r)=(1+r^2)^{-7/16}.
\]
A direct radial differentiation gives
\[
\frac{-\Delta\phi_0+V\phi_0}{\phi_0}
=\frac{16r^4-57r^2+152}{64(1+r^2)^2}.
\]
The right-hand side has the exact square decomposition
\[
\boxed{
\frac{-\Delta\phi_0+V\phi_0}{\phi_0}
=\frac{6479}{57600}
+\frac{(89r^2-361)^2}{57600(1+r^2)^2}.
}
\]
The ground-state representation, componentwise for vector fields, therefore yields
\[
\begin{aligned}
\mathcal Q_\rho[W]
&=\int \phi_0^2\left|\nabla\left(\frac{\phi}{\phi_0}\right)\right|^2
+\int \frac{-\Delta\phi_0+V\phi_0}{\phi_0}|\phi|^2\\
&\ge \boxed{\frac{6479}{57600}\int \rho|W|^2}.
\end{aligned}
\]
In particular \(6479/57600>11/144\). The rational exponent \(7/16\) is chosen for a simple exact certificate; optimizing over \(\phi_0=(1+r^2)^{-a}\) gives the slightly larger power-family value \((3\sqrt{14}-11)/2\), but that optimization is not needed here.

## 4. Corrected energy and period-average identities

Define
\[
T(s)=\int \rho W\cdot(W\cdot\nabla W),\qquad
\Pi(s)=\int \rho W\cdot\nabla q.
\]
With the complete form \(\mathcal Q_\rho\), the correctly paired profile equation is
\[
\boxed{\frac12E'(s)+\mathcal Q_\rho[W](s)+T(s)+\Pi(s)=0.}
\]
Using \(\nabla\cdot W=0\),
\[
T(s)=-\frac12\int \rho|W|^2W\cdot\nabla\log\rho,\qquad
\Pi(s)=-\int \rho q\,W\cdot\nabla\log\rho.
\]
Radiality of \(\rho\) and orthogonality of \(Q\) give \(E(s+P)=E(s)\). Hence
\[
\boxed{
\int_0^P(T+\Pi)\,ds
=-\int_0^P\mathcal Q_\rho[W]\,ds
\le-\frac{6479}{57600}\int_0^P E(s)\,ds<0
}
\]
for a nonzero profile with positive weighted energy.

The corresponding non-smallness estimate uses the corrected coefficient:
\[
\frac12E'(s)+\frac{6479}{57600}E(s)
\le C_{\mathrm{NL},\rho}\|W(s)\|_\infty E(s).
\]
Thus a periodic profile satisfying the stated weighted hypotheses must obey
\[
\sup_s\|W(s)\|_\infty
\ge \frac{6479}{57600\,C_{\mathrm{NL},\rho}}.
\]

## 5. Dependencies, limitations, and next obligations

- Depends on the backward DSS profile equation, the canonical pressure pairing, and the weighted form-domain/decay assumptions stated above.
- Corrects the full PDE energy pairing used by NS07-S8 and the merged NS-07-S9 period-average identity. The drift-only \(11/144\) quadratic-form estimate in NS07-S7 remains an auxiliary result, but cannot be substituted for the full diffusion-plus-drift pairing.
- The square decomposition and coefficient are exact algebra. The accompanying checker verifies the rational identities; it does not independently establish the profile hypotheses, pressure regularity, or existence of a nonzero profile.
- The signed transfer identity is a necessary candidate-validation condition only. It does not construct a DSS profile, verify the external Appendix B certificate, establish finite-energy initial data, or prove finite-time blow-up.
- Next: independently audit the weighted form-domain passage and the nonlinear pressure estimate, then use the corrected gap in the nonlinear stability task NS07-S12.
