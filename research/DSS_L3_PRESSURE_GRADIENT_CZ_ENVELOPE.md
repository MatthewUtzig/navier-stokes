# Calderón–Zygmund pressure-gradient envelope for the DSS phase-window bound

**Date:** 2026-12-05  
**Parent:** `DSS_L3_PROFILE_EQUATION_DERIVATIVE_ENVELOPE.md`  
**Status:** conditional analytic lemma; no profile or Navier–Stokes solution constructed.

## 1. Purpose

The PDE-derived phase Lipschitz estimate contains the local pressure term
\[
A_q(R)=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla q(s)\|_{L^3(B_R)}.
\]
This note records a sufficient global hypothesis under which that term is controlled by the velocity and its first derivative, with no independent local pressure envelope.

## 2. Pressure representation

Let \(W(s,\cdot)\) be divergence-free on \(\mathbb R^3\), and suppose for almost every \(s\)
\[
W(s)\in L^\infty(\mathbb R^3)\cap W^{1,3}(\mathbb R^3),
\]
with the products and pressure gauge justified by approximation (for example, first use smooth compactly supported divergence-free fields and pass to the stated norms). Taking the divergence of the profile equation gives
\[
\Delta q=-\partial_i\partial_j(W_iW_j).
\]
Choose the canonical decaying Riesz-transform pressure
\[
q=R_iR_j(W_iW_j),
\]
with summation over \(i,j\in\{1,2,3\}\). The sign convention for individual Riesz transforms does not affect the norm estimate. Since the Riesz transforms commute with derivatives,
\[
\partial_k q=\sum_{i,j}R_iR_j\,\partial_k(W_iW_j).
\]
There is no additional harmonic pressure gradient in this representation; this is a gauge/decay hypothesis, not a consequence of the local profile equation alone.

## 3. Global L3 bound

Let \(C_{R,3}\) be a common operator-norm bound on the nine compositions \(R_iR_j:L^3(\mathbb R^3)\to L^3(\mathbb R^3)\). For each coordinate \(k\),
\[
\begin{aligned}
\|\partial_k q\|_3
&\le C_{R,3}\sum_{i,j}\| (\partial_kW_i)W_j+W_i(\partial_kW_j)\|_3\\
&\le 6C_{R,3}\|W\|_\infty\|\partial_kW\|_3.
\end{aligned}
\]
The factor 6 follows from \(\sum_i|a_i|\le\sqrt3|a|\) in each of the two product terms. Taking the Euclidean norm over the three pressure-gradient components yields
\[
\boxed{
\|\nabla q\|_{L^3(\mathbb R^3)}
\le 6C_{R,3}\|W\|_{L^\infty(\mathbb R^3)}
\|\nabla W\|_{L^3(\mathbb R^3)}.
}
\]
Consequently, if the two global norms on the right are essentially bounded over one DSS period, then for every \(R>0\)
\[
A_q(R)\le 6C_{R,3}A_\infty^{\rm glob}A_1^{\rm glob}.
\]
Here the global envelopes are the essential suprema over \(s\in[0,P]\) of the corresponding global spatial norms.

The same argument applies on \(\mathbb T^3\) with zero-mean pressure and the periodic Riesz transforms, using their \(L^3\) operator bound \(C_{R,3}^{\mathbb T}\). The constant may differ by domain.

## 4. Pressure-eliminated phase derivative envelope

Substitution into the parent local estimate gives the sufficient bound
\[
\boxed{
L_R^{\rm PDE}
\le \nu A_2(R)+A_\infty(R)A_1(R)
+\frac R2A_1(R)+\frac12A_0(R)
+3\sqrt3 C_{R,3}A_\infty^{\rm glob}A_1^{\rm glob}.
}
\]
Using the divergence-free reduction in Section 7, this replaces the separately certified local pressure-gradient term by two global velocity envelopes and a fixed Calderón–Zygmund operator constant, with the reduced three-composition prefactor.

## 5. Hypotheses that remain substantive

