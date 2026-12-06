# Global weighted coercivity of the backward similarity linear operator

**Task:** NS-07-S7 (similarity stability coercivity)  
**Date:** 2026-12-06  
**Status:** conditional energy lemma for the difference equation. It quantifies the coercivity of the linear similarity operator; nonlinear stability and finite-energy blow-up remain open.

## 1. Weight and drift

Take
\[
\rho(y)=(1+|y|^2)^{-1}.
\]
For the backward similarity drift
\[
\frac12w+\frac12(y\cdot\nabla)w,
\]
integration by parts gives
\[
\int \rho w\cdot\left(\frac12w+\frac12y\cdot\nabla w\right)
=\int \rho\,a(r)|w|^2,
\]
where
\[
a(r)=-\frac14+\frac12\frac{r^2}{1+r^2}
=\frac{r^2-1}{4(1+r^2)}.
\tag{1.1}
\]
The coefficient is negative only in \(B_1\), nonnegative outside \(B_1\), and increasing to \(1/4\). For \(r\ge2\),
\[
a(r)\ge a(2)=\frac{3}{20}.
\tag{1.2}
\]

## 2. Absorb the bounded anti-damping core

Let
\[
D=\int_{\mathbb R^3}\rho|\nabla w|^2,\qquad
E=\int_{\mathbb R^3}\rho|w|^2.
\]
The negative part of (1.1) is bounded by
\[
\int_{B_1}a^-(r)\rho|w|^2
\le\frac14\int_{B_1}|w|^2.
\]
Use the sharp three-dimensional Sobolev inequality
\[
\|w\|_6^2\le C_S^2\|\nabla w\|_2^2,\qquad
C_S^2=\frac{4}{3\,2^{2/3}\pi^{4/3}}.
\]
Then
\[
\frac14\int_{B_1}|w|^2
\le \kappa D,\qquad
\kappa=\frac{2^{2/3}}{3^{5/3}\pi^{2/3}}<0.12<1.
\tag{2.1}
\]
Consequently
\[
D+\int\rho a|w|^2
\ge (1-\kappa)D+\int_{|y|\ge1}\rho a|w|^2.
\tag{2.2}
\]

## 3. A global spectral-gap estimate

Split the weighted energy into \(B_2\) and its exterior:
\[
E=E_{\mathrm{core}}+E_{\mathrm{tail}}.
\]
Sobolev gives
\[
E_{\mathrm{core}}
\le\int_{B_2}|w|^2
\le C_2D,\qquad
C_2=|B_2|^{2/3}C_S^2
=\frac{2^{14/3}}{3^{5/3}\pi^{2/3}}<1.90.
\tag{3.1}
\]
For the exterior, (1.2) yields
\[
\int_{|y|\ge2}\rho a|w|^2
\ge\frac{3}{20}E_{\mathrm{tail}}.
\tag{3.2}
\]
Since
\[
\frac{1-\kappa}{C_2}>\frac{3}{20},
\]
combining (2.2)–(3.2) proves
\[
\boxed{
\int|\nabla w|^2\rho+\int a(r)\rho|w|^2
\ge\frac{3}{20}\int\rho|w|^2.
}
\tag{3.3}
\]
Thus the diffusion plus similarity drift has a global weighted-\(L^2\) spectral gap despite the negative drift coefficient in the unit ball. The core anti-damping is absorbed by diffusion; the outer region is directly damped by the drift.

## 4. Application to the nonlinear difference equation

Let \(U,V\) be smooth divergence-free backward-similarity solutions and \(w=U-V\). Their difference equation has transport \(U\cdot\nabla w\), stretching \(w\cdot\nabla V\), and pressure difference
\[
\pi=R_iR_j(w_iU_j+V_iw_j).
\]
Because \(\rho\in A_2\), weighted Calderón–Zygmund theory gives
\[
\|\pi\|_{L^2(\rho)}
\le C_\rho(\|U\|_\infty+\|V\|_\infty)E^{1/2}.
\]
Also \(|\nabla\log\rho|\le1\). Pairing the difference equation with \(\rho w\), the transport and pressure terms are bounded by \(C(\|U\|_\infty+\|V\|_\infty)E\), and stretching by \(\|\nabla V\|_\infty E\). Using (3.3) yields
\[
\boxed{
\frac12E'(s)+\frac{3}{20}E(s)
\le C_\rho\big(1+\|U(s)\|_\infty+\|V(s)\|_\infty+
\|\nabla V(s)\|_\infty\big)E(s).
}
\tag{4.1}
\]
In particular, if the nonlinear coefficient on the right is strictly smaller than \(3/20\), the weighted difference decays exponentially in similarity time. More generally, (4.1) gives an explicit Gronwall estimate with the coercive \(3/20\) gap retained.

For the Bogovskii cutoff sequence, the initial weighted error is \(E(0)=O(R^{-1})\), so this estimate is directly applicable on intervals where both comparison solutions exist and their nonlinear coefficient is controlled.

## 5. What remains open

The estimate does not show that the coefficient in (4.1) is below \(3/20\) for the candidate DSS profile. It may be large, and its behavior near the proposed singular time is not controlled here. The next step is to exploit the enstrophy gap, the log-radial tail decomposition, or modulation of the core to bound the stretching/pressure coefficient more sharply than the crude \(L^\infty\) estimate.

This is a coercivity result for the linear similarity operator and a conditional stability inequality—not a nonlinear blow-up theorem.

## 6. Evidence boundary

The result uses the exact drift integration by parts, the sharp Sobolev inequality in \(\mathbb R^3\), the \(A_2\) weighted Calderón–Zygmund estimate, and the stated smoothness/decay needed to justify integrations by parts. No profile construction, Appendix B certificate verification, finite-energy blow-up, or P=NP implication is claimed.
