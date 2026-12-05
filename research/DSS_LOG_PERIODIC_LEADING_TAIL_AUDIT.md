# Log-periodic leading tails for discretely self-similar Navier–Stokes profiles

**Date:** 2026-12-05
**Status:** exact change-of-variables identities and a conditional leading-tail audit
**Scope:** test whether O(r^-1) decay plus DSS time periodicity forces a homogeneous angular tail; this is not a full profile construction

## 1. Motivation

Several r^-3 coefficient audits start from the stronger expansion
\[
W(s,r,\theta)=r^{-1}A(\theta)+r^{-3}C(s,\theta)+o(r^{-3}).
\]
That ansatz assumes that r W has a limit independent of both similarity time and log radius. The pointwise estimate W=O(r^-1) does not itself imply such a limit.

Set
\[
\rho=\log r,\qquad A(s,\rho,\theta)=rW(s,r\theta).
\]
Then W=r^-1 A. The leading similarity drift transports A in the (s,rho) variables. This leaves room for bounded oscillation in log radius unless a separate asymptotic-limit or Liouville argument rules it out.

## 2. Exact transformed identities

Write A=A_r theta+A_T, with A_T tangent to S^2. For W=r^-1 A(s,rho,theta), direct differentiation gives
\[
\partial_s W+\tfrac12W+\tfrac12(y\cdot\nabla)W
=r^{-1}\left(\partial_s A+\tfrac12\partial_\rho A\right).
\]
The divergence constraint is
\[
\nabla\cdot W
=r^{-2}\left(A_r+\partial_\rho A_r+
\operatorname{div}_{S^2}A_T\right).
\]
Thus the exact solenoidal constraint for a log-radius-dependent leading field is not simply A_r+div_S A_T=0.

Define the Cartesian-component angular derivative and
\[
\mathcal N[A]
=A_r(\partial_\rho-1)A+
 A_T\cdot\nabla_{S^2}^{\rm cart}A.
\]
Then
\[
(W\cdot\nabla)W=r^{-3}\mathcal N[A],
\]
and
\[
\Delta W=r^{-3}\left[
(\partial_\rho^2-\partial_\rho)A+
\Delta_{S^2}^{\rm cart}A
\right].
\]
For q=r^-2 Q(s,rho,theta),
\[
\nabla q=r^{-3}\left[
(\partial_\rho-2)Q\,\theta+
\nabla_{S^2}Q
\right],
\]
and
\[
\Delta q=r^{-4}\left[
(\partial_\rho^2-3\partial_\rho+2)Q+
\Delta_{S^2}Q
\right].
\]

Consequently, the full profile equation
\[
\partial_sW+\tfrac12W+\tfrac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla q+\nu\Delta W
\]
is equivalent, in these variables, to
\[
\partial_s A+\tfrac12\partial_\rho A
=e^{-2\rho}\left\{
\nu[(\partial_\rho^2-\partial_\rho)A+
\Delta_{S^2}^{\rm cart}A]
-\mathcal N[A]
-[(\partial_\rho-2)Q\,\theta+
\nabla_{S^2}Q]\right\}.
\tag{1}
\]
This identity is exact wherever the transformed fields are defined. If the expression in braces is uniformly bounded as rho tends to infinity, every sufficiently regular limiting leading profile satisfies
\[
\partial_s A_\infty+\tfrac12\partial_\rho A_\infty=0.
\tag{2}
\]

## 3. Transport solutions and DSS relative periodicity

The general solution of (2) is
\[
A_\infty(s,\rho,\theta)=G(\rho-s/2,\theta).
\]
Let xi=rho-s/2. If the original profile has period P up to a fixed orthogonal map R,
\[
W(s+P,y)=R W(s,R^{-1}y),
\]
then the leading limit must satisfy
\[
G(\xi-P/2,\theta)=R\,G(\xi,R^{-1}\theta).
\tag{3}
\]
For R=I, G is periodic in log radius with period P/2. For nontrivial R, the shift in xi is accompanied by the corresponding angular isometry.

Therefore time periodicity does not, by itself, force G to be independent of log radius.

## 4. Explicit divergence-free log-periodic leading mode

Take the degree-one scalar harmonic Y_10(theta)=cos(theta_polar) and its toroidal vector harmonic
\[
T(\theta)=\theta\times\nabla_{S^2}Y_{10}.
\]
It is tangential and surface-divergence-free. In spherical coordinates it is proportional to sin(theta_polar) e_phi.

For any epsilon with 0<|epsilon|<1, define
\[
h(\xi)=1+\epsilon\cos(4\pi\xi/P),
\qquad
G(\xi,\theta)=h(\xi)T(\theta),
\]
and
\[
A_\infty(s,\rho,\theta)=G(\rho-s/2,\theta).
\]
Then:
- The leading transport equation (2) holds exactly.
- The divergence constraint holds exactly because G_r=0 and div_S T=0.
- G has log-radius period P/2, so A_infty is P-periodic in s when R=I.
- W_lead=r^-1 A_infty is O(r^-1); its first and second spatial derivatives are O(r^-2) and O(r^-3), since h and its derivatives are bounded.
- The leading angular amplitude is nonconstant in log radius whenever epsilon is nonzero.

This is a solution of the leading transport and divergence system, not a solution of the full Navier–Stokes profile equation. The nonlinear, pressure, and viscous terms at order r^-3 must still be balanced by the next coefficient and its pressure.

