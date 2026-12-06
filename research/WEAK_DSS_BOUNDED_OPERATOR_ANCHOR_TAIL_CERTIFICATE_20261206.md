# Finite-anchor spatial-tail certificates after bounded Hodge operators

**Date:** 2026-12-06  
**Status:** Conditional Hilbert-triple lemma; exact constants and rational checks. Not a profile-existence or blow-up theorem.

## 1. Purpose

A spatial tail estimate for a field does not automatically pass pointwise through a nonlocal Riesz transform. The correct statement uses boundedness on L2 together with temporal compactness/modulus. This note gives a finite-anchor certificate that avoids any false support-locality claim.

Let V be a Hilbert space densely and continuously embedded in H, with H identified with its pivot-space dual, and let V' be the dual of V. Suppose on a bounded interval I_j of length h_j,
\[
F\in L^2(I_j;V)\cap H^1(I_j;V').
\]
Use the continuous H-valued representative. Put
\[
A_j=\int_{I_j}\|F_s\|_{V'}^2 ds,\qquad
B_j=\int_{I_j}\|F\|_V^2 ds.
\]
For any anchor s_j in I_j at which F(s_j) belongs to V, the Hilbert-triple energy identity gives
\[
\sup_{s\in I_j}\|F(s)-F(s_j)\|_H
\le 2^{5/4}(A_j B_j)^{1/4}
\]
provided the anchor is selected with \(\|F(s_j)\|_V^2\le 3B_j/h_j\). Such an anchor exists by Markov's inequality.

Let T:H→H be any bounded linear operator, and let P_R be multiplication by the indicator of the spatial exterior \(|y|>R\), an orthogonal projection on H. Then
\[
\boxed{
\sup_{s\in I_j}\|P_R T F(s)\|_H
\le
2^{5/4}\|T\|(A_jB_j)^{1/4}
+\|P_R T F(s_j)\|_H.
}
\tag{1}
\]
More generally, any chosen anchor with a certified temporal oscillation bound \(\sup_{s\in I_j}\|F(s)-F(s_j)\|_H\le\varepsilon_j\) gives
\[
\sup_{s\in I_j}\|P_R T F(s)\|_H
\le \|T\|\varepsilon_j+\|P_R T F(s_j)\|_H.
\tag{2}
\]

## 2. Proof

For each s, boundedness of T and contractivity of P_R imply
\[
\begin{aligned}
\|P_R T F(s)\|_H
&\le \|P_R T(F(s)-F(s_j))\|_H
  +\|P_R T F(s_j)\|_H\\
&\le \|T\|\|F(s)-F(s_j)\|_H
  +\|P_R T F(s_j)\|_H.
\end{aligned}
\]
The Hilbert-triple identity, with \(G=F-F(s_j)\), yields
\[
\|G(s)\|_H^2
\le 2 A_j^{1/2}\left(\int_{I_j}\|G\|_V^2 ds\right)^{1/2}.
\]
Since \(\|F(s_j)\|_V^2\le3B_j/h_j\),
\[
\int_{I_j}\|G\|_V^2 ds
\le2B_j+2h_j\|F(s_j)\|_V^2
\le8B_j.
\]
Thus \(\sup_s\|G(s)\|_H^2\le4\sqrt2\sqrt{A_jB_j}\), giving the factor \(2^{5/4}\) in (1). This proves both bounds.

## 3. Application to Hodge/Riesz observables

In three dimensions, components of \(\nabla u\) are order-zero Fourier multipliers of vorticity \(\Omega\), with L2 operator norm at most one under the standard Fourier convention. Thus, if the co-dilated vorticity satisfies the Hilbert-triple hypotheses and a finite anchor tail \(\|1_{|y|>R}\mathcal R\Omega(s_j)\|_2\) is certified, (1) propagates that tail uniformly across the phase interval to the corresponding strain/velocity-gradient observable.

The same result applies to any other order-zero L2-bounded Hodge projection or Riesz-transform combination, but only when its actual input field is the F satisfying the stated Hilbert-triple regularity. For a pressure observable, one must identify the correct source (for example a derivative of \(W\otimes W\)) and independently verify that source's V/H/V' hypotheses and the operator norm. The lemma does not turn an L2 tail for W into a pressure-gradient tail by locality; Riesz transforms are nonlocal.

## 4. Compactness corollary

If F is continuous from a compact phase interval into H, then \(\{TF(s):s\in[0,P]\}\) is compact in H. Every compact subset of L2 has uniformly small spatial tails: cover it by finitely many H-balls of radius epsilon/2, choose a radius making each center's exterior tail at most epsilon/2, and take the maximum radius. This gives qualitative uniform tail tightness for TF.

The finite-anchor estimate (1) is stronger operationally because it exposes a certificate: local A_j,B_j enclosures, an operator-norm bound, and one exterior-tail receipt per anchor. It is still conditional on the Hilbert-triple data and does not give a universal algebraic decay rate in R.

## 5. Claim boundary

This result can help propagate phase-uniform L2 tightness from a weak-DSS vorticity profile to order-zero Hodge observables. It does not prove pointwise decay, pressure-gradient decay without the correct derivative-source hypotheses, weak-DSS profile existence, stability of a profile under perturbations, smooth finite-energy initial-data reconstruction, or finite-time blow-up.

No PDE simulation, numerical profile, Lean proof, or fleet job is claimed. The P=NP work has no demonstrated implication for these analytic compactness steps; finite rational optimization of anchor budgets is a certificate-search task only.
