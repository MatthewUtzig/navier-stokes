# Profile-equation control of the similarity-time modulus of the gradient

**Date:** 2026-12-06

**Classification:** exact differentiated profile identity and conditional uniform-L2 modulus estimate. This is a tail-localization bridge, not a profile construction or blow-up theorem.

## 1. Profile equation and differentiated identity

Use the backward similarity variables \(\tau=T-t\), \(s=-\log\tau\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(s,y),\qquad p(t,x)=\tau^{-1}q(s,y).
\]
The unforced profile equation is
\[
\partial_s W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W,
\qquad \nabla\cdot W=0.
\tag{1}
\]
Let \(G=\nabla W\), with the Frobenius tensor norm. Differentiating (1) gives
\[
\partial_sG
=\nu\nabla\Delta W-\nabla[(W\cdot\nabla)W]
-\frac12\nabla[(y\cdot\nabla)W]-\frac12G-\nabla^2q.
\]
The exact drift identity is
\[
\nabla[(y\cdot\nabla)W]=G+(y\cdot\nabla)G.
\]
Thus
\[
\boxed{
\partial_sG
=\nu\nabla\Delta W-\nabla[(W\cdot\nabla)W]
-G-\frac12(y\cdot\nabla)G-\nabla^2q.
}
\tag{2}
\]
The two half-\(G\) contributions are both required. This identity uses the positive similarity drift in (1); changing the convention for \(s\) changes the signs.

## 2. Explicit time-Lipschitz criterion

Assume the following global-in-space bounds are uniform for all \(s\in\mathbb R\):
\[
M=\sup_s\|\nabla W(s)\|_2<\infty,
\quad D_3=\sup_s\|\nabla\Delta W(s)\|_2<\infty,
\]
\[
N=\sup_s\|\nabla[(W\cdot\nabla)W](s)\|_2<\infty,
\quad Y=\sup_s\||y|\,|\nabla^2W(s)|\|_2<\infty,
\]
\[
H_2=\sup_s\|\nabla^2q(s)\|_2<\infty.
\]
Set
\[
D=\nu D_3+N+M+\frac12Y+H_2.
\tag{3}
\]
Equation (2), \(|(y\cdot\nabla)G|\le |y|\,|\nabla G|\), and the triangle inequality imply
\[
\sup_s\|\partial_sG(s)\|_2\le D.
\]
For the continuous representative,
\[
\boxed{\|G(s)-G(t)\|_2\le D|s-t|.}
\tag{4}
\]
No interpolation loss is needed: the differentiated profile equation directly supplies a Lipschitz modulus when the five displayed norms are uniformly bounded.

The nonlinear term can be bounded by
\[
N\le \sup_s\left(
\|\nabla W(s)\|_4^2+
\|W(s)\|_\infty\|\nabla^2W(s)\|_2
\right),
\tag{5}
\]
by differentiating \(W_j\partial_jW_i\) and applying Hölder pointwise.

## 3. Canonical pressure estimate

If \(q\) is the canonical whole-space pressure
\[
q=(-\Delta)^{-1}\partial_i\partial_j(W_iW_j)
\]
with no additional harmonic component having nonzero Hessian, then the Fourier multiplier from \(T=W\otimes W\) to \(\nabla^2q\) has Frobenius operator norm at most one relative to \(\nabla^2T\). Indeed, for \(\omega=\xi/|\xi|\),
\[
\widehat{\nabla^2q}(\xi)
=|\xi|^2(\omega\otimes\omega)
  \big((\omega\otimes\omega):\widehat T(\xi)\big),
\]
and \(|(\omega\otimes\omega):\widehat T|\le|\widehat T|_F\). Hence
\[
\|\nabla^2q\|_2\le\|\nabla^2(W\otimes W)\|_2
\le 2\|\nabla W\|_4^2+2\|W\|_\infty\|\nabla^2W\|_2.
\tag{6}
\]
Combining (5)–(6), with
\[
K=\sup_s\left(\|\nabla W(s)\|_4^2+
\|W(s)\|_\infty\|\nabla^2W(s)\|_2\right),
\]
gives the convenient sufficient bound
\[
D\le \nu D_3+M+\frac12Y+3K.
\tag{7}
\]
If the pressure gauge contains a nontrivial harmonic remainder, its Hessian must be added to \(H_2\); it cannot be silently discarded.

