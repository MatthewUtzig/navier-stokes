# Divergence-free finite-energy cutoff for a \(1/r\) DSS velocity tail

**Date:** 2026-12-05

**Status:** Conditional analytic cutoff lemma. A smooth divergence-free field with a \(1/r\) tail can be replaced by a smooth compactly supported divergence-free field that agrees with it on a prescribed inner ball, has finite kinetic energy, and differs by \(O(R^{-1/2})\) in the homogeneous \(H^1\) seminorm. The proof uses a bounded right inverse of divergence on a fixed reference annulus. This does not prove that the truncated data remain on a nonlinear blow-up stable manifold.

## 1. Hypotheses

Let \(W\in C^\infty(\mathbb R^3;\mathbb R^3)\) satisfy
\[
\nabla\cdot W=0.
\]
Assume that for \(|x|\ge R_0\),
\[
|W(x)|\le C_0|x|^{-1},
\qquad
|\nabla W(x)|\le C_1|x|^{-2}.
\tag{1}
\]
Assume also that \(W\) and \(\nabla W\) are locally square-integrable, which follows from global smoothness.

Choose a smooth radial cutoff \(\chi\) with \(\chi(\rho)=1\) for \(\rho\le1\) and \(\chi(\rho)=0\) for \(\rho\ge2\), and set
\[
\chi_R(x)=\chi(|x|/R),
\qquad
A_R=\{x:R<|x|<2R\}.
\]
The naive cutoff \(\chi_RW\) is not divergence-free:
\[
g_R:=\nabla\cdot(\chi_RW)=\nabla\chi_R\cdot W.
\tag{2}
\]
By (1), \(g_R\) is supported in \(A_R\) and
\[
|g_R(x)|\le C R^{-2},
\qquad
\|g_R\|_{L^2(A_R)}\le C R^{-1/2}.
\tag{3}
\]

## 2. Compatibility for the divergence correction

The source \(g_R\) has zero mean on the annulus. Indeed, by the divergence theorem,
\[
\begin{aligned}
\int_{A_R}g_R\,dx
&=\int_{A_R}\nabla\cdot(\chi_RW)\,dx\\
&=\int_{\partial A_R}\chi_RW\cdot n\,dS\\
&=-\int_{|x|=R}W\cdot n\,dS=0.
\end{aligned}
\tag{4}
\]
The outer boundary contributes zero because \(\chi_R=0\) there; the inner flux is zero because \(W\) is smooth and divergence-free on the entire ball \(B_R\).

Let \(A_1=\{1<|y|<2\}\), and define the rescaled source
\[
h_R(y)=R^2g_R(Ry).
\]
Equation (3) gives \(\|h_R\|_{L^2(A_1)}\le C\), and (4) gives \(\int_{A_1}h_R=0\).

Use a bounded right inverse of divergence on the fixed connected Lipschitz annulus:
\[
\mathcal B:L^2_0(A_1)\longrightarrow H^1_0(A_1;\mathbb R^3),
\qquad
\nabla\cdot\mathcal B h=h,
\qquad
\|\nabla\mathcal B h\|_2\le C_{\mathcal B}\|h\|_2.
\tag{5}
\]
For smooth compactly supported data, choose the standard smooth version of this right inverse. Put \(z=\mathcal B h_R\) and scale back by
\[
z_R(x)=R^{-1}z(x/R).
\]
Then
\[
\nabla\cdot z_R(x)
=R^{-2}(\nabla\cdot z)(x/R)
=R^{-2}h_R(x/R)
=g_R(x),
\]
and
\[
\|\nabla z_R\|_{L^2(A_R)}
=R^{-1/2}\|\nabla z\|_{L^2(A_1)}
\le C R^{-1/2}.
\tag{6}
\]
Also \(\|z_R\|_2=R^{1/2}\|z\|_2<\infty\), and \(z_R\) is supported in \(A_R\).

## 3. Compactly supported divergence-free approximation

Define
\[
W_R=\chi_RW-z_R.
\tag{7}
\]
Then:
- \(\nabla\cdot W_R=g_R-g_R=0\);
- \(W_R=W\) on \(B_R\), because \(\chi_R=1\) and \(z_R\) is supported in \(A_R\);
- \(W_R=0\) outside \(B_{2R}\);
- \(W_R\) is smooth when the smooth right inverse in (5) is used;
- \(W_R\in L^2(\mathbb R^3)\), so it has finite kinetic energy.

The homogeneous \(H^1\) error obeys
\[
\begin{aligned}
\|\nabla(W_R-W)\|_2
&\le
\|(1-\chi_R)\nabla W\|_2
+\|(\nabla\chi_R)\otimes W\|_2
+\|\nabla z_R\|_2\\
&\le C R^{-1/2}.
\end{aligned}
\tag{8}
\]
For the first term, use
\[
\int_{|x|>R}|\nabla W|^2\,dx
\le C\int_R^\infty r^{-4}r^2\,dr
\le C R^{-1}.
\]
For the cutoff-gradient term, \(|\nabla\chi_R|\le C/R\) and \(|W|\le C/R\) on \(A_R\), so its squared \(L^2\) norm is \(O(R^{-1})\). The correction term is (6).

The truncated field's kinetic energy is finite but need not be uniformly bounded in \(R\):
\[
\|W_R\|_2\le C R^{1/2}.
\tag{9}
\]
This is not a contradiction: finite-energy initial data require each chosen \(W_R\) to have finite \(L^2\) norm, not a uniform \(L^2\) bound along the approximation sequence.

## 4. Consequence and exact limitation

The construction gives smooth, compactly supported, divergence-free data that agree exactly with the \(1/r\)-tail profile on an arbitrarily large inner ball and converge to it in the homogeneous \(H^1\) seminorm at rate \(R^{-1/2}\).

This is useful for a finite-energy matching argument **only if** the nonlinear stability or stable-manifold theorem is formulated in a topology in which the \(O(R^{-1/2})\) homogeneous-\(H^1\) error is admissible and the growing \(L^2\) norm in (9) is allowed. If the theorem requires smallness in the full inhomogeneous \(H^1\) norm or a uniform kinetic-energy bound, this lemma alone does not meet that requirement.

It also does not cancel unstable modes. If the profile has a finite-dimensional unstable subspace, a separate transversality/stable-manifold argument must tune compactly supported perturbations while preserving the divergence-free constraint.

**Classification:** a divergence-corrected cutoff lemma for a smooth \(1/r\)-tail profile. It supplies compactly supported finite-energy approximants and a sharp \(R^{-1/2}\) homogeneous-gradient error, but does not prove persistence of blow-up under truncation.
