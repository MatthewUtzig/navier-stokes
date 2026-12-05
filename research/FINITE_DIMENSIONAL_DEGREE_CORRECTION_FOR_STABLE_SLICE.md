# Finite-dimensional degree correction for a stable slice

**Date:** 2026-12-05

**Status:** exact conditional Brouwer-degree lemma  
**Target:** obtain an O(cutoff-error) finite-dimensional correction without requiring a differentiable stable-manifold graph or a full spectral decomposition.

## 1. Setup

Let X be a Banach perturbation space with a closed finite-codimensional
subspace K and a finite-dimensional complement E:
\[
X=K\oplus E.
\]
Assume E has a smooth, compactly supported, divergence-free basis in
the application \(X=\dot H^1_\sigma(\mathbb R^3)\). Let
\(F:U_K\times U_E\to E\) be a continuous finite-dimensional
obstruction map. The admissible stable perturbations are the zeros
\[
F(k,\eta)=0,\qquad k\in K,\quad \eta\in E.
\tag{1}
\]
The cutoff perturbation is \(e_R=k_R+e_R^E\), with
\[
\|e_R\|_X\le\varepsilon_R,\qquad
\|k_R\|_X+\|e_R^E\|_X\le C_P\varepsilon_R.
\tag{2}
\]

## 2. Quantitative degree lemma

Suppose \(F(0,0)=0\) and there are constants \(a,b,\delta>0\) such
that, whenever \(\|k\|_X,\|\eta\|_E<\delta\),
\[
\boxed{
\langle F(k,\eta),\eta\rangle_E
\ge a\|\eta\|_E^2-b\|k\|_X\|\eta\|_E.
}
\tag{3}
\]
Choose \(M>b/a\). For \(0<\|k\|_X<\delta/M\), let
\(r_k=M\|k\|_X\). On the boundary \(\|\eta\|_E=r_k\),
\[
\langle F(k,\eta),\eta\rangle_E
\ge M(aM-b)\|k\|_X^2>0.
\tag{4}
\]
Consider the homotopy
\[
H_\tau(\eta)=(1-\tau)\eta+\tau F(k,\eta),
\qquad 0\le\tau\le1.
\]
Equation (4) implies
\(\langle H_\tau(\eta),\eta\rangle_E>0\) on
\(\partial B_E(0,r_k)\) for every \(\tau\). Thus the homotopy has no
boundary zero and
\[
\deg(F(k,\cdot),B_E(0,r_k),0)
=\deg(I,B_E(0,r_k),0)=1.
\]
Brouwer degree therefore supplies a zero \(\eta_k\) with
\[
\boxed{\|\eta_k\|_E\le M\|k\|_X.}
\tag{5}
\]
For k=0, take \(\eta_0=0\). The lemma gives existence, not uniqueness.

## 3. Consequence for finite-energy cutoff data

Set
\[
\widetilde e_R=k_R+\eta_{k_R}.
\]
Then \(F(k_R,\eta_{k_R})=0\), and
\[
\|\widetilde e_R\|_X
\le (1+M)\|k_R\|_X
\le C\varepsilon_R.
\tag{6}
\]
The correction relative to the localized datum is
\[
h_R=\widetilde e_R-e_R=\eta_{k_R}-e_R^E\in E,
\]
so \(\|h_R\|_X\le C\varepsilon_R\). If E is spanned by
\(C_{c,\sigma}^\infty\) fields, h_R is smooth, compactly supported,
and divergence-free. Consequently, an
\(\varepsilon_R=O(R^{-1/2})\) cutoff remains within
\(O(R^{-1/2})\) of the reference profile after stable-slice
correction, while the physical initial datum remains finite-energy.

## 4. A sufficient near-identity condition

A useful way to verify (3) is to precondition the obstruction map so
that
\[
F(k,\eta)=\eta+G(k,\eta)
\]
and establish
\[
\|G(k,\eta)\|_E
\le C\big(\|k\|_X+\|\eta\|_E^2\big).
\tag{7}
\]
Then
\[
\langle F(k,\eta),\eta\rangle
\ge \|\eta\|^2
-C\|k\|\|\eta\|-C\|\eta\|^3.
\]
For \(\|\eta\|\le(2C)^{-1}\), this implies (3) with
\(a=1/2\) and \(b=C\). Such a representation often follows after
preconditioning by an invertible finite-dimensional linearization,
but it must be proved for the actual obstruction map.

## 5. Exact proof obligations for the DSS stability application

The lemma applies to the blow-up construction only if the stability
argument supplies:

1. A finite-dimensional obstruction map F whose zeros are exactly
   the required admissible perturbations.
2. Continuity of F on the relevant K-by-E neighborhood.
3. The uniform radial coercivity estimate (3), or a verified
   near-identity estimate such as (7).
4. A complement E in the exact perturbation space. The
   compactly-supported complement proposition supplies such an E
   when compactly supported divergence-free fields are dense.
5. A smallness radius compatible with the profile stability theorem.

A finite-codimensional label alone does not imply (3). If the paper
only proves existence of some admissible point in a fixed ball, without
a radius proportional to \(\|k\|\), the O(cutoff-error) conclusion
does not follow.

## 6. Scope

This is a conditional finite-dimensional topological lemma. It can
replace a C1 graph argument when a quantitative degree/coercivity
estimate is available. It does not construct the obstruction map,
verify that the DSS paper satisfies (3), establish nonlinear
stability, or prove Navier–Stokes blow-up.

**Classification:** exact conditional functional-analytic result;
paper-specific hypotheses unverified.
