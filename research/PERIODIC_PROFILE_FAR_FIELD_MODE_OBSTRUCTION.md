# Periodic-profile obstruction to fractional far-field correction modes

**Date:** 2026-12-05
**Status:** conditional asymptotic coefficient lemma; not a nonexistence theorem for the profile.
**Purpose:** determine which subleading powers are compatible with the unforced discretely self-similar profile equation.

## 1. Equation and asymptotic hypotheses

Use the backward similarity variables and convention
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\qquad \nabla\cdot W=0.
\]
Assume the discrete equivariance in the formal profile statement: \(W(s+P,y)=R W(s,R^{-1}y)\), where \(P>0\) and \(R\) is a fixed linear isometry. Suppose that, uniformly in \(s\) modulo \(P\) and \(\theta\in S^2\),
\[
W(s,r\theta)=r^{-1}A(s,\theta)+r^{-1-\delta}B(s,\theta)
+o(r^{-1-\delta}),\quad 0<\delta<2,
\]
with corresponding differentiated expansions sufficient to give
\[
\partial_s W=r^{-1}\partial_s A+r^{-1-\delta}\partial_s B
+o(r^{-1-\delta}),
\]
\[
y\cdot\nabla W=-r^{-1}A-(1+\delta)r^{-1-\delta}B
+o(r^{-1-\delta}).
\]
Assume also that the nonlinear, pressure-gradient, and Laplacian terms are \(O(r^{-3})\) uniformly. This follows, for example, from suitable derivative bounds \(\nabla W=O(r^{-2})\), \(\nabla^2W=O(r^{-3})\), and \(\nabla q=O(r^{-3})\), but those bounds must be proved for any candidate profile.

## 2. Coefficient matching

The linear similarity-drift operator has the expansion
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
=r^{-1}\partial_s A
+r^{-1-\delta}\left(\partial_s B-\frac{\delta}{2}B\right)
+o(r^{-1-\delta}).
\]
Since \(0<\delta<2\), the order \(r^{-1-\delta}\) decays more slowly than \(r^{-3}\). The profile equation therefore forces, successively,
\[
\partial_s A=0,
\qquad
\partial_s B-\frac{\delta}{2}B=0.
\]
Thus
\[
B(s,\theta)=e^{\delta s/2}B(0,\theta).
\]
The coefficient inherits the equivariance
\[
B(s+P,\theta)=R B(s,R^{-1}\theta).
\]
The coefficient ODE instead gives \(B(s+P,\theta)=e^{\delta P/2}B(s,\theta)\). Taking the \(L^2(S^2)\) norm and using that \(R\) preserves surface measure and vector norms yields
\[
\|B(s)\|_{L^2(S^2)}=e^{\delta P/2}\|B(s)\|_{L^2(S^2)}.
\]
Because \(\delta P>0\), this is possible only if
\[
\boxed{B\equiv0.}
\]

## 3. Consequence for the renormalized cutoff energy

The two-term cutoff expansion in `TWO_TERM_RENORMALIZED_CUTOFF_ASYMPTOTICS.md` has a potential \(R^{1-\delta}\) term proportional to
\[
\int_{S^2}A\cdot B\,d\theta.
\]
Under the stronger profile-equation and discrete-equivariance hypotheses above, every fractional correction exponent \(0<\delta<2\) has \(B=0\). Therefore that particular subleading contribution is absent. This does **not** prove that the renormalized energy vanishes: the first forced correction can occur at order \(r^{-3}\) (the \(\delta=2\) resonance), where diffusion, pressure, and quadratic convection enter the coefficient equation together.

## 4. What remains open

- Establish whether the actual certificate/profile has the differentiated asymptotic expansion assumed here.
- Derive the resonant \(r^{-3}\) coefficient equation, including pressure and nonlinear interactions.
- Check whether logarithmic terms such as \(r^{-3}\log r\) are permitted at resonance.
- Do not apply this lemma to a profile with only a pointwise \(O(r^{-1})\) bound.

**Conclusion:** an unforced profile that is periodic up to the fixed spatial isometry \\(R\\) cannot have a nonzero pure-power correction \(r^{-1-\delta}B\) with \(0<\delta<2\), provided the stated uniform differentiated asymptotics and \(O(r^{-3})\) remainder estimates hold. This narrows the admissible far-field expansion but does not establish profile nonexistence or blow-up.
