# Pressure-gradient envelope from global velocity and gradient bounds

**Date:** 2026-12-05  
**Parent:** `DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md`  
**Status:** conditional analytic estimate; no profile or Navier–Stokes solution constructed.

## 1. Goal

The local similarity-time derivative estimate contains an independent pressure-gradient envelope
\[
A_q(R)=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla q(s)\|_{L^3(B_R)}.
\]
For a whole-space profile, this quantity need not be estimated independently if stronger global velocity bounds are available.

Assume for almost every similarity time that
\[
\nabla\cdot W=0,\qquad
W\in L^\infty(\mathbb R^3),\qquad
\nabla W\in L^3(\mathbb R^3),
\]
and that the pressure is the canonical decaying pressure reconstructed from
\[
-\Delta q=\partial_i\partial_j(W_iW_j).
\]
The estimates below are uniform in similarity time when the two norms are.

## 2. Divergence-free reduction

Using \(\partial_jW_j=0\),
\[
\partial_i\partial_j(W_iW_j)
=\partial_i(W_j\partial_jW_i).
\]
Thus, with \(J_i=W_j\partial_jW_i\),
\[
\partial_k q
=\sum_{i=1}^3 R_kR_i J_i
\]
up to the harmless sign convention for Riesz transforms. Here \(R_i\) is the i-th Riesz transform. Each product is a Calderón–Zygmund operator of order zero.

Let \(C_{3}^{(2)}\) be a common L^3 operator-norm bound for the nine compositions \(R_kR_i\). Then
\[
\|J_i\|_3\le \|W\|_\infty\|\nabla W\|_3,
\]
and for each k,
\[
\|\partial_kq\|_3
\le 3C_3^{(2)}\|W\|_\infty\|\nabla W\|_3.
\]
Combining the three components gives
\[
\boxed{
\|\nabla q\|_{L^3(\mathbb R^3)}
\le 3\sqrt3\,C_3^{(2)}
\|W\|_{L^\infty(\mathbb R^3)}
\|\nabla W\|_{L^3(\mathbb R^3)}.
}
\]
Consequently, on every finite ball,
\[
A_q(R)\le
3\sqrt3\,C_3^{(2)} A_\infty^{\rm glob}A_1^{\rm glob},
\]
where the global envelopes are the essential suprema over one similarity period.

## 3. Substitution into the PDE derivative envelope

The parent profile-equation estimate therefore admits the sufficient bound
\[
L_R^{\rm PDE}
\le \nu A_2(R)+A_\infty(R)A_1(R)
+\frac R2 A_1(R)+\frac12 A_0(R)
+3\sqrt3 C_3^{(2)}A_\infty^{\rm glob}A_1^{\rm glob}.
\]
This removes the separately supplied local pressure-gradient certificate, but replaces it with global L-infinity velocity and global L3 gradient envelopes. It is useful only when those stronger whole-space bounds are actually certified.

## 4. Pressure gauge and limitations

- The pressure is fixed by the canonical whole-space double-Riesz reconstruction. An arbitrary harmonic addition is excluded by the decay/normalization condition.
- The divergence-free reduction is essential. Without it, the displayed transport-divergence identity does not hold in this form.
- The estimate uses the L3 boundedness of Riesz-transform compositions. It is an analytic Calderón–Zygmund estimate, not a finite-grid numerical observation.
- Local bounds on B_R alone do not control the nonlocal pressure contribution from outside B_R. A local-only version needs an explicit exterior-tail term.
- No uniform global L-infinity or gradient-L3 bounds are proved here for a candidate DSS profile.
- This estimate does not establish profile existence, physical-solution tracking, or blow-up.

## 5. Certificate requirements

A profile certificate using this reduction must supply, uniformly over the similarity period:
1. a whole-space bound for \(\|W(s)\|_\infty\);
2. a whole-space bound for \(\|\nabla W(s)\|_3\);
3. a canonical pressure reconstruction/decay condition;
4. the exact Riesz-operator convention and a valid L3 operator bound.

If these global bounds are unavailable, retain the independent pressure-gradient envelope or prove a local-plus-tail estimate instead.

**Conclusion:** the pressure term in the local DSS L3 phase-window Lipschitz bound can be controlled by a standard order-zero singular-integral estimate under explicit global profile assumptions. The gain is a shorter certificate interface, not a weaker hypothesis overall.