It nevertheless proves that the leading transport equation, solenoidality, ordinary DSS time periodicity, and scale-compatible pointwise derivative bounds do not force a constant angular tail.

## 5. Pressure equation on the logarithmic cylinder

Let
\[
D_{ij}[A]=
\theta_i(\partial_\rho A_j-A_j)
+(\nabla_{S^2}^{\rm cart}A_j)_i.
\]
Then
\[
\partial_iW_j=r^{-2}D_{ij}[A],
\]
so the pressure Poisson equation becomes
\[
-\left(\partial_\rho^2-3\partial_\rho+2+
\Delta_{S^2}\right)Q
=\sum_{i,j}D_{ij}[A]D_{ji}[A].
\tag{4}
\]
For R=I, if G and Q are periodic in xi with period P/2, expand in Fourier modes
\[
e^{ik_n\xi}Y_{\ell m}(\theta),\qquad
k_n=4\pi n/P.
\]
The pressure operator in (4) has symbol
\[
\lambda_{n\ell}
=-k_n^2-3ik_n+2-\ell(\ell+1).
\]
For n nonzero, its imaginary part is nonzero, so these log-oscillatory modes have no pressure-Poisson kernel. For n=0, the kernel is exactly ell=1, the familiar constant-in-log-radius harmonic dipole. The global pressure normalization must still determine that mode.

This identifies a useful separation: nonzero log-frequency pressure modes are fixed by the cylinder Poisson operator, while the zero-frequency degree-one dipole requires the global pressure prescription.

## 6. First subleading correction for a log-periodic leading field

Consider the ansatz
\[
W=r^{-1}G(\xi,\theta)+r^{-3}C(s,\xi,\theta)+\cdots,
\qquad
q=r^{-2}H(\xi,\theta)+\cdots,
\qquad \xi=\rho-s/2.
\]
The similarity drift acting on the correction is
\[
\partial_s(r^{-3}C)+\tfrac12r^{-3}C+
\tfrac12(y\cdot\nabla)(r^{-3}C)
=r^{-3}(\partial_s-1)C,
\]
where the derivative on the right is at fixed xi.

Define
\[
\mathcal N_G=
G_r(\partial_\xi-1)G+
G_T\cdot\nabla_{S^2}^{\rm cart}G.
\]
Matching the r^-3 terms gives
\[
(\partial_s-1)C=F_G(\xi,\theta),
\]
where
\[
F_G=
\nu[(\partial_\xi^2-\partial_\xi)G+
\Delta_{S^2}^{\rm cart}G]
-\mathcal N_G
-[(\partial_\xi-2)H\,\theta+
\nabla_{S^2}H].
\tag{5}
\]
If G and H are independent of s, then F_G is independent of s and the s-periodic correction is C=-F_G. Thus the usual constant-A r^-3 formula is a special case of a log-periodic tail calculation, not the only formal leading possibility.

The degree -3 divergence constraint also changes:
\[
\nabla\cdot(r^{-3}C)
=r^{-4}\left[-C_r+\partial_\xi C_r+
\operatorname{div}_{S^2}C_T\right].
\]
Hence
\[
-C_r+\partial_\xi C_r+
\operatorname{div}_{S^2}C_T=0.
\tag{6}
\]
The simpler constraint -C_r+div_S C_T=0 applies only when C is independent of log radius.

## 7. When the homogeneous angular ansatz is justified

If G is periodic in xi and has a limit as xi tends to infinity, it must be constant: for any fixed xi, periodicity gives G(xi)=G(xi+nP/2), and the right side tends to the same limit as n tends to infinity.

Likewise, if the periodic derivative partial_xi G tends to zero at infinity, it is identically zero. Either condition reduces the leading tail to a log-radius-independent A(theta).

By contrast, bounds of the form
\[
|W|\le Cr^{-1},\quad
|\nabla W|\le Cr^{-2},\quad
|\nabla^2W|\le Cr^{-3}
\]
give boundedness of A and its log-radius derivatives; they do not give convergence of A or decay of partial_xi A.

Therefore a proof using W=r^-1 A(theta)+... must obtain an additional asymptotic-limit, monotonicity, compactness-plus-Liouville, or equivalent condition from the actual profile theorem.

## 8. Research obligations

1. Check the precise Alpöge–Buckmaster profile function space for a uniform limit of rW(s,r theta) as r tends to infinity.
2. Determine whether the weighted estimates imply partial_rho A tends to zero, or merely keep it bounded.
3. Analyze the nonlinear log-cylinder system (1), (4), and the DSS twist (3) for nonconstant periodic G.
4. Test whether the global pressure normalization and finite-energy constraints eliminate the toroidal log-periodic modes.
5. If a nonconstant G is not excluded, reformulate the r^-3 certificate checks using (5) and (6), rather than imposing a constant angular tail.
6. Keep the explicit toroidal mode classified as a leading-order compatibility example, never as a full Navier–Stokes solution.

**Conclusion:** The homogeneous r^-1 A(theta) ansatz is a meaningful additional asymptotic hypothesis. It is not a consequence of the pointwise r^-1 decay estimate and DSS time periodicity alone. This audit opens a route to test that hypothesis; it neither proves a log-periodic full profile exists nor proves blow-up.
