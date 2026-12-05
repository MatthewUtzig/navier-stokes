# Spectral stability and rotation-axis rigidity of critical DSS tails

**Date:** 2026-12-05  
**Status:** conditional tail theorem; not a profile-existence theorem or a blow-up proof.

## Purpose

The sharp spherical Hodge inequality for a divergence-free homogeneous degree-\(-1\)
velocity tail gives
\[
M\ge\frac43L,
\]
where \(L\) is the finite-part kinetic tail and \(M\) is the leading vorticity-tail mass.
This note strengthens that inequality in two ways:

1. It gives an exact spectral defect identity and a quantitative distance-to-equality
   estimate.
2. It shows that, if the leading tail is stationary in similarity time, saturation of
   the inequality forces the degree-one tail to align with the DSS rotation axis.

The equality field is exactly the angular velocity profile of a Stokeslet. This is a
far-field shape identification, not the insertion of a point force into the smooth
Navier–Stokes problem.

## Setup

Write
\[
V_A(y)=r^{-1}A(\theta),\qquad
\nabla\times V_A(y)=r^{-2}\mathcal C A(\theta),
\]
where \(r=|y|\), \(\theta=y/r\), and \(V_A\) is divergence-free. Decompose
\[
A=a\theta+B,\qquad
B=\nabla_{S^2}\psi+\theta\times\nabla_{S^2}\chi,
\qquad
a=-\Delta_{S^2}\psi.
\]
Choose mean-zero Hodge potentials and expand them in orthonormal spherical harmonics:
\[
-\Delta_{S^2}Y_{\ell m}=\lambda_\ell Y_{\ell m},
\qquad \lambda_\ell=\ell(\ell+1)\ge2.
\]
Write their coefficients as \(\psi_{\ell m}\) and \(\chi_{\ell m}\).

The kinetic and vorticity angular norms are
\[
\|A\|_2^2
=\sum_{\ell,m}(\lambda_\ell^2+\lambda_\ell)|\psi_{\ell m}|^2
+\sum_{\ell,m}\lambda_\ell|\chi_{\ell m}|^2,
\]
\[
\|\mathcal C A\|_2^2
=\sum_{\ell,m}\lambda_\ell^3|\psi_{\ell m}|^2
+\sum_{\ell,m}\lambda_\ell^2|\chi_{\ell m}|^2.
\]

## Exact spectral defect identity

Define the degree-one poloidal projection
\[
A_{\mathrm{St}}(\theta)
=2\psi_1(\theta)\theta+\nabla_{S^2}\psi_1(\theta),
\]
where \(\psi_1\) is the \(\ell=1\) component of \(\psi\). This is the full equality
subspace of the sharp \(4/3\) Hodge inequality.

The defect has the exact expansion
\[
\begin{aligned}
\mathcal D(A)
&:=\|\mathcal C A\|_2^2-\frac43\|A\|_2^2\\
&=\sum_{\ell,m}
\frac{\lambda_\ell(3\lambda_\ell+2)(\lambda_\ell-2)}3
|\psi_{\ell m}|^2\\
&\quad+\sum_{\ell,m}
\frac{\lambda_\ell(3\lambda_\ell-4)}3
|\chi_{\ell m}|^2.
\end{aligned}
\]
The \(\ell=1\) poloidal coefficient vanishes. Every other coefficient is strictly
positive.

## Quantitative stability estimate

The squared distance to the equality subspace is
\[
\|A-A_{\mathrm{St}}\|_2^2
=\sum_{\ell\ge2,m}(\lambda_\ell^2+\lambda_\ell)|\psi_{\ell m}|^2
+\sum_{\ell\ge1,m}\lambda_\ell|\chi_{\ell m}|^2.
\]

For poloidal modes with \(\ell\ge2\), the defect-to-norm ratio is
\[
\frac{\lambda^3-\frac43(\lambda^2+\lambda)}{\lambda^2+\lambda}
=\frac{(3\lambda+2)(\lambda-2)}{3(\lambda+1)}.
\]
This is increasing for \(\lambda>0\), so its minimum over \(\ell\ge2\), where
\(\lambda\ge6\), is
\[
\frac{36}{7}-\frac43=\frac{80}{21}>\frac23.
\]
For every toroidal mode, \(\ell\ge1\) and \(\lambda\ge2\), and
\[
\frac{\lambda^2-\frac43\lambda}{\lambda}
=\lambda-\frac43\ge\frac23.
\]
Therefore
\[
\boxed{\quad
\mathcal D(A)\ge\frac23\|A-A_{\mathrm{St}}\|_2^2,
\qquad
\|A-A_{\mathrm{St}}\|_2^2\le\frac32\mathcal D(A).
\quad}
\]
The constant \(2/3\) is sharp, attained by a degree-one toroidal mode.

For a DSS profile with uniform asymptotic coefficients \(A(s,\theta)\) and
\(\mathcal C A(s,\theta)\), define
\[
L=\int_0^P\|A(s)\|_2^2\,ds,\qquad
M=\int_0^P\|\mathcal C A(s)\|_2^2\,ds.
\]
Let \(A_{\mathrm{St}}(s)\) be the degree-one poloidal projection at each \(s\). Then
\[
\boxed{\quad
\int_0^P\|A(s)-A_{\mathrm{St}}(s)\|_2^2\,ds
\le\frac32\left(M-\frac43L\right).
\quad}
\]
Thus a tail whose vorticity mass is close to the minimum \(4L/3\) must be close in
\(L^2(S^2)\), on average over the DSS period, to the degree-one poloidal subspace.

