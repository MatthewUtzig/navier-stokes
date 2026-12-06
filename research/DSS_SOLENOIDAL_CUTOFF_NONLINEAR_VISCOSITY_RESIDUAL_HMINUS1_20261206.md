# Solenoidal fixed-physical-radius cutoff: nonlinear and viscous H-minus-one residuals

- **Date:** 2026-12-06
- **Task:** NS-07-S3
- **Classification:** R1 conditional analytic residual estimate.
- **Parent:** NS-07 finite-energy localized-DSS-core reconstruction.
- **Dependencies:** merged PR #812 (exterior-pressure core bound), merged PR #821 (fixed-radius local-energy flux), and the existing fixed-physical-radius similarity-dilation cancellation construction.

## 1. Purpose

A divergence-free cutoff of a DSS profile requires a Bogovskii correction in the transition annulus. The existing similarity-dilation calculation controls the cutoff transport commutator and gives a conditional estimate for the time derivative of the correction. This note supplies a separate spatial estimate: under a pointwise 1/r velocity tail, the nonlinear stress error of the solenoidal cutoff is small in L2, hence its projected divergence is small in homogeneous H-minus-one. With one additional derivative-tail hypothesis, the viscous truncation error is small in the same space.

This is a conditional residual estimate, not a construction of an actual Navier--Stokes trajectory.

## 2. Setup and hypotheses

Let A={z in R^3: 1<|z|<2}, and choose chi in C_c^\infty(B_2) with chi=1 on B_1. Write chi_R(y)=chi(y/R), and let A_R={y: R<|y|<2R}. Let W(s,y) be divergence-free. Assume, uniformly over the similarity-time interval under consideration, that for |y|>=R_0,
\[
|W(s,y)|\le A_0 |y|^{-1}.
\tag{2.1}
\]
For the viscous estimate below, also assume
\[
|\nabla W(s,y)|\le A_1 |y|^{-2},\qquad |y|\ge R_0.
\tag{2.2}
\]
Take R>=R_0.

Let \(\mathcal B:L^2_0(A)\to H^1_0(A;\mathbb R^3)\) be a fixed bounded Bogovskii right inverse of divergence. Define
\[
\widetilde W_R(s,z)=R W(s,Rz),\qquad
f_R(s,z)=\nabla\chi(z)\cdot\widetilde W_R(s,z).
\]
The source has mean zero:
\[
\int_A f_R\,dz
=\int_{\mathbb R^3}\nabla\chi\cdot\widetilde W_R\,dz
=\int_{\mathbb R^3}\nabla\cdot(\chi\widetilde W_R)\,dz=0,
\]
because \(\widetilde W_R\) is divergence-free and chi is compactly supported. Set
\[
b_R=\mathcal B[-f_R],\qquad
B_R(y)=R^{-1}b_R(y/R),\qquad
V_R=\chi_R W+B_R.
\tag{2.3}
\]
The scaling gives
\[
\nabla_y\cdot B_R=-\nabla_y\chi_R\cdot W,
\qquad
\nabla\cdot V_R=0.
\tag{2.4}
\]
The correction is supported in A_R.

## 3. Uniform Bogovskii and L4 bounds

The tail bound (2.1) gives
\[
\begin{aligned}
\|\widetilde W_R\|_{L^2(A)}^2
&=R^{-1}\int_{A_R}|W(y)|^2\,dy\\
&\le 4\pi A_0^2.
\end{aligned}
\]
Consequently,
\[
\|f_R\|_{L^2(A)}
\le \|\nabla\chi\|_\infty\,2\sqrt\pi A_0,
\qquad
\|b_R\|_{H^1(A)}
\le C_{\mathcal B,\chi}A_0.
\tag{3.1}
\]
Since A is a fixed bounded Lipschitz domain, H^1_0(A) embeds continuously into L^4(A). Thus
\[
\|b_R\|_{L^4(A)}\le C_{\mathcal B,\chi,A}A_0.
\tag{3.2}
\]
Changing variables y=Rz in (2.3) yields
\[
\boxed{\|B_R\|_{L^4(A_R)}
=R^{-1/4}\|b_R\|_{L^4(A)}
\le C A_0 R^{-1/4}.}
\tag{3.3}
\]
Likewise, directly from (2.1),
\[
\boxed{\|\chi_R W\|_{L^4(A_R)}
\le C A_0 R^{-1/4}.}
\tag{3.4}
\]

## 4. Nonlinear stress truncation in L2

