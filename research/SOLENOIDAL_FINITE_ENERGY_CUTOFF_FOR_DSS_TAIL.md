# Solenoidal finite-energy cutoff for borderline r^-1 DSS profiles

**Date:** 2026-12-05  
**Status:** Conditional functional-analytic theorem; no nonlinear stability or blow-up conclusion.

## 1. The finite-energy issue

Let \(W\in C^\infty(\mathbb R^3;\mathbb R^3)\) be divergence-free and satisfy
\[
|W(x)|\le C(1+|x|)^{-1},\qquad
\nabla W\in L^2(\mathbb R^3).
\]
Suppose its leading tail is nonzero:
\[
W(r\theta)=r^{-1}A(\theta)+o(r^{-1}),\qquad A\not\equiv0.
\]
Then \(W\notin L^2(\mathbb R^3)\). Therefore the exact global self-similar reconstruction
\[
u_\lambda(x)=\lambda^{-1}W(x/\lambda)
\]
does not itself have finite kinetic energy.

This is not by itself an obstruction to a finite-energy blow-up construction: the profile can be localized at a finite physical matching radius. The important question is whether it can be localized while preserving incompressibility and remaining close in the norm used by the stability theorem.

## 2. Solenoidal cutoff lemma

Choose a smooth radial \(\chi\) with \(\chi=1\) on \(B_1\), \(\chi=0\) outside \(B_2\), and put
\[
\chi_R(x)=\chi(x/R),\qquad A_R=\{R<|x|<2R\}.
\]
Set
\[
g_R=W\cdot\nabla\chi_R.
\]
Since \(\nabla\cdot W=0\),
\[
\nabla\cdot(\chi_R W)=g_R,\qquad
\int_{A_R}g_R\,dx=0.
\]
The zero-mean condition follows because \(\chi_R W\) is compactly supported.

On \(A_R\), the tail bound gives
\[
|g_R|\le CR^{-2},\qquad \|g_R\|_2\le CR^{-1/2}.
\]
The Bogovskii right inverse for divergence on a smooth connected annulus, scaled from the unit annulus, gives \(v_R\in C_c^\infty(A_R;\mathbb R^3)\) satisfying
\[
\nabla\cdot v_R=-g_R,\qquad
\|\nabla v_R\|_2\le C\|g_R\|_2\le CR^{-1/2}.
\]
The constant is independent of \(R\), by dilation invariance of the gradient estimate.

Define
\[
W_R=\chi_R W+v_R.
\]
Then \(W_R\in C_c^\infty(\mathbb R^3;\mathbb R^3)\) and
\[
\nabla\cdot W_R=0.
\]

Furthermore,
\[
\begin{aligned}
\|\nabla(W_R-W)\|_2
&\le \|\nabla W\|_{L^2(|x|>R)}
+\|W\nabla\chi_R\|_2+\|\nabla v_R\|_2\\
&\le o(1)+CR^{-1/2}\longrightarrow0.
\end{aligned}
\]
Here \(\|W\nabla\chi_R\|_2=O(R^{-1/2})\) follows from \(|W|\le C/R\) and \(|\nabla\chi_R|\le C/R\) on an annulus of volume \(O(R^3)\).

Therefore
\[
\boxed{W_R\to W\quad\text{in }\dot H^1(\mathbb R^3).}
\]
Sobolev embedding also gives
\[
\|W_R-W\|_6\le C\|\nabla(W_R-W)\|_2\longrightarrow0.
\]

## 3. Energy cost

Each \(W_R\) has finite \(L^2\) energy. In fact,
\[
\|\chi_R W\|_2^2
\le C\int_0^{2R}\frac{r^2}{(1+r)^2}\,dr
\le CR.
\]
Poincare on \(A_R\) gives
\[
\|v_R\|_2\le CR\|\nabla v_R\|_2\le CR^{1/2}.
\]
Hence
\[
\boxed{\|W_R\|_2^2\le CR.}
\]
For nonzero \(A\), the leading tail gives linear growth of the truncated energy. The energy is finite for every fixed \(R\), though not uniformly bounded as \(R\to\infty\).

Under self-similar scaling,
\[
\|u_{\lambda,R}\|_2^2
=\lambda\|W_R\|_2^2
\le C\lambda R.
\]
Choosing \(R=L/\lambda\) for a fixed physical matching radius \(L\) gives a uniform finite-energy bound \(O(L)\).

## 4. Which stability norms are compatible?

The cutoff error tends to zero in \(\dot H^1\) and \(L^6\). This makes finite-energy approximation compatible with a stability theorem whose smallness topology is \(\dot H^1\), provided all its other hypotheses are also satisfied.

It does not produce smallness in global \(L^2\): the untruncated profile is not in \(L^2\).

It also does not produce smallness in global weak-\(L^3\). For the homogeneous tail \(a=r^{-1}A(\theta)\),
\[
\lim_{\alpha\downarrow0}\alpha^3
\left|\{\,|x|>R:\ |a(x)|>\alpha\,\}\right|
=\frac13\int_{S^2}|A(\theta)|^3\,d\theta.
\]
This is independent of \(R\). Thus moving the cutoff outward does not make the weak-\(L^3\) tail error vanish; smallness in that topology would require small angular amplitude or a different stability formulation.

Also,
\[
\int_{1<|x|<R}|a|^3dx
\asymp \log R\int_{S^2}|A|^3d\theta,
\]
so the tail is not globally \(L^3\).

## 5. Research significance and limitations

The lemma supplies a divergence-free finite-energy approximation to a smooth \(r^{-1}\) DSS profile in the homogeneous energy topology. It avoids the common mistake of using a naive radial cutoff that destroys incompressibility.

It does not establish the nonlinear stability theorem, verify that a particular claimed profile satisfies every hypothesis, or prove finite-time blow-up. The next audit step is to identify the exact perturbation space and all auxiliary weighted bounds in the profile-to-finite-energy stability argument.

**Key verification question:** does the claimed stability theorem accept \(\dot H^1\)-small, compactly supported divergence-free approximations with \(L^2\) energy growing like the cutoff radius, or does it require an additional norm in which the borderline tail error is not small?
