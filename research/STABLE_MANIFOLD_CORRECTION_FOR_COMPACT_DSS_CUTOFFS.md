# Finite-codimension stable-manifold correction for compact DSS tail cutoffs

**Date:** 2026-12-05

**Status:** Conditional transversality theorem. If a nonlinear stable manifold is a \(C^1\) finite-codimension submanifold in a topology controlled by the cutoff error, and compactly supported divergence-free directions span its normal space, then the divergence-free compact cutoff from the preceding lemma can be corrected by \(O(R^{-1/2})\) compactly supported perturbations to lie exactly on that manifold. This provides a precise bridge from tail truncation to stable-manifold data; it does not establish the PDE stable manifold or prove blow-up.

## 1. Abstract setting

Let \(X\) be a Banach space of divergence-free vector fields, and let \(W\in X\) be the limiting profile datum. Let
\[
\mathcal F:U\subset X\longrightarrow\mathbb R^N
\]
be \(C^1\) on a neighborhood \(U\) of \(W\), with
\[
\mathcal F(W)=0,
\qquad
D\mathcal F(W):X\longrightarrow\mathbb R^N
\quad\text{surjective}.
\tag{1}
\]
The local stable manifold is represented by
\[
\mathcal M=\{x\in U:\mathcal F(x)=0\}.
\]
Assume that there are smooth compactly supported divergence-free fields \(g_1,\ldots,g_N\in X\) for which the matrix
\[
A_{ij}=D\mathcal F_i(W)[g_j]
\tag{2}
\]
is invertible. This is the compact-support transversality condition: compactly supported solenoidal perturbations can independently correct all \(N\) unstable/stable-manifold constraints.

Define \(G:\mathbb R^N\to X\) by
\[
G(c)=\sum_{j=1}^N c_jg_j.
\]
Then \(D_c\mathcal F(W+G(c))|_{c=0}=A\).

## 2. Quantitative implicit-function correction

Let \(W_R\in X\) be a family of smooth compactly supported divergence-free cutoffs satisfying
\[
\|W_R-W\|_X\le C_0R^{-1/2}.
\tag{3}
\]
For the divergence-corrected \(1/r\)-tail cutoff proposed in [PR #244](https://github.com/MatthewUtzig/navier-stokes/pull/244), (3) is supplied in \(X=\dot H^1_\sigma\) by the compact cutoff construction. Assume \(W_R\in U\) for all sufficiently large \(R\).

Consider
\[
\Phi(x,c)=\mathcal F(x+G(c)).
\]
At \((W,0)\), \(\Phi(W,0)=0\) and the derivative in \(c\) is the invertible matrix \(A\). The finite-dimensional implicit-function theorem gives neighborhoods and a \(C^1\) map \(c=\psi(x)\), with \(\psi(W)=0\), such that
\[
\mathcal F(x+G(\psi(x)))=0.
\tag{4}
\]
Since \(\psi\) is locally Lipschitz,
\[
|c_R|:=|\psi(W_R)|
\le C_1\|W_R-W\|_X
\le C_2R^{-1/2}.
\tag{5}
\]
Set
\[
U_R=W_R+G(c_R).
\tag{6}
\]
Then \(\mathcal F(U_R)=0\), and
\[
\|U_R-W\|_X
\le \|W_R-W\|_X+\|G\|\,|c_R|
\le C_3R^{-1/2}.
\tag{7}
\]

Because each \(g_j\) is smooth, compactly supported, and divergence-free, \(U_R\) is also smooth, compactly supported, and divergence-free. If the supports of the \(g_j\) lie in one fixed ball, then for sufficiently large \(R\), \(\operatorname{supp}U_R\subset B_{2R}\). Each \(U_R\) has finite kinetic energy.

## 3. Application to a \(1/r\) tail

For a smooth divergence-free profile with
\[
|W(x)|=O(|x|^{-1}),
\qquad
|\nabla W(x)|=O(|x|^{-2}),
\]
the compact cutoff construction proposed in [PR #244](https://github.com/MatthewUtzig/navier-stokes/pull/244) constructs \(W_R\) with
\[
\|W_R-W\|_{\dot H^1}=O(R^{-1/2}),
\qquad
W_R\in C^\infty_{c,\sigma}(\mathbb R^3).
\]
If the actual nonlinear stable manifold is \(C^1\) in this homogeneous-\(H^1\) topology and satisfies the compact-support transversality condition (2), the implicit-function correction produces \(U_R\in\mathcal M\cap C^\infty_{c,\sigma}\) with
\[
\|U_R-W\|_{\dot H^1}=O(R^{-1/2}).
\]
This is the precise conditional mechanism by which a non-\(L^2\) \(1/r\) profile tail could be replaced by smooth compactly supported finite-energy data while retaining the finite-codimension constraints.

The result is compatible with a growing kinetic energy along the approximating sequence. The cutoff lemma gives \(\|W_R\|_2=O(R^{1/2})\); the fixed compact corrections \(G(c_R)\) do not change finiteness of the \(L^2\) norm for any chosen \(R\). A uniform \(L^2\) bound is not proved.

## 4. Proof obligations for a Navier–Stokes application

The abstract theorem becomes useful for blow-up only after all of the following are established for the actual profile problem:

1. The nonlinear stable manifold is a \(C^1\) finite-codimension submanifold in a topology controlled by the cutoff error.
2. The stable-manifold constraint map \(\mathcal F\) is defined on a neighborhood containing the cutoff approximants.
3. Compactly supported divergence-free directions \(g_j\) make the matrix (2) invertible.
4. The divergence-free cutoff error is small in that same topology. The current cutoff lemma supplies this in \(\dot H^1\), not automatically in an arbitrary weighted or inhomogeneous norm.
5. The stable-manifold trajectories correspond to genuine smooth Navier–Stokes solutions up to the singular time and retain the claimed profile asymptotics.
6. The resulting initial data satisfy the exact finite-energy and smoothness conditions of the unforced Clay problem.

If the actual stability norm is stronger than \(\dot H^1\), the cutoff estimate must be upgraded; the \(O(R^{-1/2})\) homogeneous-gradient bound cannot simply be substituted for an \(H^1\), weighted, or critical Besov bound.

**Classification:** a finite-dimensional implicit-function theorem for compactly supported correction directions. It converts a quantitative divergence-free cutoff approximation into exact stable-manifold data, conditional on transversality and the existence of the nonlinear stable manifold. It does not prove those PDE hypotheses.