For reference, the three-dimensional Gagliardo–Nirenberg estimate gives
\[
\|\nabla W\|_4^2
\le C_{\rm GN}^2\|\nabla W\|_2^{1/2}
                     \|\nabla^2W\|_2^{3/2}.
\tag{8}
\]
Thus \(K\) can be controlled by \(M\), \(\sup_s\|\nabla^2W\|_2\), and \(\sup_s\|W\|_\infty\), provided those quantities are available with the stated uniformity.

## 4. Feed the modulus into periodic tail tightness

Suppose the profile is relative-periodic:
\[
W(s+P,y)=O\,W(s,O^{-1}y)
\]
for a fixed \(O\in O(3)\). The induced action on \(G=\nabla W\),
\[
(U_OG)(y)=O\,G(O^{-1}y)\,O^T,
\]
is unitary on \(L^2\). The radial exterior projection
\[
Q_R G=\mathbf 1_{\{|y|>R\}}G
\]
is a contraction and commutes with \(U_O\).

Define
\[
A_R=\sup_{s\in[0,P]}\int_{|y|>R}|\nabla W(s,y)|^2\,dy,
\quad
E_R=\int_0^P\int_{|y|>R}|\nabla W(s,y)|^2\,dy\,ds.
\]
If \(M,D>0\), (4) and the twisted-periodic circle lemma yield
\[
\boxed{
E_R\ge A_R\min\left\{\frac P2,\frac{A_R}{4MD}\right\}.
}
\tag{9}
\]
Consequently,
\[
A_R\le 2\sqrt{MD E_R}
\quad\text{when }A_R\le 2MDP,
\qquad
A_R\le\frac{2E_R}{P}
\quad\text{when }A_R\ge 2MDP.
\tag{10}
\]
If \(M<\infty\), then \(E_R\to0\) as \(R\to\infty\) by integrability over one period. Therefore (9) implies
\[
\sup_{s\in[0,P]}\int_{|y|>R}|\nabla W(s,y)|^2\,dy\longrightarrow0.
\tag{11}
\]
This is uniform-in-phase tightness of the gradient energy, a useful input to the finite-energy cutoff and profile-tracking arguments.

## 5. What the candidate certificate must actually supply

The bridge is conditional. A profile/certificate audit must extract uniform-in-\(s\) bounds for:
- \(\|\nabla W\|_2\);
- \(\|\nabla\Delta W\|_2\), or a sufficient third-derivative bound;
- the weighted moment \(\||y|\,|\nabla^2W|\|_2\);
- the nonlinear product norm in (5);
- the canonical pressure Hessian in (6), including the pressure gauge.

A pointwise tail model \(|\nabla^kW(y)|\lesssim |y|^{-1-k}\) for \(k=1,2,3\) makes the displayed exterior integrals finite, but the actual candidate's constants, uniformity in similarity time, core regularity, and pressure normalization must be established from the paper/certificate. The weighted second-derivative moment \(Y\) is particularly important: it controls the unbounded similarity drift after differentiating.

**PROVED:** identities (2), (5), and the conditional bounds (3)–(11), under their stated regularity and pressure-gauge hypotheses.

**NOT ESTABLISHED:** that the Alpöge–Buckmaster candidate satisfies the required uniform bounds, that its missing certificate is correct, or that the resulting profile tracks an admissible physical solution.

**NOT A BLOW-UP RESULT:** this closes a conditional regularity-to-tail-tightness implication only.
