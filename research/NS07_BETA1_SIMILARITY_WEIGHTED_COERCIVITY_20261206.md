# Global weighted coercivity of the backward similarity linear operator

**Task:** NS-07-S7 (similarity stability coercivity)  
**Date:** 2026-12-06  
**Status:** exact spectral-gap estimate for the linear similarity operator. Nonlinear stability and finite-energy blow-up remain open.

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
The coefficient is negative only in \(B_1\), nonnegative outside \(B_1\), and tends to \(1/4\).

Define the linear quadratic form
\[
Q[w]=\int_{\mathbb R^3}\rho|\nabla w|^2\,dy+
\int_{\mathbb R^3}\rho a(r)|w|^2\,dy.
\tag{1.2}
\]

**Important distinction.** The form in (1.2) is the drift-only quadratic form. Pairing the PDE diffusion term with \(\rho w\) adds \(-\frac12\int\Delta\rho\,|w|^2\); hence (1.2) is not the complete diffusion-plus-drift energy form. The corrected full pairing and its stronger exact gap are given in NS07_WEIGHTED_ENERGY_PAIRING_CORRECTION_20261206.md.

## 2. Ground-state transform

Set
\[
\phi=\sqrt{\rho}\,w=(1+r^2)^{-1/2}w.
\]
Then
\[
\rho|\nabla w|^2
=\left|\nabla\phi+\frac{y}{1+r^2}\phi\right|^2.
\]
After integrating the cross term by parts,
\[
Q[w]=\int_{\mathbb R^3}\left(|\nabla\phi|^2+V(r)|\phi|^2\right)\,dy,
\tag{2.1}
\]
with
\[
V(r)=\frac{r^2-1}{4(1+r^2)}-\frac{3}{(1+r^2)^2}.
\tag{2.2}
\]
This identity is first justified for smooth compactly supported fields and then extended by density to the weighted form domain.

Choose the positive comparison function
\[
\phi_0(r)=(1+r^2)^{-3/4}.
\]
Direct differentiation gives
\[
\frac{-\Delta\phi_0+V\phi_0}{\phi_0}
=\frac{r^4-3r^2+5}{4(1+r^2)^2}.
\tag{2.3}
\]
Writing \(x=r^2\), the right-hand side is
\[
h(x)=\frac{x^2-3x+5}{4(1+x)^2}.
\]
Its derivative has the sign of \(5x-13\), so its global minimum occurs at \(x=13/5\), where
\[
\boxed{\min_{r\ge0}h(r^2)=\frac{11}{144}.}
\tag{2.4}
\]

The ground-state representation states
\[
\int\left(|\nabla\phi|^2+V|\phi|^2\right)
=
\int\phi_0^2\left|\nabla\left(\frac{\phi}{\phi_0}\right)\right|^2
+\int\frac{-\Delta\phi_0+V\phi_0}{\phi_0}|\phi|^2.
\]
Combining this identity with (2.3)–(2.4) proves
\[
\boxed{
Q[w]\ge\frac{11}{144}\int_{\mathbb R^3}\rho|w|^2\,dy.
}
\tag{2.5}
\]
This is a global weighted spectral gap. It handles the negative drift contribution in the unit ball without incorrectly replacing the weighted gradient norm by an unweighted one.

## 3. Application to the nonlinear difference equation

Let \(U,V\) be smooth divergence-free backward-similarity solutions and \(w=U-V\) lie in the weighted form domain. Their difference equation has transport \(U\cdot\nabla w\), stretching \(w\cdot\nabla V\), and pressure difference
\[
\pi=R_iR_j(w_iU_j+V_iw_j).
\]
The full diffusion-plus-drift pairing is
\[
\widetilde Q[w]=Q[w]-\frac12\int\Delta\rho\,|w|^2.
\]
For \(\rho=(1+|y|^2)^{-1}\), the corrected ground-state certificate in
NS07_WEIGHTED_ENERGY_PAIRING_CORRECTION_20261206.md proves
\[
\widetilde Q[w]\ge\frac{6479}{57600}\int\rho|w|^2.
\]
Because \(\rho\in A_2\), weighted Calderón–Zygmund theory gives
\[
\|\pi\|_{L^2(\rho)}
\le C_\rho(\|U\|_\infty+\|V\|_\infty)
\left(\int\rho|w|^2\right)^{1/2}.
\]
Also \(|\nabla\log\rho|\le1\). Pairing the difference equation with
\(\rho w\), the transport and pressure terms are bounded by
\(C_\rho(\|U\|_\infty+\|V\|_\infty)E\), and stretching by
\(\|\nabla V\|_\infty E\). Thus the corrected full-pairing estimate is
\[
\boxed{
\frac12E'(s)+\frac{6479}{57600}E(s)
\le C_\rho\left(\|U(s)\|_\infty+\|V(s)\|_\infty+
\|\nabla V(s)\|_\infty\right)E(s),
}
\]
where \(E(s)=\int\rho|w(s)|^2\).
\tag{3.1}

If the nonlinear coefficient on the right is strictly smaller than \(6479/57600\), the weighted difference decays exponentially in similarity time. More generally, (3.1) gives a Gronwall estimate with the corrected full-pairing gap retained.

For the Bogovskii cutoff sequence, the initial weighted error is \(E(0)=O(R^{-1})\). Thus the estimate applies on intervals where both comparison solutions exist smoothly and the nonlinear coefficient is controlled.

## 4. What remains open

The corrected full-pairing spectral gap is a property of the linear similarity operator. This note does not show that the candidate DSS profile has a sufficiently small \(L^\infty\) amplitude or that the stretching coefficient \(\|\nabla V\|_\infty\) is below the gap. Nor does it establish a uniform coefficient bound up to the candidate singular time.

The next step is to sharpen the nonlinear coefficient using the enstrophy gap, the log-radial tail decomposition, or a modulation of the core. The corrected full-pairing linear coercivity is explicit; the nonlinear stability threshold is the remaining issue.

## 5. Evidence boundary

The result uses direct integration by parts, a ground-state transform, the explicit positive supersolution \(\phi_0\), and the \(A_2\) weighted Calderón–Zygmund estimate. No profile construction, Appendix B certificate verification, finite-energy blow-up, or P=NP implication is claimed.