## Similarity-time stationarity of the leading coefficient

Consider the backward similarity profile equation
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
-\nu\Delta W+(W\cdot\nabla)W+\nabla q=0.
\]
Suppose
\[
rW(s,r\theta)\to A(s,\theta)
\]
with first-derivative asymptotics strong enough that
\[
r\left(\frac12W+\frac12(y\cdot\nabla)W\right)\to0.
\]
Assume also
\[
r\Delta W\to0,\qquad
r(W\cdot\nabla)W\to0,\qquad
r\nabla q\to0
\]
uniformly in \(s,\theta\), and that differentiation in \(s\) commutes with the
leading-tail limit. Multiplying the profile equation by \(r\) and taking \(r\to\infty\)
then gives
\[
\boxed{\partial_sA=0.}
\]
For example, the diffusion and nonlinear hypotheses follow from
\(\nabla^2W=O(r^{-3})\), \(W=O(r^{-1})\), and \(\nabla W=O(r^{-2})\); the pressure
decay is stated separately because it must be checked for the profile under study.

This is a conditional asymptotic lemma. The pointwise bounds \(W=O(r^{-1})\) and
\(\nabla W=O(r^{-2})\) alone do not prove the existence or differentiability of \(A\).

## DSS rotation selects the axis in the equality case

Suppose the DSS relation is
\[
W(s+P,y)=R\,W(s,R^{-1}y)
\]
for an orthogonal rotation \(R\). Taking the leading-tail limit gives
\[
A(s+P,\theta)=R\,A(s,R^{-1}\theta).
\]
If \(\partial_sA=0\), then
\[
A(\theta)=R\,A(R^{-1}\theta).
\]

Every equality tail can be written using a vector \(b\in\mathbb R^3\):
\[
\psi_1(\theta)=b\cdot\theta,\qquad
A(\theta)=2(b\cdot\theta)\theta+\nabla_{S^2}(b\cdot\theta)
=b+(b\cdot\theta)\theta.
\]
Under the DSS rotation, the parameter transforms as \(b\mapsto Rb\). Hence invariance
requires
\[
b=Rb.
\]
For a nontrivial rotation about an axis \(e\), the fixed vector space is
\(\operatorname{span}\{e\}\). Therefore exact saturation forces
\[
b=\beta e,
\]
and the minimal-tail profile is axisymmetric about the DSS rotation axis.

## Stokeslet interpretation

The equality field in physical similarity coordinates is
\[
V_A(y)=\frac{b}{r}+\frac{(b\cdot y)y}{r^3}.
\]
This is exactly the angular velocity form of a Stokeslet, up to its conventional
multiplicative constant. Its associated Stokes pressure has the \(r^{-2}(b\cdot\theta)\)
angular form.

The full DSS profile is still required to be smooth at the origin and solves the
unforced Navier–Stokes profile equation. The Stokeslet description applies only to the
leading far-field coefficient. It does not add a point force to the equation. The
matching between the smooth core, nonlinear stress and this possible far-field mode is
an open problem.

## Why the leading momentum integral does not eliminate this tail

The profile equation can be written in divergence form:
\[
\partial_sW-W+\partial_j\left(
\frac12 y_jW_i+W_iW_j-\nu\partial_jW_i+q\delta_{ij}
\right)=0.
\]
Integrating component \(i\) over \(B_R\) gives
\[
\partial_s\int_{B_R}W_i-\int_{B_R}W_i+
\int_{\partial B_R}\left(
\frac12 y_jW_i+W_iW_j-\nu\partial_jW_i+q\delta_{ij}
\right)n_j\,dS=0.
\]

For \(W_i=r^{-1}A_i(\theta)+o(r^{-1})\),
\[
\int_{B_R}W_i\,dy
=\frac{R^2}{2}\int_{S^2}A_i\,dS+o(R^2),
\]
while the leading similarity-drift flux is
\[
\int_{\partial B_R}\frac12(y\cdot n)W_i\,dS
=\frac{R^2}{2}\int_{S^2}A_i\,dS+o(R^2).
\]
These \(R^2\) terms cancel exactly. Under \(q=O(r^{-2})\), the nonlinear, viscous and
pressure fluxes are only \(O(1)\). Thus the leading integrated momentum identity
provides no vanishing condition for \(A\). A sharper core-to-tail flux identity is
needed to decide whether the Stokeslet coefficient can occur in a smooth unforced
profile.

## Research consequences

1. The excess \(M-4L/3\) quantitatively measures non-Stokeslet angular content.
2. If the tail is close to the Hodge minimum, it is close to a degree-one poloidal mode.
3. If the leading coefficient is stationary in similarity time, a nontrivial DSS rotation
   aligns the equality mode with its axis.
4. The equality mode has the Stokeslet angular form, but the global smooth unforced
   profile must still supply a consistent core-to-tail matching.
5. The immediate next task is to derive the next-order angular profile equation and
   determine whether its pressure and nonlinear flux can support the axial Stokeslet
   coefficient.

This note gives conditional necessary structure only. It neither proves the required
tail expansion nor proves or disproves finite-time blow-up.