Define the stress difference
\[
F_R=V_R\otimes V_R-W\otimes W.
\]
On B_R it vanishes. On A_R, expand
\[
F_R=(\chi_R^2-1)W\otimes W
+\chi_R W\otimes B_R+B_R\otimes\chi_R W+B_R\otimes B_R.
\]
The first term is bounded using the full tail:
\[
\begin{aligned}
\|(\chi_R^2-1)W\otimes W\|_{L^2(|y|\ge R)}
&\le \left(4\pi A_0^4\int_R^\infty r^{-2}\,dr\right)^{1/2}\\
&=2\sqrt\pi A_0^2R^{-1/2}.
\end{aligned}
\tag{4.1}
\]
The cross terms and correction square are bounded by Hölder, (3.3), and (3.4):
\[
\begin{aligned}
\|\chi_R W\otimes B_R\|_2
&\le \|\chi_R W\|_4\|B_R\|_4
\le C A_0^2R^{-1/2},\\
\|B_R\otimes\chi_R W\|_2
&\le C A_0^2R^{-1/2},\\
\|B_R\otimes B_R\|_2
&=\|B_R\|_4^2
\le C A_0^2R^{-1/2}.
\end{aligned}
\]
Outside B_{2R}, V_R=0 and the remaining difference is the W tail already covered by (4.1). Therefore
\[
\boxed{
\|V_R\otimes V_R-W\otimes W\|_{L^2(\mathbb R^3)}
\le C_{\chi,\mathcal B,A} A_0^2 R^{-1/2}.
}
\tag{4.2}
\]

For any matrix field F in L2, the Leray projection is an L2 contraction and divergence maps L2 tensors to homogeneous H-minus-one with norm at most one. Hence
\[
\boxed{
\|\mathbb P\nabla\cdot(V_R\otimes V_R-W\otimes W)\|_{\dot H^{-1}}
\le C_{\chi,\mathcal B,A} A_0^2R^{-1/2}.
}
\tag{4.3}
\]
The pressure difference is also controlled in L2 by the double-Riesz L2 bound:
\[
\|p[V_R]-p[W]\|_2
\le C_{p,2}C_{\chi,\mathcal B,A}A_0^2R^{-1/2},
\tag{4.4}
\]
where one may take the crude componentwise constant C_{p,2}=9.

## 5. Viscous truncation in H-minus-one

Under the additional derivative-tail hypothesis (2.2), put E_R=V_R-W. Since
\[
E_R=(\chi_R-1)W+B_R,
\]
we have
\[
\nabla E_R=(\chi_R-1)\nabla W
+(\nabla\chi_R)\otimes W+\nabla B_R.
\]
The first term is bounded by
\[
\|(\chi_R-1)\nabla W\|_2
\le \left(4\pi A_1^2\int_R^\infty r^{-2}\,dr\right)^{1/2}
=2\sqrt\pi A_1R^{-1/2}.
\]
The cutoff-gradient term is supported in A_R and satisfies
\[
\|(\nabla\chi_R)\otimes W\|_2
\le C_\chi A_0R^{-1/2}.
\]
Finally, scaling the Bogovskii correction gives
\[
\|\nabla B_R\|_2
=R^{-1/2}\|\nabla b_R\|_{L^2(A)}
\le C_{\chi,\mathcal B,A}A_0R^{-1/2}.
\]
Combining,
\[
\boxed{
\|\nabla(V_R-W)\|_2
\le C_{\chi,\mathcal B,A}(A_0+A_1)R^{-1/2}.
}
\tag{5.1}
\]
Because the homogeneous H-minus-one norm of a Laplacian is bounded by the L2 norm of the gradient,
\[
\boxed{
\|\nu\Delta(V_R-W)\|_{\dot H^{-1}}
\le C_{\chi,\mathcal B,A}\nu(A_0+A_1)R^{-1/2}.
}
\tag{5.2}
\]

## 6. Consequence and remaining time-dependent term

Under (2.1)--(2.2), the spatial nonlinear and viscous residuals of the solenoidal fixed-physical-radius cutoff both vanish in homogeneous H-minus-one at rate R^{-1/2}. This is a quantitative control of the nonlinear stress truncation and the viscous cutoff commutator under a 1/r velocity tail and a 1/r^2 derivative tail.

The similarity-dilation cancellation for a fixed physical radius is the separate exact identity recorded in MOVING_CUTOFF_DILATION_CANCELLATION.md. The time derivative of the scale-covariant Bogovskii correction is not supplied by the static H^1 bound (3.1). The existing conditional estimate requires a C1 family and a similarity-time tail remainder rate sigma>1/2. That hypothesis must still be proved for the actual profile.

This result does not establish:
- the required 1/r and 1/r^2 tail bounds for an actual nonzero DSS profile;
- the C1 similarity-time dependence of the Bogovskii correction;
- nonlinear stability or absorption of the residual by the linearized operator;
- matching to an exterior solution across the transition annulus;
- a stable manifold, smooth finite-energy initial data, or finite-time breakdown.

No blow-up theorem is claimed.

## 7. Reproduction

Run:

    python3 -B research/check_dss_solenoidal_cutoff_hminus1.py

The exact-rational checker verifies the scaling exponents only. The Bogovskii boundedness, Sobolev embedding on the fixed annulus, tail assumptions, and H-minus-one operator estimates are the analytic hypotheses and arguments above.
