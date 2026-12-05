# Compact solenoidal density makes the stable-manifold correction directions automatic

**Date:** 2026-12-05

**Status:** Functional-analytic lemma simplifying the conditional compact-cutoff stable-manifold bridge. In the standard homogeneous divergence-free Sobolev space, the compact-support spanning condition follows from the ordinary regular-value/surjectivity hypothesis; it need not be imposed separately.

## 1. The redundant-looking hypothesis

The companion note STABLE_MANIFOLD_CORRECTION_FOR_COMPACT_DSS_CUTOFFS.md considers a \(C^1\) constraint map
\[
\mathcal F:U\subset X\longrightarrow\mathbb R^N,
\qquad \mathcal F(W)=0,
\]
and assumes
\[
D\mathcal F(W):X\longrightarrow\mathbb R^N
\quad\hbox{is surjective}.
\tag{1}
\]
It then separately assumes that there are compactly supported divergence-free fields \(g_1,\ldots,g_N\) for which
\[
A_{ij}=D\mathcal F_i(W)[g_j]
\tag{2}
\]
is invertible.

For the standard space
\[
X=\dot H^1_\sigma(\mathbb R^3)
:=\overline{C^\infty_{c,\sigma}(\mathbb R^3)}^{\ \|\nabla\cdot\|_{L^2}},
\]
the second assumption is automatic from (1).

## 2. Density-surjectivity lemma

**Lemma.** Let \(X\) be a Banach space, \(D\subset X\) a dense linear subspace, and \(L:X\to\mathbb R^N\) a continuous surjective linear map. Then
\[
L(D)=\mathbb R^N.
\]
In particular, there exist \(g_1,\ldots,g_N\in D\) such that
\[
L(g_j)=e_j,\qquad 1\le j\le N,
\]
where \(e_j\) are the standard basis vectors of \(\mathbb R^N\). Thus the matrix \(A_{ij}=L_i(g_j)\) is exactly the identity.

**Proof.** Since \(L\) is onto, for each \(y\in\mathbb R^N\) choose \(x\in X\) with \(Lx=y\). Density gives a sequence \(d_k\in D\) with \(d_k\to x\) in \(X\). Continuity gives
\[
L(d_k)\longrightarrow L(x)=y.
\]
Hence \(L(D)\) is dense in \(\mathbb R^N\). It is also a linear subspace. Every linear subspace of a finite-dimensional normed space is closed, so \(L(D)=\mathbb R^N\). Choose a preimage in \(D\) of each \(e_j\). \(\square\)

For \(X=\dot H^1_\sigma(\mathbb R^3)\), take \(D=C^\infty_{c,\sigma}(\mathbb R^3)\), which is dense by the definition of the space. Applying the lemma to \(L=D\mathcal F(W)\) gives compactly supported solenoidal correction directions with \(A=I_N\).

## 3. Consequence for the implicit-function correction

Set
\[
G(c)=\sum_{j=1}^N c_jg_j.
\]
Then
\[
D_c\big[\mathcal F(W+G(c))\big]_{c=0}=I_N.
\]
The finite-dimensional implicit-function theorem therefore applies without a separate compact-support transversality assumption. For cutoffs \(W_R\to W\) in \(X\), it gives coefficients
\[
|c_R|\le C\|W_R-W\|_X.
\]
In particular, if the divergence-corrected \(1/r\)-tail cutoff obeys
\[
\|W_R-W\|_{\dot H^1}=O(R^{-1/2}),
\]
then the corrected data
\[
U_R=W_R+G(c_R)
\]
satisfy \(\mathcal F(U_R)=0\) and \(|c_R|=O(R^{-1/2})\). Since the \(g_j\) are fixed compactly supported smooth solenoidal fields, \(U_R\) remains smooth, compactly supported, divergence-free, and of finite kinetic energy.

Choosing \(L(g_j)=e_j\) makes the finite-dimensional derivative matrix exactly \(I_N\); it avoids a separate matrix-conditioning estimate. The constants in the local implicit-function theorem can still depend on the selected \(g_j\), the neighborhood, and the modulus of continuity of \(D\mathcal F\).

## 4. Exact scope and caveats

This removes one independent hypothesis, not the central PDE difficulty.

The Navier–Stokes application still needs:
1. an actual nonlinear stable manifold or constraint map \(\mathcal F\) in the chosen topology;
2. \(C^1\) regularity of that map near the DSS profile;
3. surjectivity of \(D\mathcal F(W)\);
4. the cutoff convergence in the same topology;
5. a theorem showing that the resulting stable-manifold data generate the required smooth solution and retain the singular profile asymptotics.

If the actual stability space is a weighted, inhomogeneous, or profile-specific Banach space, density of \(C^\infty_{c,\sigma}\) must be proved in that exact space. The argument above is automatic only when the compactly supported solenoidal fields are dense there. The standard \(\dot H^1_\sigma\) space has this property by construction.

The result does not prove that the Alpöge–Buckmaster profile exists, that its stable manifold exists, or that the missing numerical certificate is valid. It strengthens the conditional finite-energy matching route by showing that, in \(\dot H^1_\sigma\), compact-support transversality is a consequence of the usual surjective derivative condition.

**Classification:** rigorous functional-analysis lemma; conditional application to a hypothetical finite-codimension DSS blow-up stable manifold.