1. Global \(L^\infty\) and \(W^{1,3}\) bounds for the profile over one period must be proved or certified; they do not follow from the weak-profile conclusion alone.
2. The canonical Riesz pressure representation and exclusion of harmonic-gradient components must be justified in the exact whole-space or periodic solution class.
3. The product derivative must be legitimate; the stated \(L^\infty\cap W^{1,3}\) assumptions provide the required \(W^{1,3}\) product control.
4. The local Laplacian envelope \(A_2(R)\) and the local first-derivative/velocity envelopes remain to be bounded.
5. Even with these estimates, the phase interval can shrink as the selected radius \(R(M)\) grows. No uniform-in-\(M\) phase window or physical tracking estimate is proved here.

## 6. Conclusion

Under explicit global \(L^\infty\cap W^{1,3}\) profile bounds and the canonical pressure gauge, Calderón–Zygmund theory controls the pressure-gradient contribution to the local similarity-time derivative envelope. This sharpens the list of independent profile quantities needed for the quantitative DSS L3 transfer. It is a conditional estimate only; it constructs neither the DSS profile nor an unforced blow-up solution.

## 7. Divergence-free reduction of the operator count

A sharper prefactor follows by using incompressibility before applying the singular-integral estimate. Since
\[
\partial_j(W_iW_j)=W_j\partial_jW_i
\]
when \(\nabla\cdot W=0\), the pressure source is \(\partial_iJ_i\), where \(J_i=W_j\partial_jW_i\). Thus
\[
\partial_kq=\sum_{i=1}^3R_kR_iJ_i
\]
up to the fixed sign convention. Only three Riesz-transform compositions occur, rather than the nine terms in the direct product-rule estimate. If \(C_{R,3}\) bounds each \(R_kR_i\) on \(L^3\), then
\[
\|J_i\|_3\le \|W\|_\infty\|\nabla W_i\|_3
\le \|W\|_\infty\|\nabla W\|_3,
\]
so
\[
\boxed{\|\nabla q\|_3
\le 3\sqrt3 C_{R,3}\|W\|_\infty\|\nabla W\|_3.}
\]
This improves the sufficient prefactor 6 in the preceding product-rule estimate to \(3\sqrt3\), with the same operator-norm convention. It does not weaken the global \(L^\infty\cap W^{1,3}\) hypotheses or remove the pressure-gauge obligation. The identity applies on \(\mathbb R^3\) and on the torus with the corresponding canonical mean-zero pressure, provided the approximation/decay or periodic assumptions justify the integrations.
## 8. Alternative Sobolev-friendly sufficient hypothesis

There is a second route that makes the pressure itself an ordinary \(L^3\) Riesz-transform expression. Suppose instead that, uniformly for almost every similarity time in one period,
\[
W(s)\in L^6(\mathbb R^3),\qquad \nabla W(s)\in L^6(\mathbb R^3).
\]
Then \(W_iW_j\in L^3\), and the canonical pressure
\[
q=\sum_{i,j}R_iR_j(W_iW_j)
\]
is well-defined in \(L^3\), up to the usual pressure normalization. Its weak derivative is
\[
\partial_kq=\sum_{i,j}R_iR_j\big((\partial_kW_i)W_j+W_i(\partial_kW_j)\big)\in L^3.
\]
The same componentwise estimate and the same factor-6 calculation give
\[
\boxed{
\|\nabla q\|_3\le 6C_{R,3}\|W\|_6\|\nabla W\|_6.
}
\]
Thus one may use the global period envelopes \(A_6^{\rm glob}=\operatorname*{ess\,sup}_{s\in[0,P]}\|W(s)\|_6\) and \(G_6^{\rm glob}=\operatorname*{ess\,sup}_{s\in[0,P]}\|\nabla W(s)\|_6\) to obtain
\[
A_q(R)\le 6C_{R,3}A_6^{\rm glob}G_6^{\rm glob}.
\]
This alternative is useful when a validated profile certificate supplies global \(L^6\) and gradient-\(L^6\) bounds, rather than \(L^\infty\) and gradient-\(L^3\) bounds. It is a different sufficient hypothesis, not an implication between the two pairs of norms.
