# NS-07: an explicit H1 perturbation inequality and its closure debt

**Date:** 2026-12-06  
**Status:** conditional smooth-solution estimate on R^3. It is not an H1 shadowing theorem.

## 1. Difference equation

Let U be a smooth divergence-free comparison field and u a smooth divergence-free exact solution with the same viscosity nu>0. Set w=u-U and let R be the Leray-projected residual of U. Then
[
\partial_t w-\nu\Delta w
+\mathbb P\big((U\cdot\nabla)w+(w\cdot\nabla)U
 +(w\cdot\nabla)w\big)=-R.
]
Assume sufficient decay and regularity to justify integration by parts, with w in H^2(R^3) and R in L^2(R^3).

Define
[
X=\|\nabla w\|_2,\quad Y=\|w\|_2,\quad
D=\|\Delta w\|_2,\quad
A=\|\nabla U\|_\infty,\quad B=\|\nabla^2U\|_\infty.
]

## 2. Exact H1 pairing

Pair the equation with -Delta w. Since -Delta w is divergence-free, the Leray projector disappears from the pairing. The transport terms satisfy
[
\begin{aligned}
\langle (U\cdot\nabla)w,-\Delta w\rangle
&=\int \partial_jU_k\,\partial_kw_i\,\partial_jw_i,\\
\langle (w\cdot\nabla)U,-\Delta w\rangle
&=\int \partial_jw_k\,\partial_kU_i\,\partial_jw_i
 +\int w_k\,\partial_j\partial_kU_i\,\partial_jw_i,\\
\langle (w\cdot\nabla)w,-\Delta w\rangle
&=\int \partial_jw_k\,\partial_kw_i\,\partial_jw_i.
\end{aligned}
]
The omitted terms in the first and third lines are respectively
[
\frac12\int U\cdot\nabla|\nabla w|^2=0,
\qquad
\frac12\int w\cdot\nabla|\nabla w|^2=0,
]
by divergence freedom and decay. Therefore
[
\begin{aligned}
\frac12\frac d{dt}X^2+\nu D^2
\le{}&2AX^2+B YX
+\int|\nabla w|^3+\|R\|_2D.
\end{aligned}
\tag{2.1}
]

## 3. Close the cubic term using Sobolev and Young

Interpolation and homogeneous Sobolev on R^3 give
[
\|\nabla w\|_3^3
\le \|\nabla w\|_2^{3/2}\|\nabla w\|_6^{3/2}
\le C_S^{3/2}X^{3/2}D^{3/2}.
]
Young's inequality with conjugate exponents 4/3 and 4 yields
[
C_S^{3/2}X^{3/2}D^{3/2}
\le\frac{3\nu}{16}D^2
+16C_S^6\nu^{-3}X^6.
]
Also
[
\|R\|_2D\le\frac{\nu}{4}D^2
+\nu^{-1}\|R\|_2^2.
]
Substitution into (2.1) proves
[
oxed{
\frac12\frac d{dt}X^2+\frac{\nu}{2}D^2
\le 2AX^2+B YX
+16C_S^6\nu^{-3}X^6
+\nu^{-1}\|R\|_2^2.}
\tag{3.1}
]
The coefficient 16 is a valid explicit Young choice, not an optimized constant.

## 4. What this says about the NS-07 route

This estimate makes the H1 gap concrete:

1. The residual must be controlled in L2, not merely H^-1, for this pairing.
2. The comparison field needs phase-uniform bounds on A and B.
3. The L2 error Y enters through the Hessian of U.
4. The perturbation produces a superlinear X^6 term.
5. Closing the estimate requires a bootstrap or stable-manifold mechanism that controls X while approaching T.

In particular, the terminal L2 Green-tail estimate from the preceding NS-07 lemma does not control X. It cannot be used to transfer divergence of the comparison field's gradient without an additional H1 argument.

A sufficient conditional continuation bootstrap would need an integrable/controlled coefficient for X^2 and a residual/Hessian forcing budget that keeps X below the bootstrap threshold. The displayed inequality alone does not provide that threshold or prove it is invariant.

## 5. Scope

This calculation is for smooth decaying fields on R^3. A periodic-domain version needs the corresponding inhomogeneous Sobolev estimate and its lower-order contribution. It does not apply automatically to arbitrary Leray-Hopf solutions, and it does not prove that the NS-07 comparison field has the required A, B, or residual bounds.

**Conclusion:** the H1 tracking bottleneck is not just a missing Gronwall constant. It is a genuinely superlinear perturbation estimate with stronger residual regularity and a bootstrap requirement.
