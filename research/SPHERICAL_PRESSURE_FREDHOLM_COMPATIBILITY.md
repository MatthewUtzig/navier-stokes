# Spherical pressure Fredholm condition for a degree -1 profile tail

**Date:** 2026-12-05  
**Status:** necessary compatibility condition under a differentiated homogeneous-tail ansatz; not a profile-existence or blow-up theorem.

## 1. Setup

Let
\[
a(y)=r^{-1}A(n),\qquad r=|y|,\quad n=y/r,
\]
where A is a sufficiently smooth vector field on S^2. Assume a is divergence-free. In radial/tangential components this is
\[
A_r+\operatorname{div}_{S^2}A_T=0.
\]
Suppose the pressure has a homogeneous leading term
\[
q(y)=r^{-2}Q(n)+o(r^{-2}),
\]
with enough differentiated decay to substitute into the pressure Poisson equation
\[
-\Delta q=\partial_i a_j\,\partial_j a_i.
\]

## 2. Angular form of the pressure source

Let P=I-n\otimes n be the tangent projection and let D_S A denote the tangential derivative of A as an ambient vector-valued map on S^2. The Euclidean derivative matrix of a is
\[
\nabla a=r^{-2}M_A(n),\qquad
M_A=-A\otimes n+(D_S A)P.
\]
Here the convention is (\nabla a)_{ij}=\partial_j a_i. Consequently
\[
\partial_i a_j\,\partial_j a_i
=\operatorname{tr}((\nabla a)^2)
=r^{-4}\operatorname{tr}(M_A(n)^2).
\]
For a scalar homogeneous function r^\alpha Q(n),
\[
\Delta(r^\alpha Q)=r^{\alpha-2}
\big(\alpha(\alpha+1)Q+\Delta_{S^2}Q\big).
\]
At alpha=-2 this gives the necessary angular pressure equation
\[
\boxed{(\Delta_{S^2}+2)Q=-G_A,\qquad
G_A(n):=\operatorname{tr}(M_A(n)^2).}
\]

## 3. Fredholm solvability condition

With the standard convention \(\Delta_{S^2}Y_{\ell m}=-\ell(\ell+1)Y_{\ell m}\), the kernel of \(\Delta_{S^2}+2\) is precisely the degree-one spherical harmonics. Since this operator is self-adjoint on L^2(S^2), a necessary (and, for smooth G_A, sufficient) condition for a smooth Q to solve the displayed angular equation is
\[
\boxed{\int_{S^2}G_A(n)\,n_k\,dS(n)=0,
\qquad k=1,2,3.}
\]
This is a concrete pressure compatibility test on any proposed leading angular velocity A. It is not implied merely by the divergence-free constraint. If it fails, no homogeneous pressure coefficient Q of degree -2 can satisfy the leading pressure Poisson equation with this A.

When it holds, Q is determined only up to addition of a degree-one spherical harmonic; the pressure normalization / gauge and the remaining profile equations must fix or quotient this kernel. Do not silently invert \(\Delta_{S^2}+2\) without handling this nullspace.

## 4. Coupling to the resonant degree -3 correction

For the backward similarity equation
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\Delta W,
\]
the degree -3 coefficient C in
\[
W=a+r^{-3}C(s,n)+o(r^{-3})
\]
obeys, under the corresponding differentiated expansion assumptions,
\[
\partial_s C-C+(a\cdot\nabla)a
=-\nabla(r^{-2}Q)+\Delta a.
\]
A periodic solution with time-independent A and Q has the forced coefficient
\[
C_*=(a\cdot\nabla)a+\nabla(r^{-2}Q)-\Delta a.
\]
It must additionally satisfy the divergence constraint
\[
\operatorname{div}_{S^2}(C_*)_T-(C_*)_r=0,
\]
because C_* is homogeneous of degree -3. Thus the pressure Fredholm test above is an earlier necessary gate; the correction-divergence equation is a second compatibility gate.

## 5. Research consequences and limitations

1. Compute G_A for the actual profile's leading angular coefficient, not for an arbitrary convenient ansatz.
2. Project G_A onto the three coordinate functions n_k. Exact vanishing is required.
3. If the projection vanishes, solve the degree-one-gauge-fixed spherical Poisson equation and substitute Q into C_*.
4. Check the correction divergence equation and all symmetry / decay / regularity conditions.
5. Keep the hypotheses on differentiated asymptotics explicit. A formal leading coefficient calculation does not prove that the actual profile has this expansion.

This yields a sharp, independently checkable necessary condition for a degree -1 far-field profile. It neither proves nor disproves existence of the Alpöge–Buckmaster profile and says nothing by itself about finite-time blow-up.

