# Finite-codimensional stable-slice correction for cutoff DSS data

**Date:** 2026-12-05

**Status:** conditional functional-analytic lemma; paper-specific transversality remains to be checked  
**Target:** preserve smoothness, compact support, finite energy, and small \(\dot H^1\) distance while enforcing finitely many stability constraints.

## 1. Setup

Let
\[
X=\dot H^1_\sigma(\mathbb R^3)
\]
be the divergence-free homogeneous Sobolev space, with norm
\(\|w\|_X=\|\nabla w\|_{L^2}\). Let \(W\) be a reference DSS profile,
and let \(U_R\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) be the
divergence-free finite-energy approximation constructed by the cutoff
lemma. Write
\[
e_R=U_R-W,\qquad
\|e_R\|_X\le \varepsilon_R,\qquad
\varepsilon_R=C R^{-1/2}+\delta_R,\quad \delta_R\to0.
\tag{1}
\]
The profile W need not be in L²; the actual datum U_R is in L².

Finite-codimensional stability results typically require the initial
perturbation to satisfy finitely many constraints, or to lie on a
finite-codimensional stable manifold. The cutoff error e_R need not
satisfy those constraints automatically.

## 2. Exact correction for a linear stable slice

Suppose the admissible linear slice is
\[
K=\ker L,\qquad L:X\to\mathbb R^N
\]
for a bounded surjective linear map. Let
\[
E=\operatorname{span}\{\phi_1,\ldots,\phi_N\}
\subset C_{c,\sigma}^\infty(\mathbb R^3)
\]
and assume \(L|_E:E\to\mathbb R^N\) is an isomorphism. In the chosen
basis, let \(A_{ij}=L_i(\phi_j)\), so A is invertible.

Define
\[
c_R=-A^{-1}L(e_R),\qquad
h_R=\sum_{j=1}^N(c_R)_j\phi_j,\qquad
\widetilde e_R=e_R+h_R.
\]
Then
\[
L(\widetilde e_R)=L(e_R)+Ac_R=0,
\]
so \(\widetilde e_R\in K\). Moreover,
\[
|c_R|\le \|A^{-1}\|\,\|L\|\,\varepsilon_R,
\qquad
\|h_R\|_X\le C_E\varepsilon_R,
\]
and hence
\[
\boxed{\|\widetilde e_R\|_X\le
(1+C_E)\varepsilon_R=O(R^{-1/2})+\!O(\delta_R).}
\tag{2}
\]
This is an exact finite-dimensional correction; it does not require
knowing the full spectrum of the linearized PDE.

## 3. Nonlinear stable-manifold version

A nonlinear version is available if the stability theorem supplies a
local \(C^1\) stable manifold \(\mathcal M\subset X\) through zero,
with tangent space \(K=T_0\mathcal M\), and a compactly supported
divergence-free complement E such that \(X=K\oplus E\) with bounded
projections.

By the local graph representation, after shrinking the neighborhood,
\[
\mathcal M=\{k+\Phi(k):k\in K,\ \|k\|_X<r\},
\]
where \(\Phi:K\to E\) is \(C^1\), \(\Phi(0)=0\), and
\(D\Phi(0)=0\). Write \(e_R=k_R+e_R^E\) using the bounded splitting,
and set
\[
\widetilde e_R=k_R+\Phi(k_R)\in\mathcal M.
\]
Local boundedness of \(D\Phi\) gives
\[
\|\widetilde e_R\|_X\le C_{\mathcal M}\|e_R\|_X
=O(R^{-1/2})+\!O(\delta_R).
\tag{3}
\]
The correction relative to the cutoff datum is
\[
h_R=\widetilde e_R-e_R=\Phi(k_R)-e_R^E\in E.
\]
Thus the correction is finite-dimensional and has
\(\|h_R\|_X=O(\varepsilon_R)\). If the graph has additional \(C^{1,1}\)
regularity, \(D\Phi(0)=0\) improves the graph term to
\(\|\Phi(k_R)\|_X=O(\|k_R\|_X^2)\); this stronger rate is not needed.
## 4. Preservation of admissible initial data

The corrected physical datum is
\[
U_R^{\mathrm{stab}}=U_R+h_R.
\]
If every basis vector \(\phi_j\) is smooth, compactly supported, and
divergence-free, then so is \(h_R\). Therefore
\(U_R^{\mathrm{stab}}\) remains smooth, compactly supported, exactly
divergence-free, and finite-energy. Equations (2) or (3) preserve the
small \(\dot H^1\) perturbation size needed by the stability theorem.

The distinction between the profile and the datum is important:
\(W\) may fail to be in L², but \(U_R\) and
\(U_R^{\mathrm{stab}}\) are in L² for every finite R. The argument uses
\(\dot H^1\) only for the perturbation relative to W.

## 5. Exact hypotheses that must be checked in the blow-up paper

This lemma does not establish that the Alpöge–Buckmaster stability
theorem has the required structure. An independent audit must determine:

1. Whether the admissible set is a linear finite-codimensional slice or
   a \(C^1\) nonlinear stable manifold.
2. The precise perturbation space and norm; the projection/splitting
   must be bounded in that space.
3. Whether the finite-dimensional complement can be spanned by
   \(C_c^\infty\), divergence-free fields. Smoothness alone is not
   enough to preserve compact support.
4. Whether the constraint map is surjective and the restriction to E
   is invertible, or the nonlinear graph theorem supplies the stated
   local splitting.
5. Whether additional symmetries, phase conditions, or modulation
   parameters impose further constraints.
6. Whether the resulting corrected datum lies in the exact small
   neighborhood required by the nonlinear stability argument.

If the unstable directions are not compactly supported, the conclusion
about compactly supported data does not follow from this lemma without
an additional localization-and-reprojection argument.

## 6. Consequence and limitation

Combining the divergence-free cutoff rate with a bounded finite-rank
stable-slice correction gives a corrected datum whose \(\dot H^1\)
distance from the reference profile remains \(O(R^{-1/2})\), while
preserving finite energy and compact support under the stated
compact-support hypothesis on E.

This isolates a concrete proof obligation between profile localization
and nonlinear stability. It does not prove that the paper's actual
stable manifold has the required compactly supported complement, does
not construct the DSS profile, and does not prove finite-time blow-up.

**Classification:** conditional finite-dimensional correction lemma;
the paper-specific stable-slice hypotheses remain unverified.
